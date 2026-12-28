# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:28:49.155436Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.71%, worst 28.09% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 18 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.28%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.48837e-05) | 0.00096 ± 5.7735e-06 (W 1.78885e-05) | 0.00086 ± 1.52753e-05 (W 2.50998e-05) | · | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 2.08167e-05 (W 4.01398e-05) | 0.00628 ± 2.08167e-05 (W 4.04376e-05) | 0.0058 ± 1.00167e-05 (W 3.51169e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01991 ± 8.49725e-05 (W 5.54734e-05) | 0.01987 ± 0.000193702 (W 4.97926e-05) | 0.019249 ± 4.67654e-05 (W 6.69716e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047749 ± 0.000143841 (W 0.000123318) | 0.048109 ± 0.000591498 (W 9.13636e-05) | 0.049129 ± 0.000100351 (W 6.06407e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160885 ± 0.00742211 (W 0.00137767) | 0.159635 ± 0.000592143 (W 0.000874283) | 0.164595 ± 0.000870651 (W 0.000878708) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.380468 ± 0.00181248 (W 0.00176424) | 0.379389 ± 0.000764984 (W 0.00154269) | 0.396607 ± 0.0119389 (W 0.00150116) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25222 ± 0.000746579 (W 0.0013423) | 1.25531 ± 0.00221117 (W 0.00134161) | 1.50004 ± 0.0841361 (W 0.00444386) | · | 🔵 colmat 1.20× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 2.94552 ± 0.00775741 (W 0.00124859) | 2.94496 ± 0.0086762 (W 0.00178426) | 5.97111 ± 0.0146368 (W 0.00313484) | · | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0856 ± 0.020082 (W 0.00891886) | 10.0847 ± 0.0209086 (W 0.00811354) | 12.0093 ± 0.696603 (W 0.0282361) | · | 🔵 colmat 1.19× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.533343 ± 0.00291028 (W 0.00174236) | 0.531134 ± 0.00237517 (W 0.00158345) | 0.359869 ± 0.00315292 (W 0.00157619) | · | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.494755 ± 0.0180009 (W 0.00399954) | 0.501385 ± 0.00219919 (W 0.00453362) | 0.515054 ± 0.0140193 (W 0.00705069) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.389927 ± 0.00629046 (W 0.0015836) | 0.384108 ± 0.00475819 (W 0.00163901) | 0.385888 ± 0.00840638 (W 0.00132297) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.411737 ± 0.00265316 (W 0.00157903) | 0.414427 ± 0.00315817 (W 0.00214068) | 0.594201 ± 0.0061758 (W 0.00278914) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 1.52753e-05 (W 2.48998e-05) | 0.000959 ± 5.50757e-06 (W 2.07894e-05) | 0.00086 ± 2.88675e-05 (W 3.53553e-05) | · | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 5.23482e-05 (W 3.3003e-05) | 0.00623 ± 6.1101e-05 (W 6.30888e-05) | 0.00581 ± 3.21455e-05 (W 3.37964e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019909 ± 0.000106209 (W 6.16385e-05) | 0.019959 ± 9.96511e-05 (W 6.07643e-05) | 0.01913 ± 3.05505e-05 (W 3.23929e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047858 ± 0.000271073 (W 0.00015248) | 0.047998 ± 0.000107472 (W 6.63348e-05) | 0.045279 ± 6.32218e-05 (W 3.80697e-05) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.159645 ± 0.000504777 (W 0.00087671) | 0.160235 ± 0.000480139 (W 0.00124491) | 0.153355 ± 0.00303754 (W 0.000954104) | · | · |  |
| `gemm/256x256x256/b1` | 0.379358 ± 0.00177034 (W 0.00136346) | 0.377089 ± 0.000498739 (W 0.00136042) | 0.368788 ± 0.00578163 (W 0.00113178) | · | · |  |
| `gemm/384x384x384/b1` | 1.25129 ± 0.00243081 (W 0.00140624) | 1.25477 ± 0.002865 (W 0.00134699) | 1.35027 ± 0.0475666 (W 0.00266969) | · | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 2.94208 ± 0.00372737 (W 0.00344398) | 2.94461 ± 0.0134427 (W 0.0013068) | 5.09052 ± 0.786137 (W 0.085899) | · | 🔵 colmat 1.73× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 10.0837 ± 0.152342 (W 0.0075162) | 10.0937 ± 0.0180184 (W 0.00332176) | 11.2776 ± 0.350244 (W 0.037463) | · | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.356519 ± 0.0037995 (W 0.00193489) | 0.355738 ± 0.00104017 (W 0.00149492) | 0.363858 ± 0.00141326 (W 0.00182518) | · | · |  |
| `gemm/4096x16x240/b1` | 0.505014 ± 0.00284198 (W 0.0018677) | 0.508764 ± 0.00354937 (W 0.00276264) | 0.519453 ± 0.00482572 (W 0.00461776) | · | · |  |
| `gemm/4096x64x64/b1` | 0.412587 ± 0.000481248 (W 0.00147456) | 0.413327 ± 0.00384036 (W 0.00164638) | 0.524823 ± 0.00497579 (W 0.0015584) | · | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384198 ± 0.000613705 (W 0.00141571) | 0.388368 ± 0.0071235 (W 0.00164015) | 0.385718 ± 0.00715335 (W 0.00125428) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00328 ± 1e-05 (W 3.42053e-05) | 0.00329 ± 3.78594e-05 (W 2.30217e-05) | 0.003 ± 1e-05 (W 2.50839e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023419 ± 5.68624e-05 (W 3.8887e-05) | 0.023469 ± 8.05005e-05 (W 4.74784e-05) | 0.023719 ± 6.61085e-05 (W 3.30938e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077727 ± 0.000172628 (W 8.03013e-05) | 0.077528 ± 0.000291325 (W 6.91035e-05) | 0.076478 ± 0.000537029 (W 0.000131161) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187234 ± 0.00102718 (W 0.00084935) | 0.185955 ± 0.000689519 (W 0.00104372) | 0.180844 ± 0.00194802 (W 0.00105049) | · | · |  |
| `gemm/192x192x192/b1` | 0.61671 ± 0.00238642 (W 0.00105883) | 0.614831 ± 0.00420108 (W 0.00132964) | 0.609011 ± 0.00114894 (W 0.00134267) | · | · |  |
| `gemm/256x256x256/b1` | 1.47115 ± 0.0131159 (W 0.00227841) | 1.46531 ± 0.00230469 (W 0.00183274) | 1.97566 ± 0.00925679 (W 0.00241583) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.86863 ± 0.00813834 (W 0.00508094) | 4.86944 ± 0.0155721 (W 0.00166347) | 5.37354 ± 0.0171958 (W 0.00367189) | · | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5465 ± 0.013193 (W 0.00322264) | 11.5272 ± 0.0125934 (W 0.0155781) | 15.5578 ± 0.0210943 (W 0.020102) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6729 ± 0.060897 (W 0.022593) | 39.7097 ± 0.0579554 (W 0.0174664) | 52.1221 ± 0.175096 (W 0.0329973) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.50481 ± 0.00679372 (W 0.00353076) | 1.50584 ± 0.00440475 (W 0.00277174) | 1.44415 ± 0.0154511 (W 0.00201514) | · | · |  |
| `gemm/4096x16x240/b1` | 1.60802 ± 0.0236224 (W 0.00534574) | 1.60495 ± 0.00264388 (W 0.00251745) | 1.47498 ± 0.0202684 (W 0.00371448) | · | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.48887 ± 0.00346702 (W 0.00131756) | 1.49114 ± 0.00534101 (W 0.00175388) | 1.5739 ± 0.00517961 (W 0.00295178) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.50945 ± 0.00146763 (W 0.00140567) | 1.51613 ± 0.0171752 (W 0.00269958) | 1.84757 ± 0.00817066 (W 0.0052594) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 2.51661e-05 (W 2.70407e-05) | 0.00328 ± 5.50757e-05 (W 2.15221e-05) | 0.00299 ± 5.19615e-05 (W 3.11448e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023499 ± 0.000196571 (W 2.05718e-05) | 0.023339 ± 1.1547e-05 (W 5.00819e-05) | 0.022889 ± 8.59089e-05 (W 2.78065e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077488 ± 0.000222711 (W 7.27551e-05) | 0.077637 ± 0.00012268 (W 8.86245e-05) | 0.075368 ± 0.000101489 (W 5.51933e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185614 ± 0.00180343 (W 0.000720536) | 0.185934 ± 0.000678159 (W 0.000836319) | 0.177724 ± 0.000753331 (W 0.000748952) | · | · |  |
| `gemm/192x192x192/b1` | 0.61443 ± 0.00249055 (W 0.00179158) | 0.615581 ± 0.00242815 (W 0.00169442) | 0.603731 ± 0.0109813 (W 0.00103333) | · | · |  |
| `gemm/256x256x256/b1` | 1.46594 ± 0.00309802 (W 0.00129524) | 1.46836 ± 0.00422458 (W 0.00201964) | 1.73894 ± 0.0100637 (W 0.00324114) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.88046 ± 0.0462219 (W 0.00382527) | 4.8847 ± 0.00322863 (W 0.00323417) | 5.11432 ± 0.0519417 (W 0.0125405) | · | · |  |
| `gemm/512x512x512/b1` | 11.5468 ± 0.0241236 (W 0.00643245) | 11.554 ± 0.00406465 (W 0.00546766) | 13.8452 ± 0.0482009 (W 0.00836581) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6737 ± 0.04723 (W 0.0234892) | 39.7579 ± 0.146328 (W 0.0443907) | 52.2412 ± 0.0635626 (W 0.0350147) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35594 ± 0.000431795 (W 0.00167989) | 1.3496 ± 0.00235635 (W 0.00293957) | 1.49888 ± 0.0567177 (W 0.00216403) | · | 🔵 colmat 1.11× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 1.60575 ± 0.00776038 (W 0.00307736) | 1.6038 ± 0.00844863 (W 0.00227086) | 1.51464 ± 0.011112 (W 0.00304833) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.51087 ± 0.00206727 (W 0.00202185) | 1.52747 ± 0.00909968 (W 0.00200717) | 1.6211 ± 0.0056502 (W 0.00460603) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48574 ± 0.00130457 (W 0.00220123) | 1.4955 ± 0.00566586 (W 0.0014195) | 1.50126 ± 0.00772512 (W 0.00304996) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 2.64575e-05 (W 2.44949e-05) | 0.00053 ± 1e-05 (W 2.34521e-05) | 0.00132 ± 1.1547e-05 (W 3.64692e-05) | · | 🔵 colmat 2.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00308 ± 2.64575e-05 (W 2.12132e-05) | 0.00307 ± 5.7735e-06 (W 2.16795e-05) | 0.0038 ± 2.08167e-05 (W 4.78351e-05) | · | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00986 ± 1.52753e-05 (W 3.24392e-05) | 0.009819 ± 2.66521e-05 (W 3.06627e-05) | 0.0105 ± 4.58258e-05 (W 3.68958e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024679 ± 2.88675e-05 (W 0.000668686) | 0.024499 ± 9.71253e-05 (W 9.55887e-05) | 0.02484 ± 3e-05 (W 0.000191461) | · | · |  |
| `gemm/192x192x192/b1` | 0.077687 ± 0.000202978 (W 0.00066752) | 0.077768 ± 0.000340701 (W 0.000107654) | 0.078438 ± 0.000200749 (W 0.000477252) | · | · |  |
| `gemm/256x256x256/b1` | 0.186634 ± 0.000706279 (W 0.000861812) | 0.185684 ± 0.000185831 (W 0.00145558) | 0.187694 ± 0.000714306 (W 0.00138805) | · | · |  |
| `gemm/384x384x384/b1` | 0.62107 ± 0.00178079 (W 0.00176675) | 0.6218 ± 0.0018745 (W 0.00207234) | 0.622961 ± 0.00041 (W 0.000969826) | · | · |  |
| `gemm/512x512x512/b1` | 1.46002 ± 0.00372173 (W 0.00128096) | 1.46039 ± 0.00261752 (W 0.00235389) | 1.4593 ± 0.00126541 (W 0.00196717) | · | · |  |
| `gemm/768x768x768/b1` | 5.00503 ± 0.0652288 (W 0.00371144) | 5.05957 ± 0.0676758 (W 0.00355266) | 5.13542 ± 0.0261936 (W 0.00263752) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.233493 ± 0.00483604 (W 0.00128868) | 0.233223 ± 0.00468306 (W 0.000819728) | 0.193584 ± 0.000300222 (W 0.000939484) | · | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.195364 ± 0.00927561 (W 0.00108037) | 0.196854 ± 0.00134362 (W 0.00189534) | 0.192894 ± 5.68624e-05 (W 0.000990919) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.184984 ± 0.0003751 (W 0.00109287) | 0.184844 ± 0.000626019 (W 0.00115277) | 0.185554 ± 6.30106e-05 (W 0.000844852) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.206504 ± 0.000340706 (W 0.00115129) | 0.207024 ± 0.00128111 (W 0.000703182) | 0.228833 ± 0.000658552 (W 0.00173005) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 5.7735e-06 (W 2.88097e-05) | 0.00052 ± 5.7735e-06 (W 2.39416e-05) | 0.00134 ± 1.1547e-05 (W 2.30217e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 2.39× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.52753e-05 (W 1.87083e-05) | 0.00303 ± 1.76163e-05 (W 2.09093e-05) | 0.00378 ± 1.1547e-05 (W 4.23462e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00987 ± 6.11583e-05 (W 3.67723e-05) | 0.00987 ± 3.21455e-05 (W 2.05475e-05) | 0.010459 ± 4.74377e-05 (W 4.68754e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024369 ± 7.93725e-05 (W 0.00015657) | 0.024249 ± 0.000122202 (W 0.000122541) | 0.023829 ± 2.3094e-05 (W 5.94239e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077558 ± 0.000214337 (W 0.000814992) | 0.077697 ± 0.000188645 (W 0.000112296) | 0.076198 ± 0.000101933 (W 6.77001e-05) | · | · |  |
| `gemm/256x256x256/b1` | 0.186264 ± 0.000672632 (W 0.000842838) | 0.186204 ± 0.000983616 (W 0.00101857) | 0.186514 ± 0.000156771 (W 0.000858935) | · | · |  |
| `gemm/384x384x384/b1` | 0.622121 ± 0.00433427 (W 0.00133753) | 0.62586 ± 0.00641503 (W 0.00176149) | 0.618271 ± 0.000752684 (W 0.00106327) | · | · |  |
| `gemm/512x512x512/b1` | 1.46019 ± 0.00157074 (W 0.00125476) | 1.45855 ± 0.0153378 (W 0.00177083) | 1.45504 ± 0.00191171 (W 0.00179451) | · | · |  |
| `gemm/768x768x768/b1` | 5.03762 ± 0.0314732 (W 0.0105208) | 5.00924 ± 0.022782 (W 0.00179739) | 5.17198 ± 0.0331813 (W 0.002179) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33484 ± 0.00205976 (W 0.00165149) | 0.333989 ± 0.00147182 (W 0.00143362) | 0.244842 ± 0.000853903 (W 0.00121417) | · | 🔴 colmat 1.37× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.216683 ± 0.000454225 (W 0.00125585) | 0.218433 ± 0.00156308 (W 0.00119027) | 0.217623 ± 0.00251033 (W 0.0026044) | · | · |  |
| `gemm/4096x64x64/b1` | 0.206253 ± 0.000651683 (W 0.000996818) | 0.207643 ± 0.000849549 (W 0.00183358) | 0.218534 ± 0.00244819 (W 0.00127096) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184954 ± 0.000325111 (W 0.00118935) | 0.185594 ± 0.000539011 (W 0.00147317) | 0.184164 ± 0.00293469 (W 0.000943303) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001659 ± 1.18462e-05 (W 2.63666e-05) | 0.00162 ± 2.64575e-05 (W 1.81659e-05) | 0.00167 ± 3.21455e-05 (W 2.82843e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01223 ± 1.53948e-05 (W 3.63084e-05) | 0.0122 ± 3.9879e-05 (W 4.78884e-05) | 0.01135 ± 7.02377e-05 (W 2.53022e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038949 ± 0.0014897 (W 2.45622e-05) | 0.038699 ± 4.08697e-05 (W 7.20153e-05) | 0.038899 ± 0.000125779 (W 7.46003e-05) | · | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090837 ± 0.000145717 (W 0.000788175) | 0.091018 ± 9.49228e-05 (W 0.000653562) | 0.093338 ± 0.000215933 (W 0.000161028) | · | · |  |
| `gemm/192x192x192/b1` | 0.305921 ± 0.000159897 (W 0.00113142) | 0.30606 ± 0.000464141 (W 0.00131437) | 0.303711 ± 0.00213551 (W 0.0009386) | · | · |  |
| `gemm/256x256x256/b1` | 0.730957 ± 0.00118686 (W 0.00143128) | 0.731787 ± 0.00254685 (W 0.0014354) | 0.740276 ± 0.0284193 (W 0.00149173) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 2.43272 ± 0.00331095 (W 0.00205013) | 2.43071 ± 0.00240588 (W 0.00144464) | 2.41995 ± 0.00930356 (W 0.00590054) | · | · |  |
| `gemm/512x512x512/b1` | 5.74513 ± 0.00978503 (W 0.00500677) | 5.73342 ± 0.0141217 (W 0.00221948) | 14.6067 ± 0.0552982 (W 0.00993814) | · | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.7291 ± 0.0764515 (W 0.0325563) | 19.6319 ± 0.0304937 (W 0.0159037) | 19.7784 ± 0.495285 (W 0.0121718) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.760986 ± 0.00260212 (W 0.0016472) | 0.766286 ± 0.00283122 (W 0.00141701) | 0.681728 ± 0.00148678 (W 0.00136512) | · | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.800805 ± 0.00287564 (W 0.00156661) | 0.799965 ± 0.00181236 (W 0.00157274) | 0.755256 ± 0.00642982 (W 0.0065583) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.769176 ± 0.000935361 (W 0.00138512) | 0.770146 ± 0.00505007 (W 0.00120065) | 0.732577 ± 0.00436191 (W 0.00138361) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.769116 ± 0.008031 (W 0.00114484) | 0.757536 ± 0.00468116 (W 0.00118665) | 0.923351 ± 0.00293092 (W 0.00385333) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00165 ± 5.7735e-06 (W 2.30217e-05) | 0.00161 ± 4.04145e-05 (W 3.36036e-05) | 0.00167 ± 1.52753e-05 (W 2.86356e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01223 ± 0.000127005 (W 2.29412e-05) | 0.01222 ± 2.62742e-05 (W 3.77001e-05) | 0.01143 ± 0.000335887 (W 3.51184e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` (marginal: spread 0.80 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038709 ± 8.3668e-05 (W 2.30695e-05) | 0.038809 ± 0.00187072 (W 3.60597e-05) | 0.038739 ± 0.00301956 (W 4.6521e-05) | · | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090917 ± 0.000345977 (W 5.68524e-05) | 0.091117 ± 0.000173205 (W 0.000113886) | 0.091837 ± 0.000240278 (W 0.000851402) | · | · |  |
| `gemm/192x192x192/b1` | 0.30576 ± 0.000942037 (W 0.0010219) | 0.30523 ± 0.000798269 (W 0.000997968) | 0.3025 ± 0.000872758 (W 0.00109892) | · | · |  |
| `gemm/256x256x256/b1` | 0.729597 ± 0.00345778 (W 0.00128362) | 0.732817 ± 0.00313431 (W 0.00133047) | 0.719108 ± 0.0201894 (W 0.00105326) | · | · |  |
| `gemm/384x384x384/b1` | 2.43256 ± 0.0047519 (W 0.00137774) | 2.42839 ± 0.00666553 (W 0.00173895) | 2.42225 ± 0.0075626 (W 0.00148335) | · | · |  |
| `gemm/512x512x512/b1` | 5.73946 ± 0.011148 (W 0.00408364) | 5.74062 ± 0.00876463 (W 0.00251434) | 8.24826 ± 0.9706 (W 0.191957) | · | 🔵 colmat 1.44× faster than `lapack-aocl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 19.61 ± 0.0156419 (W 0.0136271) | 19.6262 ± 0.0219304 (W 0.0195002) | 19.648 ± 0.0466367 (W 0.00610363) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.797735 ± 0.00207564 (W 0.00188509) | 0.797855 ± 0.00331461 (W 0.00167086) | 0.682219 ± 0.00284612 (W 0.00128207) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.801985 ± 0.0012298 (W 0.0041946) | 0.800715 ± 0.00329175 (W 0.00145351) | 0.829294 ± 0.00240963 (W 0.00162457) | · | · |  |
| `gemm/4096x64x64/b1` | 0.755856 ± 0.000360139 (W 0.00124854) | 0.760366 ± 0.00767279 (W 0.00169227) | 0.846603 ± 0.00579989 (W 0.0016499) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.775096 ± 0.0050523 (W 0.00118555) | 0.767116 ± 0.00264699 (W 0.00118756) | 0.721827 ± 0.00110261 (W 0.00136456) | · | 🔴 colmat 1.07× slower than `lapack-aocl` |  |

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
- measured binary SHA-256: `734375ccd294e388de79068a668246dd5cd45d9d4d64da4fa83a26c7af9a1872`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-aocl-1t --job-id 4623 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T062158Z-p281.5-after-colmat-kernels-aocl-1t/`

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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2959376 kHz, mean 2976212.234 kHz, median 2975788.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1347 sample(s))
</details>

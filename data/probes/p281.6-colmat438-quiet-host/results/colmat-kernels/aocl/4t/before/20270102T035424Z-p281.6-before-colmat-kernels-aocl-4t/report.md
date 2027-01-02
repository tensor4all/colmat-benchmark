# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:00:34.503472Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.00%, worst 66.83% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 50 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.62%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 8.14453e-05 (W 3.49285e-05) | 0.002 ± 7.42765e-05 (W 0.000128997) | 0.00088 ± 5.7735e-06 (W 3.00865e-05) | 🔵 colmat 2.02× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00246 ± 4.72582e-05 (W 7.86588e-05) | 0.010679 ± 0.000664304 (W 0.00065329) | 0.00334 ± 3.60555e-05 (W 6.6106e-05) | 🔵 colmat 4.34× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00587 ± 1.47309e-05 (W 6.05904e-05) | 0.037708 ± 0.00945718 (W 0.00698475) | 0.00666 ± 3.05014e-05 (W 8.5242e-05) | 🔵 colmat 6.42× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01377 ± 3.60555e-05 (W 8.35362e-05) | 0.045589 ± 0.00298426 (W 0.0086717) | 0.013389 ± 8.17333e-05 (W 7.19674e-05) | 🔵 colmat 3.31× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041889 ± 9.88956e-05 (W 4.65532e-05) | 0.077087 ± 0.0012001 (W 0.00155577) | 0.039749 ± 0.00017706 (W 0.000101815) | 🔵 colmat 1.84× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097577 ± 0.000335609 (W 0.000735547) | 0.131905 ± 0.010282 (W 0.0137452) | 0.093537 ± 0.000330807 (W 0.000896783) | 🔵 colmat 1.35× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31965 ± 0.00453097 (W 0.000921329) | 0.3287 ± 0.00322485 (W 0.00419527) | 0.314161 ± 0.0124521 (W 0.00146161) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.785705 ± 0.00191218 (W 0.00385682) | 0.782045 ± 0.00216033 (W 0.0025362) | 0.96413 ± 0.00475367 (W 0.00816996) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60465 ± 0.00370922 (W 0.00587986) | 2.60659 ± 0.0115673 (W 0.00871838) | 2.85007 ± 0.226892 (W 0.0033055) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133876 ± 0.00039281 (W 0.000411974) | 0.187944 ± 0.000752861 (W 0.00102004) | 0.111487 ± 0.00063842 (W 0.000741921) | 🔵 colmat 1.40× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.144226 ± 0.0102874 (W 0.00696507) | 0.208784 ± 0.000401718 (W 0.0143986) | 0.176714 ± 0.0124809 (W 0.00181124) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096987 ± 0.000716961 (W 0.00087888) | 0.122016 ± 0.000970069 (W 0.00109909) | 0.100187 ± 0.00153009 (W 0.000912866) | 🔵 colmat 1.26× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.105197 ± 0.000357837 (W 0.00121012) | 0.119446 ± 0.000648976 (W 0.00132541) | 0.116486 ± 0.000925143 (W 0.000691493) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0009 ± 1e-05 (W 5.78792e-05) | 0.00215 ± 1e-05 (W 0.00013069) | 0.00089 ± 5.7735e-06 (W 3.07278e-05) | 🔵 colmat 2.39× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00245 ± 2.64575e-05 (W 6.08276e-05) | 0.010789 ± 0.000516595 (W 0.000915342) | 0.0033 ± 8.68351e-05 (W 0.000122597) | 🔵 colmat 4.40× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00585 ± 0.000173877 (W 2.91239e-05) | 0.037119 ± 0.00871322 (W 0.00828982) | 0.00673 ± 1.73205e-05 (W 0.000110798) | 🔵 colmat 6.35× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013709 ± 4.51331e-05 (W 6.92337e-05) | 0.028819 ± 0.0110455 (W 0.0105228) | 0.01352 ± 7e-05 (W 0.000110351) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041888 ± 0.000184708 (W 0.000165787) | 0.077857 ± 0.000948936 (W 0.00122974) | 0.039829 ± 0.000135192 (W 8.05065e-05) | 🔵 colmat 1.86× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097397 ± 0.000479563 (W 0.000252702) | 0.126606 ± 0.00419786 (W 0.0122598) | 0.094647 ± 0.000431084 (W 0.000196672) | 🔵 colmat 1.30× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.3235 ± 0.00221618 (W 0.000959764) | 0.32977 ± 0.00213534 (W 0.00405479) | 0.31413 ± 0.00255004 (W 0.0011521) | · | · |  |
| `gemm/512x512x512/b1` | 0.784696 ± 0.000625825 (W 0.00231788) | 0.784425 ± 0.00119754 (W 0.00263244) | 1.51954 ± 0.0281765 (W 0.00586651) | · | 🔵 colmat 1.94× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60097 ± 0.00805029 (W 0.0105663) | 2.60169 ± 0.00621534 (W 0.00849659) | 3.07245 ± 0.284739 (W 0.00329308) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096026 ± 0.000555416 (W 0.000816866) | 0.406897 ± 0.00909921 (W 0.0119068) | 0.100076 ± 0.000455204 (W 0.00108206) | 🔵 colmat 4.24× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.148856 ± 0.00929664 (W 0.00997915) | 0.184374 ± 0.00321612 (W 0.00255012) | 0.183804 ± 0.00193042 (W 0.00113837) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106976 ± 0.00138376 (W 0.000403819) | 0.119656 ± 0.000406735 (W 0.00157651) | 0.129286 ± 0.00189888 (W 0.000877417) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097927 ± 0.000498932 (W 0.000156103) | 0.121016 ± 0.000816364 (W 0.00114617) | 0.099596 ± 0.00128733 (W 0.000154045) | 🔵 colmat 1.24× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001499 ± 4.59384e-05 (W 1.92354e-05) | 0.00329 ± 1.1547e-05 (W 2.89517e-05) | 0.00246 ± 5.19615e-05 (W 8.56154e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006929 ± 0.000328309 (W 7.87166e-05) | 0.0196 ± 0.000684434 (W 0.000859303) | 0.00761 ± 2.51661e-05 (W 5.18102e-05) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.88 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020519 ± 6.1101e-05 (W 4.75731e-05) | 0.038358 ± 0.00135239 (W 0.00576558) | 0.0213 ± 1.00167e-05 (W 0.000114036) | 🔵 colmat 1.87× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047089 ± 4.89932e-05 (W 8.4884e-05) | 0.065788 ± 0.00239588 (W 0.00112704) | 0.047638 ± 0.000189869 (W 0.000971889) | 🔵 colmat 1.40× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156095 ± 0.000478853 (W 0.000247285) | 0.159265 ± 0.000357631 (W 0.00133878) | 0.158495 ± 0.00117108 (W 0.00109096) | · | · |  |
| `gemm/256x256x256/b1` | 0.383038 ± 0.00677525 (W 0.00174571) | 0.382318 ± 0.000993496 (W 0.00156963) | 0.435946 ± 0.000980485 (W 0.00140719) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23268 ± 0.00229948 (W 0.0020863) | 1.23471 ± 0.00024924 (W 0.0024405) | 1.27725 ± 0.0105046 (W 0.00289142) | · | · |  |
| `gemm/512x512x512/b1` | 2.91672 ± 0.0135 (W 0.00431857) | 2.92702 ± 0.00896293 (W 0.00603845) | 3.41193 ± 0.00580271 (W 0.00976913) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.94793 ± 0.0211661 (W 0.0134559) | 9.93655 ± 0.0233304 (W 0.00699424) | 12.9196 ± 0.0174214 (W 0.0105048) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.391118 ± 0.00411882 (W 0.00162197) | 0.560542 ± 0.00122523 (W 0.00170638) | 0.387357 ± 0.00104528 (W 0.00198636) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.408547 ± 0.000935081 (W 0.00294281) | 0.489394 ± 0.000416998 (W 0.00370143) | 0.370649 ± 0.00137101 (W 0.0021868) | 🔵 colmat 1.20× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.375948 ± 0.000375011 (W 0.00119167) | 0.400407 ± 0.000804674 (W 0.00744666) | 0.380928 ± 0.00318711 (W 0.00100421) | 🔵 colmat 1.07× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382708 ± 0.000220659 (W 0.00108898) | 0.395977 ± 0.000552612 (W 0.00165567) | 0.416926 ± 0.00283278 (W 0.000890181) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00159 ± 4.04145e-05 (W 3.27109e-05) | 0.00329 ± 1.73205e-05 (W 2.70185e-05) | 0.002499 ± 2.09841e-05 (W 7.19319e-05) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00729 ± 0.000246408 (W 0.000126733) | 0.01866 ± 0.00139334 (W 0.00211032) | 0.00781 ± 4.50925e-05 (W 4.97323e-05) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.85 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020489 ± 6.65833e-05 (W 4.80135e-05) | 0.041339 ± 0.00201773 (W 0.00293529) | 0.021549 ± 4.99032e-05 (W 8.80806e-05) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047009 ± 2.46374e-05 (W 0.000166548) | 0.064678 ± 0.00157703 (W 0.00447996) | 0.050178 ± 0.000142945 (W 0.000147025) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.156895 ± 0.000231589 (W 0.000829681) | 0.159145 ± 0.000308923 (W 0.00148774) | 0.165955 ± 0.00114316 (W 0.00122945) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.373018 ± 0.00755881 (W 0.0016489) | 0.382728 ± 0.000768397 (W 0.00100939) | 0.489705 ± 0.0019507 (W 0.00106342) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23616 ± 0.00127013 (W 0.00372242) | 1.23437 ± 0.000913701 (W 0.00244029) | 1.34033 ± 0.00151382 (W 0.00363051) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.9242 ± 0.00508873 (W 0.00566202) | 2.91466 ± 0.00851531 (W 0.002865) | 3.85915 ± 0.0568607 (W 0.00459241) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.94393 ± 0.0144357 (W 0.0107178) | 9.97579 ± 0.0139536 (W 0.00981545) | 13.0536 ± 0.128305 (W 0.0105495) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345699 ± 0.000602329 (W 0.000955756) | 0.988379 ± 0.00111369 (W 0.00563509) | 0.391758 ± 0.00173335 (W 0.00127313) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.412217 ± 0.0024217 (W 0.00188374) | 0.466175 ± 0.00226817 (W 0.00331519) | 0.412327 ± 0.00173865 (W 0.00294989) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.382518 ± 0.000772615 (W 0.00155373) | 0.398818 ± 0.00157804 (W 0.00168619) | 0.475754 ± 0.00146763 (W 0.00241649) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376448 ± 0.00236057 (W 0.00126582) | 0.403348 ± 0.0035131 (W 0.00329989) | 0.394697 ± 0.0026601 (W 0.00106914) | 🔵 colmat 1.07× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 6.35085e-06 (W 2.38747e-05) | 0.00167 ± 7.23418e-05 (W 0.000111607) | 0.00182 ± 5.68624e-05 (W 4.54973e-05) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00174 ± 5.03322e-05 (W 0.000205134) | 0.00604 ± 0.000236432 (W 0.000496559) | 0.00307 ± 2.25167e-05 (W 8.51481e-05) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00364 ± 9.53939e-05 (W 8.00262e-05) | 0.019059 ± 0.000228983 (W 0.00074522) | 0.0048 ± 5e-05 (W 4.90632e-05) | 🔵 colmat 5.24× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00727 ± 0.000140571 (W 8.21584e-05) | 0.044799 ± 0.00489476 (W 0.00424141) | 0.00756 ± 7.20902e-05 (W 0.000102114) | 🔵 colmat 6.16× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020859 ± 2.51661e-05 (W 3.34559e-05) | 0.115466 ± 0.000655769 (W 0.0207401) | 0.027079 ± 8.18535e-05 (W 0.000134373) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050308 ± 0.000231805 (W 0.000171337) | 0.130746 ± 0.00344309 (W 0.0228113) | 0.047228 ± 7.50555e-05 (W 8.34644e-05) | 🔵 colmat 2.60× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.158315 ± 0.000242693 (W 0.000320894) | 0.226652 ± 0.00321423 (W 0.00543525) | 0.153125 ± 0.000531445 (W 0.000974869) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.372068 ± 0.0028577 (W 0.00213533) | 0.439656 ± 0.00324569 (W 0.0196788) | 0.472625 ± 0.00671701 (W 0.00233876) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.29194 ± 0.00627311 (W 0.00660636) | 1.29539 ± 0.00521826 (W 0.00371092) | 1.33821 ± 0.00713572 (W 0.00412513) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063838 ± 0.000566657 (W 0.000216333) | 0.177834 ± 0.000215523 (W 0.000871833) | 0.049538 ± 0.00297745 (W 0.000259866) | 🔵 colmat 2.79× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.049239 ± 0.00108235 (W 0.000288565) | 0.084708 ± 0.00171634 (W 0.00149386) | 0.049688 ± 0.000359212 (W 0.000787457) | 🔵 colmat 1.72× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.046648 ± 0.000115326 (W 9.3195e-05) | 0.060338 ± 4.58258e-05 (W 0.000621506) | 0.047988 ± 0.0003139 (W 9.79505e-05) | 🔵 colmat 1.29× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.054028 ± 0.00184259 (W 0.000200175) | 0.066418 ± 0.000361156 (W 0.0011235) | 0.058958 ± 0.000557345 (W 0.000850835) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 0 (W 2.28035e-05) | 0.00177 ± 8.544e-05 (W 5.28507e-05) | 0.001679 ± 9.61787e-05 (W 8.40131e-05) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00182 ± 5.1316e-05 (W 9.83362e-05) | 0.00554 ± 0.000117304 (W 0.000858976) | 0.00306 ± 1e-05 (W 6.91375e-05) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00355 ± 4.04145e-05 (W 0.000120706) | 0.019299 ± 0.000607152 (W 0.00070772) | 0.00491 ± 3.84318e-05 (W 0.000111347) | 🔵 colmat 5.44× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00665 ± 0.000127005 (W 5.64562e-05) | 0.045239 ± 0.00038553 (W 0.00513055) | 0.00774 ± 1e-05 (W 0.000102616) | 🔵 colmat 6.80× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020869 ± 9.50807e-05 (W 3.60458e-05) | 0.114716 ± 0.00106381 (W 0.0235074) | 0.027729 ± 0.000121244 (W 0.000130882) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050478 ± 4.50925e-05 (W 0.000220491) | 0.119187 ± 0.00269101 (W 0.0111588) | 0.048489 ± 7.29178e-05 (W 0.000191406) | 🔵 colmat 2.36× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.158495 ± 0.000283038 (W 0.000677699) | 0.231233 ± 0.00140233 (W 0.00410685) | 0.154885 ± 0.000296704 (W 0.000253673) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.370648 ± 0.001699 (W 0.00126452) | 0.427867 ± 0.0137209 (W 0.0157765) | 0.458756 ± 0.0476757 (W 0.00184078) | 🔵 colmat 1.15× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29428 ± 0.00334351 (W 0.00584937) | 1.29491 ± 0.00372259 (W 0.00369319) | 1.34204 ± 0.00745963 (W 0.00299284) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085117 ± 0.000194679 (W 0.000162198) | 0.240612 ± 0.00040202 (W 0.00249396) | 0.126066 ± 0.000330051 (W 0.00101198) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.056508 ± 0.00042336 (W 0.000189605) | 0.067138 ± 0.000651383 (W 0.000785487) | 0.062368 ± 0.00136324 (W 0.00121925) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.053738 ± 0.00195633 (W 0.000116453) | 0.065428 ± 0.00122361 (W 0.00202688) | 0.058678 ± 0.000607975 (W 0.00070305) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046579 ± 0.000105987 (W 9.25376e-05) | 0.061558 ± 0.000330202 (W 0.00132128) | 0.048189 ± 0.000193753 (W 0.000838371) | 🔵 colmat 1.32× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 4e-05 (W 4.69042e-05) | 0.00271 ± 8.0829e-05 (W 0.000130802) | 0.00216 ± 3.21455e-05 (W 6.76018e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00382 ± 6.245e-05 (W 0.000137368) | 0.013949 ± 0.000395011 (W 0.000370388) | 0.004589 ± 4.38216e-05 (W 0.00010872) | 🔵 colmat 3.65× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01064 ± 0.000179268 (W 6.88934e-05) | 0.043469 ± 0.000187751 (W 0.00922025) | 0.0113 ± 2.3388e-05 (W 7.28848e-05) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024649 ± 3.21455e-05 (W 5.37699e-05) | 0.044588 ± 0.00723932 (W 0.00834059) | 0.024619 ± 0.000149778 (W 6.62669e-05) | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.70 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077518 ± 9.58662e-05 (W 9.92134e-05) | 0.110516 ± 0.00112167 (W 0.00186374) | 0.077318 ± 0.000140524 (W 0.000152749) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.184344 ± 0.00118374 (W 0.00122639) | 0.211543 ± 0.00381295 (W 0.00639001) | 0.183474 ± 0.00316838 (W 0.000796637) | 🔵 colmat 1.15× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.615731 ± 0.00142638 (W 0.00165624) | 0.61953 ± 0.00128702 (W 0.00326715) | 0.608921 ± 0.00176938 (W 0.00139118) | · | · |  |
| `gemm/512x512x512/b1` | 1.47867 ± 0.00273635 (W 0.00404699) | 1.47718 ± 0.000220863 (W 0.00257678) | 2.03034 ± 0.00893079 (W 0.0122106) | · | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.93873 ± 0.00346161 (W 0.00533828) | 4.96247 ± 0.00351145 (W 0.0104184) | 5.03591 ± 0.0436451 (W 0.00756411) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209703 ± 0.000563229 (W 0.000719578) | 0.283481 ± 0.000672409 (W 0.00123555) | 0.206563 ± 0.00120403 (W 0.00129146) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.206494 ± 0.00103821 (W 0.00201387) | 0.260562 ± 0.000407717 (W 0.00814404) | 0.195714 ± 0.000565803 (W 0.00183825) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193954 ± 0.000776552 (W 0.000534179) | 0.217323 ± 0.00123427 (W 0.00165074) | 0.186194 ± 0.00143186 (W 0.000823626) | 🔵 colmat 1.12× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193374 ± 0.000842397 (W 0.000953609) | 0.204754 ± 0.000705484 (W 0.00121094) | 0.218304 ± 0.00378581 (W 0.000928481) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00113 ± 4.64794e-05 (W 5.56776e-05) | 0.00273 ± 7.63763e-05 (W 0.000111221) | 0.00208 ± 3.78594e-05 (W 0.000100349) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00392 ± 7.02377e-05 (W 7.77817e-05) | 0.01339 ± 0.000361788 (W 0.000681864) | 0.00456 ± 4.72582e-05 (W 9.56724e-05) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010649 ± 0.000302875 (W 6.66123e-05) | 0.042159 ± 0.0095378 (W 0.00940832) | 0.01125 ± 0.000164531 (W 7.51552e-05) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.93 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024639 ± 0.00011 (W 4.77514e-05) | 0.052108 ± 0.00225362 (W 0.00557021) | 0.025179 ± 5.50757e-05 (W 9.85809e-05) | 🔵 colmat 2.11× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077758 ± 0.000294551 (W 9.58452e-05) | 0.108656 ± 0.00145883 (W 0.00144029) | 0.077758 ± 0.000132855 (W 0.000141652) | 🔵 colmat 1.40× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.182775 ± 0.000400184 (W 0.00107697) | 0.212843 ± 0.000151767 (W 0.00238489) | 0.183275 ± 0.0014168 (W 0.000879301) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.614271 ± 0.000333242 (W 0.00170684) | 0.61714 ± 0.00132906 (W 0.00202907) | 0.613 ± 0.00107109 (W 0.00207633) | · | · |  |
| `gemm/512x512x512/b1` | 1.47756 ± 0.00182321 (W 0.00235788) | 1.47923 ± 0.00228861 (W 0.00326689) | 3.63186 ± 0.013021 (W 0.00672641) | · | 🔵 colmat 2.46× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94121 ± 0.00886808 (W 0.00335339) | 4.95622 ± 0.0115567 (W 0.00686968) | 5.08683 ± 0.0386108 (W 0.0045506) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202374 ± 0.000274512 (W 0.0015) | 0.522113 ± 0.00233677 (W 0.0109055) | 0.173764 ± 0.000685006 (W 0.000793683) | 🔵 colmat 2.58× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.204424 ± 0.000944472 (W 0.00166448) | 0.233563 ± 0.000570132 (W 0.00294544) | 0.219533 ± 0.000888219 (W 0.00324906) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.195073 ± 0.000729116 (W 0.00108312) | 0.204823 ± 0.000383511 (W 0.00139499) | 0.237523 ± 0.001425 (W 0.00305172) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193524 ± 0.000682959 (W 0.000885003) | 0.217023 ± 0.000738196 (W 0.00103219) | 0.189474 ± 0.00250178 (W 0.00107987) | 🔵 colmat 1.12× faster than `faer` | · |  |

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
- measured binary SHA-256: `a657ce4a8327eb01e5cad651a9c2bae4b5ccdb92f566c63f81ee074ffdd1a891`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-aocl-4t --job-id 10955 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T035424Z-p281.6-before-colmat-kernels-aocl-4t/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2941801.218 kHz, median 2966532.0 kHz; max 46.75 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1170 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (42 sample(s) across 8 cell(s); recorded; run kept).**
</details>

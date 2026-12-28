# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:35:10.356135Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.11%, worst 40.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.66%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00082 ± 2.3094e-05 (W 2.58844e-05) | 0.00206 ± 8.32666e-05 (W 8.6569e-05) | 0.00088 ± 1.52753e-05 (W 3.97492e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00254 ± 0.000109697 (W 8.92749e-05) | 0.01082 ± 0.0002395 (W 0.000851505) | 0.00327 ± 6.65833e-05 (W 0.00011726) | 🔵 colmat 4.26× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00589 ± 2.88675e-05 (W 5.26327e-05) | 0.038418 ± 0.000497213 (W 0.00738022) | 0.00666 ± 5.9808e-05 (W 6.72027e-05) | 🔵 colmat 6.52× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01369 ± 6.29312e-05 (W 6.61914e-05) | 0.035959 ± 0.00613977 (W 0.012842) | 0.01345 ± 8.50706e-05 (W 0.000131237) | 🔵 colmat 2.63× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042039 ± 0.000179751 (W 0.000105921) | 0.076888 ± 0.000689239 (W 0.00247741) | 0.039779 ± 0.000287698 (W 0.000139091) | 🔵 colmat 1.83× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097447 ± 0.000455448 (W 0.000294415) | 0.131906 ± 0.00503286 (W 0.0118596) | 0.094437 ± 0.000689952 (W 0.000242136) | 🔵 colmat 1.35× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32139 ± 0.00209879 (W 0.00100896) | 0.328619 ± 0.00275207 (W 0.00471585) | 0.31573 ± 0.0131582 (W 0.00160803) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.781616 ± 0.00326628 (W 0.00278254) | 0.781086 ± 0.000934664 (W 0.00189761) | 0.97168 ± 0.010428 (W 0.00720892) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.61075 ± 0.0116199 (W 0.0100871) | 2.60703 ± 0.00581571 (W 0.00643206) | 2.9909 ± 0.0299225 (W 0.00717613) | · | 🔵 colmat 1.15× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.134175 ± 0.000451863 (W 0.00115921) | 0.186904 ± 0.00109829 (W 0.000736851) | 0.111857 ± 0.00074546 (W 0.000851444) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.172565 ± 0.000289885 (W 0.00208768) | 0.207544 ± 0.0011774 (W 0.00243402) | 0.190204 ± 0.00183675 (W 0.0165759) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.94 of the difference) |  |
| `gemm/4096x64x64/b1` | 0.097347 ± 0.000259679 (W 0.00028543) | 0.120727 ± 0.000636072 (W 0.0011464) | 0.098657 ± 0.00131184 (W 0.00104249) | 🔵 colmat 1.24× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.105827 ± 0.00126409 (W 0.000284306) | 0.118576 ± 0.000709389 (W 0.00179861) | 0.119466 ± 0.00113212 (W 0.000544076) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00083 ± 3.60555e-05 (W 2.50998e-05) | 0.002049 ± 9.17624e-05 (W 3.43103e-05) | 0.00089 ± 1e-05 (W 3.36155e-05) | 🔵 colmat 2.47× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00238 ± 9.53939e-05 (W 7.22025e-05) | 0.01131 ± 0.000258109 (W 0.000923396) | 0.00328 ± 9.13072e-05 (W 0.000104976) | 🔵 colmat 4.75× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00588 ± 0.000165862 (W 3.03315e-05) | 0.038788 ± 0.000811037 (W 0.0089178) | 0.00677 ± 2.3388e-05 (W 7.24928e-05) | 🔵 colmat 6.60× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01377 ± 0.000114136 (W 6.53781e-05) | 0.052639 ± 0.00773707 (W 0.00930682) | 0.01356 ± 6.50922e-05 (W 0.0001175) | 🔵 colmat 3.82× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041689 ± 1.0504e-05 (W 8.07416e-05) | 0.076258 ± 0.000757232 (W 0.00172266) | 0.039879 ± 0.000325115 (W 0.00016983) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.097627 ± 0.000185203 (W 0.000281247) | 0.130956 ± 0.013663 (W 0.0112554) | 0.093877 ± 0.00260079 (W 0.000489612) | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.79 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.3211 ± 0.00211285 (W 0.00163548) | 0.32898 ± 0.00191507 (W 0.00425853) | 0.33856 ± 0.0182264 (W 0.00166642) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.783865 ± 0.00409647 (W 0.00229748) | 0.782385 ± 0.000577426 (W 0.00337013) | 1.50567 ± 0.0202382 (W 0.00394849) | · | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60345 ± 0.00883754 (W 0.00865097) | 2.6132 ± 0.00546008 (W 0.00686067) | 3.13467 ± 0.28004 (W 0.0100847) | · | 🔵 colmat 1.20× faster than `lapack-aocl` (marginal: spread 0.92 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096047 ± 0.000278388 (W 0.00104182) | 0.410407 ± 0.0027393 (W 0.00288545) | 0.100377 ± 0.000445234 (W 0.000612144) | 🔵 colmat 4.27× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.168154 ± 0.00123404 (W 0.00671028) | 0.182974 ± 0.000120583 (W 0.013027) | 0.176674 ± 0.00690115 (W 0.0059956) | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.88 of the difference) | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106837 ± 0.000732234 (W 0.000421983) | 0.118106 ± 0.000557258 (W 0.00113896) | 0.132706 ± 0.00302968 (W 0.0017851) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097637 ± 0.000240583 (W 0.00023629) | 0.121876 ± 0.000893678 (W 0.000597034) | 0.098627 ± 0.00103467 (W 0.000329392) | 🔵 colmat 1.25× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00155 ± 3.60555e-05 (W 7.36885e-05) | 0.00329 ± 5.7735e-06 (W 2.90207e-05) | 0.0025 ± 4.04145e-05 (W 9.30494e-05) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00693 ± 0.00025697 (W 7.09225e-05) | 0.019589 ± 0.000396274 (W 0.00121426) | 0.007649 ± 2.28108e-05 (W 7.77123e-05) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020539 ± 8.27063e-05 (W 4.48921e-05) | 0.039799 ± 0.00165122 (W 0.00300366) | 0.021309 ± 2.3388e-05 (W 6.84054e-05) | 🔵 colmat 1.94× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046888 ± 0.0001045 (W 7.23001e-05) | 0.065948 ± 0.00163918 (W 0.00281898) | 0.047878 ± 0.000223227 (W 0.000134437) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.155826 ± 0.000291377 (W 0.00075275) | 0.158885 ± 0.00023058 (W 0.0012181) | 0.157725 ± 0.00133702 (W 0.000823152) | · | · |  |
| `gemm/256x256x256/b1` | 0.371959 ± 0.00800148 (W 0.00143618) | 0.382588 ± 0.000435469 (W 0.00133955) | 0.434316 ± 0.000604665 (W 0.0018063) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23914 ± 0.00102153 (W 0.00222051) | 1.23377 ± 0.00173982 (W 0.00105427) | 1.27403 ± 0.00125674 (W 0.00215681) | · | · |  |
| `gemm/512x512x512/b1` | 2.92444 ± 0.0135073 (W 0.00555724) | 2.91263 ± 0.0062283 (W 0.00967142) | 3.42382 ± 0.0448226 (W 0.0040741) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0116 ± 0.0263902 (W 0.0168609) | 9.97506 ± 0.0239411 (W 0.00955041) | 13.063 ± 0.0463079 (W 0.0101354) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.390238 ± 0.00275162 (W 0.00127647) | 0.559933 ± 0.00394076 (W 0.00207657) | 0.397387 ± 0.00421691 (W 0.00200412) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.406358 ± 0.000665335 (W 0.0027527) | 0.495584 ± 0.000176353 (W 0.00316877) | 0.372868 ± 0.00445272 (W 0.00255972) | 🔵 colmat 1.22× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.374248 ± 0.00126611 (W 0.00121544) | 0.406848 ± 0.00187033 (W 0.00342161) | 0.380388 ± 0.000475079 (W 0.000895729) | 🔵 colmat 1.09× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384058 ± 0.00161158 (W 0.00132452) | 0.397228 ± 0.00106349 (W 0.00144241) | 0.411317 ± 0.0034716 (W 0.00115018) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00152 ± 5.56776e-05 (W 4.14729e-05) | 0.003289 ± 6.08276e-06 (W 3.28634e-05) | 0.00254 ± 1.73205e-05 (W 6.6106e-05) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.007069 ± 0.000231726 (W 7.2926e-05) | 0.019679 ± 0.000378414 (W 0.00177355) | 0.00787 ± 2.88675e-05 (W 7.80141e-05) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020439 ± 3.64737e-05 (W 6.61082e-05) | 0.040159 ± 0.00308215 (W 0.005825) | 0.02152 ± 6.37207e-05 (W 8.45831e-05) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047059 ± 0.00011537 (W 9.01127e-05) | 0.065958 ± 9.16515e-05 (W 0.00521599) | 0.049859 ± 9.61787e-05 (W 9.41552e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.155835 ± 5.85947e-05 (W 0.000277435) | 0.158405 ± 0.000760022 (W 0.000960172) | 0.165255 ± 0.00347454 (W 0.000880749) | · | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) |  |
| `gemm/256x256x256/b1` | 0.370698 ± 0.000606512 (W 0.00183633) | 0.382548 ± 0.000611337 (W 0.00133375) | 0.506724 ± 0.00328765 (W 0.0020676) | · | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23554 ± 0.00119089 (W 0.00179521) | 1.23271 ± 0.00101262 (W 0.0018441) | 1.34054 ± 0.00555207 (W 0.00225559) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.92269 ± 0.00379733 (W 0.00442149) | 2.91388 ± 0.00222063 (W 0.00547615) | 3.92683 ± 0.0632925 (W 0.0046661) | · | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.97055 ± 0.0323398 (W 0.00805003) | 9.97029 ± 0.0323943 (W 0.00571469) | 13.0921 ± 0.0159106 (W 0.00877859) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34637 ± 0.000889521 (W 0.00184394) | 0.988109 ± 0.00161093 (W 0.00317962) | 0.392467 ± 0.000973848 (W 0.00153616) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.407697 ± 0.000988989 (W 0.00295177) | 0.466016 ± 0.00113613 (W 0.00396511) | 0.414407 ± 0.00274234 (W 0.00177973) | 🔵 colmat 1.14× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.383848 ± 0.00126623 (W 0.0014227) | 0.397898 ± 0.000870925 (W 0.00168302) | 0.469095 ± 0.00227759 (W 0.00155659) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.375318 ± 0.000985207 (W 0.00131528) | 0.405337 ± 0.00438511 (W 0.005364) | 0.397598 ± 0.00123657 (W 0.00163966) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 2.34521e-05) | 0.00171 ± 3.4641e-05 (W 0.000131415) | 0.00178 ± 4.93288e-05 (W 7.48331e-05) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00167 ± 9.16515e-05 (W 0.000153724) | 0.00568 ± 0.000279136 (W 0.000884132) | 0.00303 ± 1.1547e-05 (W 0.000110589) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00329 ± 2.91605e-05 (W 6.61906e-05) | 0.019309 ± 0.000213854 (W 0.000692086) | 0.004859 ± 9.50807e-05 (W 9.42083e-05) | 🔵 colmat 5.87× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007 ± 0.000289885 (W 9.67946e-05) | 0.044848 ± 0.000321299 (W 0.00331868) | 0.00769 ± 5.00033e-05 (W 0.000108491) | 🔵 colmat 6.41× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02098 ± 8.20183e-05 (W 3.09063e-05) | 0.116076 ± 0.000498184 (W 0.0212506) | 0.026979 ± 7.57188e-05 (W 0.000112469) | 🔵 colmat 5.53× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050829 ± 0.000188945 (W 0.000240758) | 0.129956 ± 0.00407285 (W 0.0106601) | 0.047229 ± 0.000136504 (W 6.54316e-05) | 🔵 colmat 2.56× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.157555 ± 0.000444016 (W 0.000724534) | 0.229473 ± 0.00212392 (W 0.00435549) | 0.153026 ± 0.00199862 (W 0.000697313) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.370648 ± 0.000220742 (W 0.00179321) | 0.442786 ± 0.0030817 (W 0.0153488) | 0.460775 ± 0.0132065 (W 0.00227773) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29309 ± 0.0013092 (W 0.00622061) | 1.29371 ± 0.00484501 (W 0.00414402) | 1.34529 ± 0.00843114 (W 0.00201851) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063288 ± 0.000930394 (W 0.000181852) | 0.177995 ± 9.75722e-05 (W 0.00127889) | 0.049249 ± 0.000313938 (W 0.000178158) | 🔵 colmat 2.81× faster than `faer` | 🔴 colmat 1.29× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.049858 ± 0.000439773 (W 0.000155571) | 0.084697 ± 0.00172939 (W 0.00128822) | 0.049698 ± 0.000320001 (W 0.000328322) | 🔵 colmat 1.70× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.046739 ± 0.000359212 (W 0.000116929) | 0.060738 ± 0.000648614 (W 0.000655118) | 0.047719 ± 2.62742e-05 (W 0.000163646) | 🔵 colmat 1.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052148 ± 0.000425931 (W 8.16701e-05) | 0.065808 ± 0.0011115 (W 0.00148745) | 0.056838 ± 0.000417892 (W 0.0010538) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.73205e-05 (W 2.16795e-05) | 0.00168 ± 6.9282e-05 (W 9.71082e-05) | 0.00175 ± 5.50757e-05 (W 7.36885e-05) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00184 ± 0.000108167 (W 6.18886e-05) | 0.00608 ± 0.000101573 (W 0.00038159) | 0.00304 ± 3.10966e-05 (W 4.71402e-05) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00358 ± 0.000118462 (W 0.000115456) | 0.019459 ± 9.75551e-05 (W 0.000839642) | 0.00481 ± 2.64575e-05 (W 9.3692e-05) | 🔵 colmat 5.44× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006589 ± 0.000141234 (W 8.72771e-05) | 0.044358 ± 0.000428354 (W 0.00379022) | 0.00772 ± 5.80259e-05 (W 6.58043e-05) | 🔵 colmat 6.73× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020909 ± 6.55744e-05 (W 6.42511e-05) | 0.113506 ± 0.000395298 (W 0.0242529) | 0.027719 ± 7.0946e-05 (W 0.000776777) | 🔵 colmat 5.43× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050509 ± 6.16468e-05 (W 0.000307791) | 0.128416 ± 0.00788911 (W 0.0130316) | 0.048399 ± 6.71342e-05 (W 8.56639e-05) | 🔵 colmat 2.54× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158255 ± 0.00057761 (W 0.000718074) | 0.228193 ± 0.00254159 (W 0.00397936) | 0.155695 ± 0.000473716 (W 0.00144372) | 🔵 colmat 1.44× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.370348 ± 0.00703578 (W 0.00206742) | 0.438156 ± 0.00960902 (W 0.0125459) | 0.487915 ± 0.00309266 (W 0.00232887) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.29636 ± 0.00120069 (W 0.00613749) | 1.29254 ± 0.00150702 (W 0.00566259) | 1.33708 ± 0.00610435 (W 0.00336439) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085227 ± 0.000286182 (W 0.000129747) | 0.242963 ± 0.0013139 (W 0.00596463) | 0.126206 ± 0.000280951 (W 0.00102648) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.057128 ± 0.000884251 (W 0.000195955) | 0.066667 ± 0.000210658 (W 0.00119602) | 0.063309 ± 0.000473642 (W 0.00127927) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.051868 ± 0.00022745 (W 0.00089719) | 0.066157 ± 0.000110002 (W 0.00160167) | 0.058128 ± 0.000655769 (W 0.00066541) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046829 ± 0.000638148 (W 0.000106702) | 0.060158 ± 0.000266521 (W 0.000853052) | 0.047718 ± 2.66521e-05 (W 0.000181582) | 🔵 colmat 1.28× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00108 ± 3.78594e-05 (W 4.12311e-05) | 0.00279 ± 5.68624e-05 (W 6.94982e-05) | 0.0021 ± 6.65833e-05 (W 7.1624e-05) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00386 ± 8.02932e-05 (W 0.000100679) | 0.01367 ± 9.41293e-05 (W 0.000432194) | 0.004679 ± 0.000105642 (W 8.36851e-05) | 🔵 colmat 3.54× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01098 ± 0.000268887 (W 0.000255296) | 0.043128 ± 0.000676373 (W 0.00735708) | 0.011279 ± 1.12694e-05 (W 7.6186e-05) | 🔵 colmat 3.93× faster than `faer` | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024779 ± 3.06649e-05 (W 7.75648e-05) | 0.050358 ± 0.000989747 (W 0.008673) | 0.024599 ± 4.63717e-05 (W 0.000125169) | 🔵 colmat 2.03× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.077708 ± 0.000149221 (W 7.54142e-05) | 0.111156 ± 0.00160767 (W 0.00319383) | 0.077318 ± 9.07028e-05 (W 0.000131827) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.184484 ± 0.00151882 (W 0.0013165) | 0.210974 ± 0.000159615 (W 0.0041322) | 0.186584 ± 0.00317089 (W 0.00098775) | 🔵 colmat 1.14× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.6183 ± 0.00120912 (W 0.00161152) | 0.617741 ± 0.00111359 (W 0.00232008) | 0.608771 ± 0.00121613 (W 0.00133046) | · | · |  |
| `gemm/512x512x512/b1` | 1.47852 ± 0.00118785 (W 0.00379731) | 1.47875 ± 0.00297907 (W 0.00309772) | 2.04068 ± 0.00901202 (W 0.00829215) | · | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95107 ± 0.00794316 (W 0.00926724) | 4.94521 ± 0.00561774 (W 0.00869255) | 5.03759 ± 0.00436859 (W 0.00799155) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209753 ± 0.000168226 (W 0.00116369) | 0.283591 ± 0.000223681 (W 0.00193832) | 0.207003 ± 0.000243797 (W 0.000934471) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.207394 ± 0.00129817 (W 0.00190154) | 0.262421 ± 0.000535677 (W 0.00949673) | 0.196194 ± 0.000805316 (W 0.00211488) | 🔵 colmat 1.27× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193784 ± 0.000181475 (W 0.000967378) | 0.215553 ± 0.000667633 (W 0.00146168) | 0.185434 ± 0.00133653 (W 0.000950353) | 🔵 colmat 1.11× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195484 ± 0.000658863 (W 0.000773903) | 0.204574 ± 0.00153533 (W 0.00130972) | 0.213763 ± 0.00112953 (W 0.00120902) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00109 ± 3.05505e-05 (W 3.03315e-05) | 0.00279 ± 2.88675e-05 (W 8.56283e-05) | 0.00213 ± 6.55744e-05 (W 9.95992e-05) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003879 ± 0.000151681 (W 3.56258e-05) | 0.013809 ± 0.000158178 (W 0.000534887) | 0.00464 ± 6.80686e-05 (W 7.87731e-05) | 🔵 colmat 3.56× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01068 ± 0.000107751 (W 3.8695e-05) | 0.043208 ± 0.00997972 (W 0.00967351) | 0.01136 ± 8.02081e-05 (W 0.000127024) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02475 ± 8.05005e-05 (W 7.1624e-05) | 0.048608 ± 0.00581489 (W 0.00612828) | 0.025229 ± 3.10966e-05 (W 6.20097e-05) | 🔵 colmat 1.96× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077627 ± 0.000221315 (W 0.000106066) | 0.110256 ± 0.000633993 (W 0.00333154) | 0.077557 ± 0.000266646 (W 0.000134206) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183134 ± 0.00138808 (W 0.000954751) | 0.212833 ± 0.00687065 (W 0.00621934) | 0.185124 ± 0.0100158 (W 0.000769458) | 🔵 colmat 1.16× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.626241 ± 0.0066216 (W 0.00176838) | 0.618431 ± 0.00100596 (W 0.00219235) | 0.612851 ± 0.00125954 (W 0.00215541) | · | · |  |
| `gemm/512x512x512/b1` | 1.48017 ± 0.00202746 (W 0.00226524) | 1.47653 ± 0.00241493 (W 0.00378925) | 3.62304 ± 0.0198501 (W 0.00571979) | · | 🔵 colmat 2.45× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.95074 ± 0.0044512 (W 0.00909676) | 4.94185 ± 0.00503497 (W 0.00726207) | 5.07527 ± 0.0409302 (W 0.00699881) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202443 ± 0.0004236 (W 0.00131289) | 0.523934 ± 0.000731066 (W 0.00493076) | 0.174275 ± 0.000271539 (W 0.00112479) | 🔵 colmat 2.59× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.206143 ± 0.000847341 (W 0.00211858) | 0.234543 ± 0.00163414 (W 0.00253751) | 0.224803 ± 0.00075527 (W 0.00298851) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.194994 ± 0.00290748 (W 0.000894522) | 0.204194 ± 0.000245017 (W 0.00156476) | 0.239893 ± 0.00146079 (W 0.00176705) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193474 ± 0.00228489 (W 0.000828161) | 0.217063 ± 0.000235867 (W 0.00142989) | 0.184784 ± 0.00126001 (W 0.000835153) | 🔵 colmat 1.12× faster than `faer` | · |  |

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
- measured binary SHA-256: `33edeeb91b9a3c073a5e32f71b0ab91972ce22bf2737554a0e1282abd1fab417`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-aocl-4t --job-id 4625 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T062900Z-p281.5-before-colmat-kernels-aocl-4t/`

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
  - 4T: min 2000000 kHz, mean 2947298.516 kHz, median 2966650.5 kHz; max 46.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1170 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (33 sample(s) across 7 cell(s); recorded; run kept).**
</details>

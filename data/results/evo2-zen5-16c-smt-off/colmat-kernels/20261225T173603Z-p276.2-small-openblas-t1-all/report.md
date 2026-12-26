# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T17:55:58.801964Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.67%, worst 69.06% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 18 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.36%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1.52753e-05 (W 3.00533e-05) | 0.00094 ± 5.7735e-06 (W 3.53553e-05) | 0.00078 ± 5.7735e-06 (W 2.70185e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006219 ± 2.51661e-05 (W 3.03183e-05) | 0.0062 ± 1.52753e-05 (W 5.41683e-05) | 0.00579 ± 1.57162e-05 (W 3.23141e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019909 ± 3.04467e-05 (W 4.49589e-05) | 0.020049 ± 0.0001006 (W 4.63498e-05) | 0.019449 ± 0.000106927 (W 2.83055e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047909 ± 0.000522016 (W 0.000100051) | 0.048238 ± 0.000186968 (W 6.63348e-05) | 0.060548 ± 0.000143643 (W 6.78764e-05) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160365 ± 0.000124231 (W 0.00123747) | 0.160215 ± 0.000482804 (W 0.000676853) | 0.194114 ± 5.2915e-05 (W 0.000916062) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.378668 ± 0.00116109 (W 0.00110346) | 0.379489 ± 0.000580351 (W 0.00134625) | 0.455256 ± 0.000834686 (W 0.00136652) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25737 ± 0.00461429 (W 0.00158621) | 1.25832 ± 0.00254647 (W 0.00152473) | 1.48922 ± 0.00765305 (W 0.00226436) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95144 ± 0.00726617 (W 0.00109004) | 2.94829 ± 0.0041523 (W 0.00155705) | 3.52056 ± 0.0028237 (W 0.00321719) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1019 ± 0.0178382 (W 0.00402809) | 10.0895 ± 0.0254357 (W 0.0078865) | 11.6675 ± 0.035013 (W 0.0101355) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.535213 ± 0.00216044 (W 0.0038076) | 0.532942 ± 0.00176356 (W 0.00172414) | 0.63802 ± 0.00234219 (W 0.00166597) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.503844 ± 0.0146309 (W 0.00337177) | 0.507553 ± 0.0124168 (W 0.00543991) | 0.792836 ± 0.0251654 (W 0.0128565) | · | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.385418 ± 0.00212043 (W 0.00561554) | 0.386828 ± 0.000438976 (W 0.00122481) | 0.512573 ± 0.00146335 (W 0.00156413) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.415878 ± 0.000911409 (W 0.00174863) | 0.413827 ± 0.00165557 (W 0.00143371) | 0.513934 ± 0.00252809 (W 0.00164225) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 5.7735e-06 (W 2.48998e-05) | 0.00095 ± 1e-05 (W 2.91548e-05) | 0.00079 ± 1.52753e-05 (W 2.50998e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006219 ± 1.47309e-05 (W 5.87384e-05) | 0.006229 ± 3.4356e-05 (W 4.7172e-05) | 0.00573 ± 1.52753e-05 (W 3.36333e-05) | · | 🔴 colmat 1.09× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01991 ± 0.000107364 (W 3.21605e-05) | 0.019929 ± 1.53948e-05 (W 5.77694e-05) | 0.019129 ± 0.000193753 (W 2.48234e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047699 ± 0.000279321 (W 0.000162835) | 0.047938 ± 0.00016 (W 0.000150038) | 0.060338 ± 6.4291e-05 (W 0.000908569) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160386 ± 0.000458363 (W 0.00101945) | 0.160805 ± 0.000424617 (W 0.000718178) | 0.194174 ± 8.66025e-05 (W 0.00111305) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379969 ± 0.000361161 (W 0.0020027) | 0.378518 ± 0.00145101 (W 0.0015932) | 0.455536 ± 0.000439204 (W 0.00167472) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25803 ± 0.000608893 (W 0.00131182) | 1.25396 ± 0.0010867 (W 0.00167213) | 1.4916 ± 0.00326151 (W 0.00154738) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94532 ± 0.00295981 (W 0.003505) | 2.95072 ± 0.0175643 (W 0.00137764) | 3.52077 ± 0.00248832 (W 0.00230629) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0762 ± 0.028215 (W 0.00326395) | 10.1023 ± 0.0127383 (W 0.00452022) | 11.7124 ± 0.0345922 (W 0.00665717) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.357548 ± 0.00162515 (W 0.00174544) | 0.34836 ± 0.00352854 (W 0.00143141) | 0.627351 ± 0.00267464 (W 0.00183086) | · | 🔵 colmat 1.75× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.508304 ± 0.00457433 (W 0.00334788) | 0.512855 ± 0.00519603 (W 0.00340702) | 0.66081 ± 0.00498418 (W 0.00567294) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.412688 ± 0.00370757 (W 0.00158147) | 0.416337 ± 0.00356828 (W 0.00121201) | 0.516404 ± 0.00147151 (W 0.00156778) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383658 ± 0.000209142 (W 0.00149215) | 0.385168 ± 0.00447835 (W 0.00160378) | 0.511694 ± 0.00127013 (W 0.0012749) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00326 ± 1e-05 (W 2.78783e-05) | 0.00324 ± 5.7735e-06 (W 2.88097e-05) | 0.00456 ± 1.52753e-05 (W 2.99867e-05) | · | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023379 ± 6.70099e-05 (W 5.01916e-05) | 0.023389 ± 8.67583e-05 (W 6.38921e-05) | 0.032549 ± 0.00012 (W 0.000142934) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077488 ± 6.75056e-05 (W 0.000831019) | 0.078037 ± 0.000213854 (W 9.1254e-05) | 0.102167 ± 0.000237557 (W 0.000346909) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186644 ± 0.001461 (W 0.00107273) | 0.185494 ± 0.00153409 (W 0.000957783) | 0.242052 ± 0.000443847 (W 0.00208276) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.614331 ± 0.00263071 (W 0.00151792) | 0.61386 ± 0.000598983 (W 0.00100726) | 0.788646 ± 0.00220817 (W 0.00108375) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47315 ± 0.00198217 (W 0.00104517) | 1.47256 ± 0.00594707 (W 0.00168733) | 1.87798 ± 0.00104006 (W 0.00240078) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.85928 ± 0.00420978 (W 0.00157523) | 4.87291 ± 0.0229471 (W 0.00603804) | 6.2073 ± 0.00458436 (W 0.00418432) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.537 ± 0.0148398 (W 0.0072373) | 11.5649 ± 0.0186047 (W 0.00524061) | 14.6596 ± 0.018145 (W 0.00315906) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.6995 ± 0.0437161 (W 0.0244692) | 39.7144 ± 0.101895 (W 0.0441196) | 49.232 ± 0.493493 (W 0.0598859) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.52385 ± 0.0214621 (W 0.0032764) | 1.51684 ± 0.0264594 (W 0.00312325) | 2.56557 ± 0.010194 (W 0.00631223) | · | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.5986 ± 0.00254832 (W 0.00322335) | 1.60802 ± 0.0180725 (W 0.00380544) | 2.29876 ± 0.00850941 (W 0.00462572) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48772 ± 0.00171643 (W 0.00190086) | 1.50111 ± 0.00477568 (W 0.00132214) | 1.96483 ± 0.000675811 (W 0.00144478) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51812 ± 0.00359378 (W 0.00305468) | 1.52176 ± 0.0164247 (W 0.00346259) | 2.12979 ± 0.000685755 (W 0.00329348) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00327 ± 1e-05 (W 2.50998e-05) | 0.003259 ± 1.12694e-05 (W 3.77386e-05) | 0.00457 ± 5.7735e-06 (W 4.63681e-05) | · | 🔵 colmat 1.40× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.02338 ± 6.5041e-05 (W 3.41643e-05) | 0.023419 ± 7.63763e-05 (W 3.97014e-05) | 0.032509 ± 5.50757e-05 (W 6.53452e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077618 ± 8.27063e-05 (W 5.60473e-05) | 0.077858 ± 0.000111447 (W 6.10672e-05) | 0.101527 ± 0.000408934 (W 0.000397007) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185025 ± 0.00167991 (W 0.00103003) | 0.186515 ± 0.00103577 (W 0.000837785) | 0.242762 ± 0.00024924 (W 0.00141608) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.616271 ± 0.00388558 (W 0.00112337) | 0.616912 ± 0.0170543 (W 0.00125789) | 0.789356 ± 0.000914921 (W 0.00124048) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46934 ± 0.00257049 (W 0.00178062) | 1.46829 ± 0.00440508 (W 0.00183091) | 1.87775 ± 0.00077271 (W 0.00183148) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.86251 ± 0.000499933 (W 0.00301966) | 4.8683 ± 0.00392758 (W 0.00189377) | 6.20807 ± 0.00774735 (W 0.00524962) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5491 ± 0.00979532 (W 0.00637757) | 11.5312 ± 0.0232129 (W 0.0163474) | 14.6486 ± 0.0217135 (W 0.010211) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7412 ± 0.0632104 (W 0.0338339) | 39.7357 ± 0.0684812 (W 0.0253137) | 49.0945 ± 0.0365821 (W 0.0259485) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35689 ± 0.00102855 (W 0.0014678) | 1.35411 ± 0.00427662 (W 0.00135659) | 2.03814 ± 0.0119835 (W 0.00262534) | · | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59898 ± 0.00339884 (W 0.00233085) | 1.61248 ± 0.00830194 (W 0.00323959) | 2.32624 ± 0.00186501 (W 0.0018209) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51182 ± 0.0109591 (W 0.00189052) | 1.52798 ± 0.0146857 (W 0.00153015) | 2.12678 ± 0.00389339 (W 0.002094) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49943 ± 0.0110289 (W 0.00155869) | 1.49847 ± 0.00769238 (W 0.00163935) | 1.96121 ± 0.00148212 (W 0.00107397) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00054 ± 1.1547e-05 (W 3.1305e-05) | 0.00054 ± 1e-05 (W 3.36155e-05) | 0.00043 ± 1.1547e-05 (W 2.79285e-05) | · | 🔴 colmat 1.26× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 5.19615e-06 (W 3.34694e-05) | 0.00303 ± 1.73205e-05 (W 2.96648e-05) | 0.00287 ± 1.1547e-05 (W 2.69481e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009789 ± 2.47049e-05 (W 3.50885e-05) | 0.00981 ± 3.51188e-05 (W 4.53795e-05) | 0.00957 ± 6.08276e-06 (W 3.10693e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02436 ± 9.02238e-05 (W 0.000201867) | 0.024619 ± 9.71253e-05 (W 0.000244561) | 0.027179 ± 0.000366652 (W 0.000274959) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077688 ± 0.000294517 (W 7.57846e-05) | 0.077638 ± 0.000370446 (W 9.14779e-05) | 0.084867 ± 0.000336006 (W 0.000146042) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186865 ± 0.000130155 (W 0.000907915) | 0.186544 ± 9.07377e-05 (W 0.00110186) | 0.198104 ± 0.000468615 (W 0.00124669) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.621561 ± 0.00125835 (W 0.00134325) | 0.622241 ± 0.00149275 (W 0.00123857) | 0.65705 ± 0.00276241 (W 0.000856247) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46389 ± 0.0125172 (W 0.00127841) | 1.4625 ± 0.00242201 (W 0.00135585) | 1.53667 ± 0.00278249 (W 0.00141073) | · | · |  |
| `gemm/768x768x768/b1` | 5.04991 ± 0.0167879 (W 0.00359932) | 5.01249 ± 0.0240808 (W 0.00129282) | 5.10262 ± 0.0237577 (W 0.00204824) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.235323 ± 0.00112199 (W 0.00116411) | 0.236263 ± 0.00494377 (W 0.00133239) | 0.29898 ± 0.00756668 (W 0.00195355) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.193964 ± 0.00132213 (W 0.00143879) | 0.195164 ± 0.00478416 (W 0.000974951) | 0.259012 ± 0.00102269 (W 0.00138141) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.185304 ± 0.000253837 (W 0.000999847) | 0.186755 ± 0.000930804 (W 0.00112541) | 0.221413 ± 0.000255408 (W 0.00102317) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.207024 ± 0.000472864 (W 0.00118519) | 0.205594 ± 0.00254501 (W 0.00101115) | 0.262652 ± 0.0127898 (W 0.00184512) | · | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00054 ± 1e-05 (W 2.70185e-05) | 0.00053 ± 5.7735e-06 (W 3.11448e-05) | 0.00045 ± 1.18462e-05 (W 1.6769e-05) | · | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00307 ± 5.7735e-06 (W 2.68328e-05) | 0.00301 ± 5.7735e-06 (W 6.00017e-05) | 0.00288 ± 1e-05 (W 2.91548e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009809 ± 4.95681e-05 (W 2.17555e-05) | 0.0098 ± 5.7735e-06 (W 3.61843e-05) | 0.00951 ± 0.00010116 (W 3.40191e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024369 ± 8.59089e-05 (W 0.000144503) | 0.024589 ± 9.50438e-05 (W 0.000185098) | 0.026309 ± 5.2915e-05 (W 4.13908e-05) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077617 ± 7.20902e-05 (W 0.000759906) | 0.077678 ± 7.93725e-05 (W 6.41732e-05) | 0.083187 ± 5.82266e-05 (W 0.000819579) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185924 ± 0.000481906 (W 0.00112191) | 0.186505 ± 0.000236792 (W 0.00117218) | 0.196104 ± 0.000542433 (W 0.00117125) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.621011 ± 0.00217952 (W 0.00144301) | 0.622451 ± 0.00455645 (W 0.00154192) | 0.6558 ± 0.00580201 (W 0.00170741) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46298 ± 0.00169302 (W 0.00179898) | 1.46507 ± 0.00203718 (W 0.00109829) | 1.52888 ± 0.0169761 (W 0.00290913) | · | · |  |
| `gemm/768x768x768/b1` | 5.00905 ± 0.0130849 (W 0.00793045) | 4.98998 ± 0.037274 (W 0.00394685) | 5.07111 ± 0.0213456 (W 0.00272929) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33624 ± 0.00127198 (W 0.00132753) | 0.33695 ± 0.00054879 (W 0.00145399) | 0.282311 ± 0.00404201 (W 0.00121795) | · | 🔴 colmat 1.19× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.218334 ± 0.000198789 (W 0.0012889) | 0.218313 ± 0.00112013 (W 0.00104287) | 0.431557 ± 0.0104492 (W 0.00400109) | · | 🔵 colmat 1.98× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.206664 ± 0.00105532 (W 0.000935556) | 0.206023 ± 0.00102115 (W 0.00188706) | 0.279331 ± 0.0104503 (W 0.00107098) | · | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185005 ± 0.000645006 (W 0.000964211) | 0.186554 ± 0.000664663 (W 0.00110001) | 0.221314 ± 0.000822582 (W 0.00135831) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 1.1547e-05 (W 3.20656e-05) | 0.00161 ± 2.08167e-05 (W 4.09878e-05) | 0.00225 ± 1.52753e-05 (W 3.39116e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01216 ± 4.50925e-05 (W 4.05869e-05) | 0.012149 ± 6.35085e-06 (W 4.17409e-05) | 0.01482 ± 5.53203e-05 (W 4.6436e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038769 ± 4.04145e-05 (W 4.40363e-05) | 0.038669 ± 1.1547e-05 (W 4.62515e-05) | 0.044719 ± 3.60555e-05 (W 5.42983e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091237 ± 0.000697878 (W 5.39657e-05) | 0.091177 ± 0.000515978 (W 9.23049e-05) | 0.103677 ± 7.97308e-05 (W 0.000705462) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30614 ± 0.000541627 (W 0.00108459) | 0.305981 ± 0.00104363 (W 0.0016409) | 0.33292 ± 0.000866862 (W 0.00149535) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732717 ± 0.00168955 (W 0.00110999) | 0.732928 ± 0.00563127 (W 0.00151147) | 0.789136 ± 0.00124864 (W 0.00104805) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43587 ± 0.00557622 (W 0.00213501) | 2.43332 ± 0.00372561 (W 0.00220716) | 2.56625 ± 0.00419599 (W 0.00248078) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.73943 ± 0.00811646 (W 0.00925609) | 5.7419 ± 0.00894607 (W 0.00470628) | 6.11403 ± 0.0155939 (W 0.00382876) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.6491 ± 0.0370382 (W 0.015015) | 19.6607 ± 0.0241129 (W 0.0128574) | 20.1337 ± 0.158087 (W 0.0209645) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.763616 ± 0.00170564 (W 0.00211463) | 0.762527 ± 0.00362221 (W 0.00162588) | 0.900013 ± 0.018705 (W 0.00257012) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.801075 ± 0.00182348 (W 0.001709) | 0.802156 ± 0.00139952 (W 0.00195534) | 1.12439 ± 0.00159667 (W 0.00154192) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.770166 ± 0.00127052 (W 0.00406004) | 0.772687 ± 0.0058821 (W 0.00241982) | 0.894723 ± 0.000573664 (W 0.000834511) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.759326 ± 0.00692907 (W 0.00122871) | 0.755707 ± 0.00147645 (W 0.00129409) | 0.95878 ± 0.00170851 (W 0.00134182) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 1.73205e-05 (W 2.50998e-05) | 0.00159 ± 5.7735e-06 (W 2.51038e-05) | 0.00222 ± 5.7735e-06 (W 2.50998e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01217 ± 2.04206e-05 (W 3.7514e-05) | 0.01218 ± 1.09697e-05 (W 5.10901e-05) | 0.014819 ± 2.51661e-05 (W 4.39352e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038719 ± 5.7735e-06 (W 2.20045e-05) | 0.038669 ± 5.9808e-05 (W 6.51322e-05) | 0.044978 ± 7.03586e-05 (W 0.000112304) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091088 ± 0.000265161 (W 9.49437e-05) | 0.091017 ± 0.000445421 (W 0.000140389) | 0.102277 ± 3.4641e-05 (W 0.000853509) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30622 ± 0.000640859 (W 0.00100361) | 0.30598 ± 0.000914506 (W 0.00118834) | 0.33185 ± 0.000214554 (W 0.00124806) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732618 ± 0.000783548 (W 0.00137232) | 0.731278 ± 0.00170016 (W 0.0014206) | 0.793376 ± 0.000627285 (W 0.00115659) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43926 ± 0.00618184 (W 0.00177027) | 2.43524 ± 0.00141083 (W 0.00148176) | 2.56221 ± 0.00465547 (W 0.00192893) | · | · |  |
| `gemm/512x512x512/b1` | 5.74649 ± 0.0147247 (W 0.0012731) | 5.74433 ± 0.036614 (W 0.00256738) | 6.01779 ± 0.00393931 (W 0.00233996) | · | · |  |
| `gemm/768x768x768/b1` | 19.638 ± 0.0367358 (W 0.026581) | 19.6194 ± 0.0103728 (W 0.0135418) | 20.012 ± 0.0162538 (W 0.0126782) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.798185 ± 0.00111367 (W 0.00225621) | 0.798415 ± 0.000934024 (W 0.00102028) | 0.933541 ± 0.0039349 (W 0.00160342) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.801785 ± 0.00127598 (W 0.00389014) | 0.800605 ± 0.00184383 (W 0.00142825) | 1.14013 ± 0.00182489 (W 0.00151306) | · | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.756946 ± 0.0044993 (W 0.00113969) | 0.756297 ± 0.00020502 (W 0.00154658) | 0.95597 ± 0.00180553 (W 0.000933883) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.773587 ± 0.00528442 (W 0.000998225) | 0.769706 ± 0.00104014 (W 0.00135258) | 0.893552 ± 0.000664028 (W 0.00150562) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00434 ± 5.1316e-05 (W 4.65317e-05) | 0.00534 ± 2.51661e-05 (W 2.75899e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00561 ± 2.08167e-05 (W 7.52609e-05) | 0.00515 ± 8.7178e-05 (W 0.000128958) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01458 ± 5.56776e-05 (W 5.16459e-05) | 0.022219 ± 9.95004e-05 (W 9.97562e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019289 ± 0.000148314 (W 8.89792e-05) | 0.016879 ± 0.000142163 (W 0.000100739) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.032229 ± 0.000165227 (W 9.5551e-05) | 0.052948 ± 0.000365016 (W 0.000170649) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.049738 ± 0.000928596 (W 0.000452406) | 0.041209 ± 0.000188725 (W 0.00132595) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.059378 ± 0.000151889 (W 0.000295447) | 0.164115 ± 0.000414045 (W 0.00237999) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099987 ± 0.000433167 (W 0.000397171) | 0.105827 ± 0.00119872 (W 0.000533538) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.283491 ± 0.00108011 (W 0.00139025) | 1.61673 ± 0.00743382 (W 0.00607275) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.531724 ± 0.00137273 (W 0.00388258) | 0.630941 ± 0.00355452 (W 0.00201592) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.82938 ± 0.00887785 (W 0.00489202) | 13.56 ± 0.100957 (W 0.0237811) | - | 🔵 colmat 7.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.7135 ± 0.00323645 (W 0.00435109) | 5.31706 ± 0.00113778 (W 0.0201748) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.180615 ± 0.000703776 (W 0.00137313) | 0.556233 ± 0.0023673 (W 0.00935339) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.200984 ± 0.00177088 (W 0.00201108) | 0.285311 ± 0.0015901 (W 0.00320743) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.58507 ± 0.018709 (W 0.00939331) | 24.8835 ± 0.0783289 (W 0.0461285) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.94458 ± 0.0117819 (W 0.0181719) | 10.0538 ± 0.0345103 (W 0.0286892) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.0927 ± 0.0131571 (W 0.00692604) | 70.6828 ± 1.01537 (W 0.0577128) | - | 🔵 colmat 13.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 7.985 ± 0.0270569 (W 0.0510751) | 12.4991 ± 0.185354 (W 0.0154931) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.160835 ± 0.000994502 (W 0.000890926) | 2.0939 ± 0.00773775 (W 0.00946368) | - | 🔵 colmat 13.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.259422 ± 0.00128161 (W 0.00182528) | 0.31748 ± 0.00154043 (W 0.00119575) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00255 ± 0.00013 (W 1.60997e-05) | 0.002629 ± 5.50757e-06 (W 1.22556e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 2.51661e-05 (W 4.77493e-05) | 0.00227 ± 2.25167e-05 (W 4.15933e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00839 ± 7.78481e-05 (W 5.28413e-05) | 0.01906 ± 3.19427e-05 (W 3.95765e-05) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00751 ± 2.95014e-05 (W 6.43918e-05) | 0.011079 ± 3.04467e-05 (W 3.87595e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017899 ± 0.000103923 (W 9.08752e-05) | 0.101447 ± 2.88675e-05 (W 0.000607358) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016509 ± 7.51465e-05 (W 8.95896e-05) | 0.020099 ± 0.000159427 (W 5.10127e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031879 ± 0.000223383 (W 0.000127004) | 0.181204 ± 9.16515e-05 (W 0.000713999) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.034219 ± 0.000228108 (W 0.000382322) | 0.041309 ± 2.64575e-05 (W 0.000135226) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.168104 ± 0.000620556 (W 0.000986728) | 0.470345 ± 0.00169742 (W 0.00390128) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.175545 ± 0.00084788 (W 0.000900579) | 0.207054 ± 0.0033654 (W 0.00100134) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.53722 ± 0.00672494 (W 0.00338726) | 2.06765 ± 0.00360475 (W 0.00271759) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.0452 ± 0.002255 (W 0.00213914) | 1.78865 ± 0.0163485 (W 0.00408955) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00455 ± 1.1547e-05 (W 3.92581e-05) | 0.005729 ± 6.40859e-05 (W 3.32445e-05) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006429 ± 6.82422e-05 (W 2.85517e-05) | 0.00567 ± 4.93288e-05 (W 3.24684e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01397 ± 8.5967e-05 (W 6.72027e-05) | 0.02286 ± 0.000106068 (W 6.56681e-05) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02014 ± 0.000106927 (W 8.25912e-05) | 0.017379 ± 7.50355e-05 (W 7.75132e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.029209 ± 0.000221886 (W 5.02991e-05) | 0.051648 ± 0.00131584 (W 8.38827e-05) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048639 ± 0.00155913 (W 0.00144209) | 0.040739 ± 0.000782752 (W 0.000479724) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053538 ± 0.00017406 (W 0.000163662) | 0.114807 ± 0.00133998 (W 0.0024064) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.076028 ± 0.000183567 (W 0.000665874) | 0.106447 ± 0.000445137 (W 0.001122) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.261252 ± 0.000593549 (W 0.00195753) | 1.15357 ± 0.00586243 (W 0.00641566) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.368219 ± 0.00434508 (W 0.00172255) | 0.436447 ± 0.00211082 (W 0.0027663) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.82098 ± 0.00846706 (W 0.00311708) | 9.05768 ± 0.0316293 (W 0.0188194) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.02498 ± 0.0169059 (W 0.00939026) | 4.41427 ± 0.0167223 (W 0.00703237) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00346 ± 5.68624e-05 (W 3.91152e-05) | 0.00398 ± 1.73205e-05 (W 1.51658e-05) | 0.00479 ± 4.78226e-05 (W 6.94709e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00431 ± 5.2915e-05 (W 8.90505e-05) | 0.00486 ± 2.51661e-05 (W 6.5553e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.012729 ± 0.000182155 (W 0.000112895) | 0.0142 ± 9.58662e-05 (W 0.000100186) | 0.01852 ± 4.12351e-05 (W 0.000941632) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015079 ± 7.91854e-05 (W 0.000207001) | 0.01611 ± 0.000133593 (W 0.000112824) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.028339 ± 7.57188e-05 (W 8.15475e-05) | 0.031479 ± 0.000140119 (W 0.000599108) | 0.040869 ± 0.000147309 (W 8.51252e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037269 ± 5.03322e-05 (W 0.00133642) | 0.039769 ± 0.000381218 (W 0.00154239) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.054568 ± 0.000184825 (W 0.000245687) | 0.059488 ± 0.000219393 (W 0.00033584) | 0.078717 ± 0.000410317 (W 0.000113993) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.084487 ± 0.000219561 (W 0.000879323) | 0.091587 ± 3.4641e-05 (W 0.000887395) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.282592 ± 0.00166773 (W 0.00138812) | 0.364079 ± 0.000400712 (W 0.00188424) | 0.392928 ± 0.00135249 (W 0.00142024) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.464855 ± 0.00171273 (W 0.00294348) | 0.525594 ± 0.00404015 (W 0.00325221) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.6601 ± 0.00177643 (W 0.00340866) | 2.55463 ± 0.00455456 (W 0.00425539) | 2.25909 ± 0.00388195 (W 0.00219276) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.41745 ± 0.00986997 (W 0.0015559) | 3.29061 ± 0.0201955 (W 0.00824013) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.123086 ± 0.00155926 (W 0.000481627) | 0.216573 ± 0.00119604 (W 0.0013216) | 0.123816 ± 0.00122317 (W 0.00102914) | 🔵 colmat 1.76× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129586 ± 0.000285832 (W 0.00115591) | 0.225663 ± 0.000260064 (W 0.00220976) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.48385 ± 0.00808844 (W 0.00256425) | 5.83635 ± 0.0243516 (W 0.0108808) | 4.78263 ± 0.00394181 (W 0.00565179) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.52688 ± 0.0013807 (W 0.00507565) | 5.93832 ± 0.0109986 (W 0.00988232) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.61 ± 0.0119872 (W 0.0166569) | 7.22257 ± 0.0163874 (W 0.0107893) | 9.33316 ± 0.0095303 (W 0.00764099) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.76514 ± 0.0220165 (W 0.0244892) | 6.21868 ± 0.0169754 (W 0.0153309) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.179504 ± 0.000980602 (W 0.000908203) | 0.172384 ± 0.000859064 (W 0.00127061) | 0.401008 ± 0.00520184 (W 0.00147805) | · | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.188914 ± 0.000341223 (W 0.001213) | 0.179214 ± 0.000976509 (W 0.00165123) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00167 ± 0.00013 (W 8.49706e-06) | 0.00183 ± 1.1547e-05 (W 1.94936e-05) | 0.00185 ± 2.64575e-05 (W 5.72713e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.002079 ± 0.0001455 (W 1.64317e-05) | 0.00226 ± 2.88675e-05 (W 2.38747e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0061 ± 5.07642e-05 (W 1.67093e-05) | 0.009919 ± 3.01164e-05 (W 2.37339e-05) | 0.007839 ± 7.01926e-05 (W 8.97847e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00741 ± 5.89661e-05 (W 7.56518e-05) | 0.01088 ± 4.16333e-05 (W 5.61632e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01373 ± 9.60902e-05 (W 5.38173e-05) | 0.017419 ± 0.00130847 (W 5.24719e-05) | 0.01766 ± 5.27289e-05 (W 4.80448e-05) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01621 ± 0.000160376 (W 0.000205084) | 0.019459 ± 0.00142534 (W 0.000251369) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02614 ± 0.000228291 (W 7.94984e-05) | 0.032989 ± 0.000176163 (W 6.3806e-05) | 0.033129 ± 0.000223137 (W 8.76082e-05) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.029889 ± 6.69104e-05 (W 0.000128892) | 0.036719 ± 0.000844808 (W 0.000505803) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.137306 ± 0.000335012 (W 0.000437058) | 0.147316 ± 0.000129423 (W 0.000225081) | 0.175284 ± 0.000349543 (W 0.00141794) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.147206 ± 0.000205297 (W 0.000961619) | 0.161995 ± 6.95006e-05 (W 0.000994067) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.948941 ± 0.00747262 (W 0.00156865) | 0.919422 ± 0.0144387 (W 0.00264344) | 1.1442 ± 0.00308735 (W 0.00200512) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.94831 ± 0.00948621 (W 0.000862633) | 0.97852 ± 0.0162792 (W 0.000988195) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00403 ± 2.08167e-05 (W 3.17522e-05) | 0.00424 ± 1.73205e-05 (W 2.60768e-05) | 0.00487 ± 2.51661e-05 (W 5.54076e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00506 ± 1.67432e-05 (W 2.87785e-05) | 0.00517 ± 5.85947e-05 (W 2.72617e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013269 ± 6.46555e-05 (W 7.04791e-05) | 0.01397 ± 0.000151327 (W 3.32761e-05) | 0.017939 ± 2.04206e-05 (W 9.03897e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01536 ± 7.55006e-05 (W 3.83836e-05) | 0.016559 ± 0.000177455 (W 6.67256e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029079 ± 4e-05 (W 7.20222e-05) | 0.030659 ± 0.000102632 (W 4.65833e-05) | 0.040959 ± 0.000161658 (W 5.98348e-05) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.038639 ± 0.000523068 (W 0.00173544) | 0.039289 ± 8.87149e-05 (W 0.00160464) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054398 ± 9.16515e-05 (W 0.000139994) | 0.056168 ± 5.82266e-05 (W 0.000132198) | 0.077337 ± 0.000505114 (W 0.000110843) | · | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.058658 ± 0.000302997 (W 0.000142304) | 0.089078 ± 0.000820549 (W 0.000113001) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.276112 ± 0.00169286 (W 0.00231454) | 0.30761 ± 0.000714043 (W 0.00210659) | 0.384428 ± 0.000230072 (W 0.00154421) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.296771 ± 0.00269871 (W 0.00184349) | 0.34382 ± 0.00224388 (W 0.00175555) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.64681 ± 0.0214991 (W 0.00568721) | 2.23812 ± 0.00447579 (W 0.00639677) | 2.21837 ± 0.00660781 (W 0.00330014) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.7101 ± 0.0017195 (W 0.00436754) | 2.37627 ± 0.00293574 (W 0.00414785) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008559 ± 1.70392e-05 (W 9.06162e-05) | 0.00684 ± 4.16333e-05 (W 4.3188e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00998 ± 4.7085e-05 (W 6.28824e-05) | 0.007459 ± 9.48701e-05 (W 5.85167e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.031659 ± 0.000144222 (W 0.000115629) | 0.031719 ± 0.000195533 (W 0.000222643) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.037479 ± 3.60555e-05 (W 0.000147632) | 0.030599 ± 7.81025e-05 (W 0.000218417) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.074678 ± 0.000291959 (W 0.000661672) | 0.076378 ± 0.000344287 (W 0.000209908) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.124036 ± 0.000503024 (W 0.000984851) | 0.105196 ± 0.000431706 (W 0.00103439) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140866 ± 0.000539259 (W 0.000160235) | 0.358229 ± 0.00103058 (W 0.00276892) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.244532 ± 0.00201253 (W 0.00122667) | 0.246912 ± 0.00361154 (W 0.00230798) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.837075 ± 0.00334954 (W 0.00247521) | 3.31013 ± 0.00285188 (W 0.0137307) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.2647 ± 0.00274518 (W 0.00206541) | 1.55448 ± 0.0203992 (W 0.00328123) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.37426 ± 0.0115408 (W 0.00569533) | 17.2836 ± 0.0420345 (W 0.0375397) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.89851 ± 0.0238346 (W 0.00375767) | 8.88294 ± 0.00796076 (W 0.00942867) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.450827 ± 0.00282465 (W 0.00203737) | 0.922072 ± 0.00415198 (W 0.0122197) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.472995 ± 0.00530003 (W 0.00147442) | 0.536143 ± 0.00183428 (W 0.0305821) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 17.875 ± 0.109289 (W 0.0414525) | 50.7758 ± 0.241198 (W 0.172605) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 20.2641 ± 0.0977683 (W 0.0567) | 26.0705 ± 0.10538 (W 0.0859922) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.3062 ± 0.0469865 (W 0.0171249) | 81.8991 ± 24.4808 (W 0.0643601) | - | 🔵 colmat 5.02× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 20.7785 ± 0.338948 (W 0.0761786) | 57.4234 ± 21.7374 (W 0.100922) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.450846 ± 0.00213132 (W 0.00127704) | 2.38945 ± 0.0153427 (W 0.0123008) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.532834 ± 0.00104655 (W 0.001309) | 0.573582 ± 0.00102566 (W 0.00190886) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004089 ± 3.50761e-05 (W 2.56944e-05) | 0.00855 ± 2.08167e-05 (W 1.68908e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00368 ± 1e-05 (W 0.000115789) | 0.00349 ± 8.18535e-05 (W 3.19374e-05) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018689 ± 0.000294618 (W 5.31912e-05) | 0.067568 ± 0.000171786 (W 0.000122736) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017949 ± 7.05715e-05 (W 3.31708e-05) | 0.02026 ± 4.74377e-05 (W 6.38929e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045598 ± 0.000395264 (W 0.000234259) | 0.267542 ± 0.000294845 (W 0.000993245) | - | 🔵 colmat 5.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044848 ± 0.000164418 (W 0.000105779) | 0.047429 ± 0.000181357 (W 0.000146435) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.087307 ± 0.000655561 (W 0.000132534) | 0.486695 ± 0.00152345 (W 0.00126842) | - | 🔵 colmat 5.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.093658 ± 0.000288185 (W 0.000812123) | 0.101367 ± 0.000243763 (W 0.000844476) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.511254 ± 0.00315237 (W 0.00192207) | 1.32592 ± 0.00217129 (W 0.002124) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.512734 ± 0.00250249 (W 0.00167281) | 0.626311 ± 0.0343498 (W 0.00185956) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 3.03595 ± 0.032392 (W 0.00279483) | 4.70226 ± 0.00344195 (W 0.00301215) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.29161 ± 0.00479149 (W 0.0129669) | 3.77854 ± 0.014824 (W 0.00553303) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00856 ± 1.09697e-05 (W 4.58934e-05) | 0.00746 ± 1.1547e-05 (W 4.24523e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010919 ± 4.14769e-05 (W 7.09176e-05) | 0.00838 ± 0.000109134 (W 3.92326e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030169 ± 9.53939e-05 (W 0.000120955) | 0.032189 ± 0.000273008 (W 0.000127201) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.038449 ± 0.000199249 (W 0.00010449) | 0.031999 ± 0.000285015 (W 0.000129112) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071018 ± 0.000400666 (W 0.000117564) | 0.078908 ± 0.000708174 (W 0.000848405) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.089457 ± 0.000185831 (W 0.000850766) | 0.107117 ± 5.95007e-05 (W 0.00171096) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.134736 ± 0.000477598 (W 0.00080202) | 0.251882 ± 0.000967071 (W 0.00133545) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.175505 ± 0.00195138 (W 0.0012844) | 0.239923 ± 0.000744737 (W 0.00168776) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.824125 ± 0.00428123 (W 0.00227945) | 2.50599 ± 0.0155426 (W 0.00887952) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.947541 ± 0.00369947 (W 0.00123846) | 1.0991 ± 0.00476969 (W 0.0115142) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.27781 ± 0.0045944 (W 0.00340923) | 13.2976 ± 0.104723 (W 0.027494) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.07516 ± 0.0474541 (W 0.0602958) | 7.31022 ± 0.0199205 (W 0.0119557) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007569 ± 2.52389e-05 (W 8.92317e-05) | 0.00644 ± 1.73205e-05 (W 3.30333e-05) | 0.00685 ± 3.4641e-05 (W 5.15189e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00881 ± 5.08953e-05 (W 6.54851e-05) | 0.00758 ± 4.58258e-05 (W 5.78031e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028689 ± 0.000175214 (W 9.28978e-05) | 0.02647 ± 0.000207534 (W 3.62381e-05) | 0.029959 ± 0.000109697 (W 0.000104019) | 🔴 colmat 1.08× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.032589 ± 0.00013 (W 9.01665e-05) | 0.029559 ± 5.2915e-05 (W 0.000251456) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.070058 ± 0.000166533 (W 0.000894644) | 0.066268 ± 3.4641e-05 (W 0.000149432) | 0.077258 ± 0.000155671 (W 0.000173719) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.113346 ± 0.00030315 (W 0.00208735) | 0.103696 ± 0.000456122 (W 0.00121397) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.137666 ± 0.00024966 (W 0.000646098) | 0.138116 ± 0.000645833 (W 0.000237125) | 0.159145 ± 0.000305341 (W 0.00127134) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.226873 ± 0.00098287 (W 0.00197644) | 0.219373 ± 0.00083865 (W 0.00131903) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.807535 ± 0.00514978 (W 0.00139306) | 0.890083 ± 0.00728439 (W 0.00146844) | 0.997299 ± 0.00249278 (W 0.000841208) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 1.19883 ± 0.00394597 (W 0.00426323) | 1.28668 ± 0.00532419 (W 0.00371967) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.1674 ± 0.0052888 (W 0.00952472) | 5.47788 ± 0.00798551 (W 0.00421448) | 6.46324 ± 0.0122278 (W 0.0131698) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 6.58647 ± 0.0206886 (W 0.00573051) | 7.0591 ± 0.0148638 (W 0.0111373) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.382768 ± 0.00476624 (W 0.00108275) | 0.435356 ± 0.0017941 (W 0.00189184) | 0.381528 ± 0.0022704 (W 0.00135088) | 🔵 colmat 1.14× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.400368 ± 0.00072856 (W 0.00181846) | 0.454976 ± 0.00147075 (W 0.0018952) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4858 ± 0.0413206 (W 0.0387004) | 16.2253 ± 0.0551394 (W 0.0112668) | 17.6508 ± 0.0374412 (W 0.014748) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.8972 ± 0.0196907 (W 0.0114122) | 16.66 ± 0.0960052 (W 0.0175365) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.8318 ± 0.0195198 (W 0.0212597) | 17.8926 ± 0.0581858 (W 0.0221265) | 23.8694 ± 0.0733353 (W 0.0441517) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.4273 ± 0.111045 (W 0.0128649) | 16.921 ± 0.0396898 (W 0.0212399) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.449326 ± 0.00277818 (W 0.0016425) | 0.442266 ± 0.000534322 (W 0.0013156) | 0.626841 ± 0.00602615 (W 0.00184465) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.468815 ± 0.00244707 (W 0.00140878) | 0.460526 ± 0.000499032 (W 0.00172409) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00297 ± 3.05505e-05 (W 1.56589e-05) | 0.003059 ± 1.51767e-05 (W 1.58177e-05) | 0.00318 ± 1e-05 (W 3.6086e-05) | · | 🔵 colmat 1.07× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00371 ± 5.7735e-06 (W 2.8376e-05) | 0.00349 ± 5.7735e-06 (W 3.56371e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015139 ± 6.28517e-05 (W 3.69364e-05) | 0.018779 ± 5.54106e-05 (W 3.51753e-05) | 0.014649 ± 1.12694e-05 (W 6.59568e-05) | 🔵 colmat 1.24× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017839 ± 0.000104403 (W 6.59189e-05) | 0.019989 ± 0.000118955 (W 6.69948e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039379 ± 2.08167e-05 (W 6.66723e-05) | 0.043539 ± 0.00020502 (W 5.92815e-05) | 0.038908 ± 5.31068e-05 (W 5.43903e-05) | 🔵 colmat 1.11× faster than `faer` | · |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044389 ± 0.000115846 (W 0.000104663) | 0.046899 ± 0.000185203 (W 8.13775e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078327 ± 0.000156387 (W 8.53229e-05) | 0.087757 ± 0.000224849 (W 0.000706794) | 0.081907 ± 0.000185608 (W 0.000972507) | 🔵 colmat 1.12× faster than `faer` | · |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.085947 ± 0.000206027 (W 0.000809208) | 0.092567 ± 0.000365692 (W 0.000182016) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.456336 ± 0.00269865 (W 0.00131577) | 0.509155 ± 0.00124825 (W 0.00138055) | 0.546963 ± 0.000551876 (W 0.00114154) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.483726 ± 0.000531796 (W 0.00129944) | 0.530833 ± 0.00441633 (W 0.00181368) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.89512 ± 0.00649948 (W 0.00151072) | 2.97186 ± 0.00722203 (W 0.00201337) | 3.71403 ± 0.00536048 (W 0.0021321) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.14421 ± 0.0145679 (W 0.012902) | 3.07192 ± 0.0065923 (W 0.00161977) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00805 ± 9.45357e-05 (W 4.79302e-05) | 0.00702 ± 2e-05 (W 4.75836e-05) | 0.00757 ± 3.21455e-05 (W 4.58498e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009519 ± 3.06649e-05 (W 4.0289e-05) | 0.008259 ± 9.02053e-05 (W 4.53564e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030709 ± 0.000467761 (W 0.00018353) | 0.027709 ± 0.000308346 (W 2.96648e-05) | 0.032429 ± 0.000120139 (W 6.9282e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033669 ± 0.000176163 (W 0.000139032) | 0.030849 ± 0.000173877 (W 5.17687e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071938 ± 0.000166233 (W 0.000350083) | 0.069678 ± 0.000464984 (W 8.70988e-05) | 0.082337 ± 0.000170608 (W 0.00022048) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.114906 ± 0.000285325 (W 0.00186891) | 0.105527 ± 0.000641631 (W 0.0017698) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.142296 ± 0.00166286 (W 0.00131407) | 0.136365 ± 6.45006e-05 (W 0.000989661) | 0.171065 ± 0.000140524 (W 0.000906878) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.229573 ± 0.000167432 (W 0.00197628) | 0.217174 ± 0.000216842 (W 0.00233553) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.834855 ± 0.00757197 (W 0.00237341) | 0.857503 ± 0.00212123 (W 0.00197569) | 1.04515 ± 0.00483688 (W 0.00232665) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.873214 ± 0.0079169 (W 0.00142528) | 0.865413 ± 0.000744867 (W 0.0017756) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.22419 ± 0.0047182 (W 0.00400349) | 5.42997 ± 0.00369607 (W 0.0110345) | 6.65124 ± 0.0102897 (W 0.00601241) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 5.5036 ± 0.00577966 (W 0.0122687) | 5.43067 ± 0.0073799 (W 0.00202902) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00414 ± 2.3094e-05 (W 3.43511e-05) | 0.005059 ± 6.10765e-05 (W 1.85257e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005349 ± 6.9282e-05 (W 4.83963e-05) | 0.004569 ± 2.85832e-05 (W 4.03733e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01302 ± 1.0504e-05 (W 4.76477e-05) | 0.02178 ± 0.000115154 (W 6.81564e-05) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017329 ± 0.000131683 (W 8.29958e-05) | 0.01476 ± 1.0504e-05 (W 0.000106613) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027399 ± 3.51188e-05 (W 0.000113446) | 0.051148 ± 0.000519895 (W 0.000254087) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.037179 ± 0.000245764 (W 0.000270065) | 0.031019 ± 0.00011547 (W 0.00092692) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.045018 ± 0.000255441 (W 9.04555e-05) | 0.097697 ± 0.00102137 (W 0.000924511) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.062478 ± 5.85947e-05 (W 0.000668409) | 0.055708 ± 0.000176163 (W 0.000230255) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.193424 ± 0.000436463 (W 0.000590459) | 0.948642 ± 0.00377795 (W 0.00498922) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.34548 ± 0.0014096 (W 0.00174211) | 0.360609 ± 0.0034151 (W 0.00167711) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.984929 ± 0.00386786 (W 0.00125674) | 6.98154 ± 0.0230912 (W 0.0130468) | - | 🔵 colmat 7.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72927 ± 0.00752636 (W 0.00575948) | 2.39075 ± 0.0625186 (W 0.00537535) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187594 ± 0.000979047 (W 0.00119027) | 0.504784 ± 0.00333819 (W 0.00105181) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.157896 ± 0.00107162 (W 0.00151587) | 0.188725 ± 0.00368893 (W 0.00473863) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.77137 ± 0.0223541 (W 0.00718839) | 17.0099 ± 0.14282 (W 0.0221311) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.06161 ± 0.04574 (W 0.0290008) | 5.839 ± 0.0240798 (W 0.00901587) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.96872 ± 0.00692605 (W 0.00210692) | 42.6993 ± 0.149917 (W 0.0656677) | - | 🔵 colmat 14.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.94171 ± 0.00694196 (W 0.086999) | 8.91642 ± 2.05986 (W 0.0155075) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.108856 ± 0.00113925 (W 0.000284272) | 2.06117 ± 0.00409362 (W 0.00647112) | - | 🔵 colmat 18.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.231693 ± 0.000420829 (W 0.000719148) | 0.289581 ± 0.00165995 (W 0.00112928) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00235 ± 2.64575e-05 (W 1.78885e-05) | 0.002609 ± 5.50757e-06 (W 2.48998e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00187 ± 5.7735e-06 (W 2.60768e-05) | 0.00171 ± 1.52753e-05 (W 3.34664e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.010169 ± 0.000148561 (W 2.47447e-05) | 0.018919 ± 7.95634e-05 (W 1.75585e-05) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0076 ± 4.30155e-05 (W 2.92438e-05) | 0.00671 ± 1.70392e-05 (W 3.91433e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017879 ± 0.00011358 (W 3.86432e-05) | 0.099587 ± 0.000110604 (W 8.20366e-05) | - | 🔵 colmat 5.57× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014339 ± 9.51332e-05 (W 3.69635e-05) | 0.01301 ± 9.55528e-05 (W 6.51636e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.03084 ± 7.02163e-05 (W 6.59189e-05) | 0.176425 ± 7.60285e-05 (W 0.000790949) | - | 🔵 colmat 5.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.02567 ± 0.000144362 (W 7.3656e-05) | 0.023469 ± 0.000135031 (W 3.25469e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.120396 ± 0.00035717 (W 0.000881232) | 0.409548 ± 0.000118579 (W 0.000935173) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.129126 ± 0.000383789 (W 0.00158551) | 0.124197 ± 0.000941403 (W 0.000834943) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.690239 ± 0.00325059 (W 0.00494314) | 1.23422 ± 0.00148757 (W 0.00403685) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.633761 ± 0.0010089 (W 0.00199515) | 0.756717 ± 0.00384545 (W 0.00106032) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00469 ± 3.51188e-05 (W 4.68636e-05) | 0.00557 ± 1e-05 (W 1.49064e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00629 ± 1.52753e-05 (W 3.70135e-05) | 0.00524 ± 1.09697e-05 (W 5.92385e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01292 ± 6.10765e-05 (W 3.75673e-05) | 0.022479 ± 6.35085e-05 (W 5.01926e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01825 ± 3e-05 (W 4.34661e-05) | 0.015259 ± 4.78226e-05 (W 5.87222e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025169 ± 4.58258e-05 (W 8.75911e-05) | 0.050449 ± 0.000307116 (W 7.83983e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036479 ± 0.000169873 (W 0.00016988) | 0.030699 ± 0.000102144 (W 0.00101692) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040588 ± 0.000175586 (W 0.000137081) | 0.093067 ± 0.00073867 (W 0.000267301) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063318 ± 0.000152753 (W 0.000954489) | 0.056098 ± 0.000196723 (W 0.000167081) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.170385 ± 0.000286689 (W 0.00115786) | 0.518934 ± 0.00468539 (W 0.00907073) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.264542 ± 0.000802143 (W 0.00107302) | 0.28689 ± 0.00164009 (W 0.00250929) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.898102 ± 0.00319475 (W 0.00148087) | 5.13889 ± 0.0312228 (W 0.0070076) | - | 🔵 colmat 5.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.34387 ± 0.00691139 (W 0.0130251) | 1.9698 ± 0.053901 (W 0.00360007) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00321 ± 2.08167e-05 (W 2.44949e-05) | 0.0036 ± 2.3094e-05 (W 2.19089e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00405 ± 2.08167e-05 (W 3.65814e-05) | 0.00439 ± 1e-05 (W 3.27109e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01138 ± 3.95011e-05 (W 0.000119056) | 0.01219 ± 3.4641e-05 (W 5.12367e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01308 ± 7.0946e-05 (W 9.58921e-05) | 0.01402 ± 1.0504e-05 (W 9.36659e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02414 ± 9.53432e-05 (W 0.000224001) | 0.025899 ± 4.98029e-05 (W 8.33139e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026889 ± 0.000160935 (W 0.000189552) | 0.02897 ± 0.000266965 (W 0.000147071) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043129 ± 0.000269506 (W 0.000210626) | 0.046739 ± 0.000400924 (W 0.000332575) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.047099 ± 7.53459e-05 (W 0.000777355) | 0.051119 ± 0.000513673 (W 0.000292823) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.194214 ± 0.000604345 (W 0.00129758) | 0.206244 ± 0.000245398 (W 0.00127552) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279721 ± 0.00221392 (W 0.00163693) | 0.295191 ± 0.0021634 (W 0.00204202) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.04639 ± 0.00157959 (W 0.00646442) | 1.26838 ± 0.00496438 (W 0.00290129) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.43333 ± 0.00612656 (W 0.00767469) | 1.67529 ± 0.00399059 (W 0.00381884) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085338 ± 0.00018577 (W 0.00101236) | 0.148876 ± 0.000514374 (W 0.00108309) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.089347 ± 0.00167128 (W 0.00160818) | 0.151875 ± 0.000170119 (W 0.00199941) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.58158 ± 0.016073 (W 0.0034659) | 3.51864 ± 0.015413 (W 0.00904069) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.63837 ± 0.0104638 (W 0.00590432) | 3.57759 ± 0.0577275 (W 0.00992923) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.70967 ± 0.00324508 (W 0.00672395) | 3.47045 ± 0.00540033 (W 0.006143) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.70812 ± 0.0128243 (W 0.0162312) | 3.46281 ± 0.00697008 (W 0.0102448) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.159725 ± 0.00315063 (W 0.000761459) | 0.146465 ± 0.000584158 (W 0.000816521) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.162195 ± 0.000904673 (W 0.00119341) | 0.151285 ± 0.000363456 (W 0.0010953) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00147 ± 0 (W 1.22474e-05) | 0.001149 ± 9.72471e-05 (W 1.73205e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00189 ± 5.7735e-06 (W 2.60768e-05) | 0.00165 ± 5.7735e-06 (W 3.42053e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00661 ± 4.41626e-05 (W 1.66793e-05) | 0.00555 ± 0.000686367 (W 2.30261e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00765 ± 4.08697e-05 (W 7.64546e-05) | 0.00653 ± 1e-05 (W 2.93292e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01215 ± 4.63717e-05 (W 3.04187e-05) | 0.0108 ± 4.39356e-05 (W 3.64445e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01417 ± 2.08167e-05 (W 4.679e-05) | 0.01257 ± 1.47309e-05 (W 6.89297e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.021579 ± 3.49333e-05 (W 5.50936e-05) | 0.019329 ± 5.50757e-05 (W 3.36348e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.025049 ± 8.41249e-05 (W 4.44207e-05) | 0.022619 ± 3.06649e-05 (W 0.000657198) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.092577 ± 0.000304357 (W 0.000135019) | 0.086988 ± 0.00032078 (W 0.000198947) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.103796 ± 0.000269482 (W 0.000521639) | 0.100577 ± 0.000286561 (W 0.00026857) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.489074 ± 0.00144232 (W 0.0012767) | 0.477936 ± 0.00210502 (W 0.00165914) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.531333 ± 0.00221783 (W 0.00183852) | 0.531254 ± 0.00144805 (W 0.0012577) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00402 ± 4.93288e-05 (W 2.85517e-05) | 0.00396 ± 2.6839e-05 (W 3.04664e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00495 ± 4.93288e-05 (W 2.62526e-05) | 0.00493 ± 2.64575e-05 (W 3.40176e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012019 ± 0.000147604 (W 0.000105467) | 0.012369 ± 0.000104245 (W 2.695e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0137 ± 7.37111e-05 (W 0.000107244) | 0.014189 ± 9.70069e-05 (W 0.000104179) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024429 ± 0.000106927 (W 8.17325e-05) | 0.025229 ± 0.000235924 (W 6.1018e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026529 ± 7.76745e-05 (W 0.000128087) | 0.028679 ± 4e-05 (W 8.14248e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042028 ± 0.000204035 (W 0.000268219) | 0.044739 ± 0.000147886 (W 0.000108983) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045678 ± 0.000495742 (W 0.000310935) | 0.050038 ± 0.000419869 (W 0.000110645) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.188265 ± 0.000339554 (W 0.00106695) | 0.193384 ± 0.000395095 (W 0.000948857) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.196034 ± 0.000311256 (W 0.00134163) | 0.215703 ± 0.00150028 (W 0.00133663) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.01941 ± 0.000984664 (W 0.00807914) | 1.18927 ± 0.00165464 (W 0.00240849) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.05347 ± 0.00206639 (W 0.00406113) | 1.29164 ± 0.00301748 (W 0.00353119) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00672 ± 5.03322e-05 (W 3.79236e-05) | 0.0066 ± 0.000104403 (W 3.45138e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00807 ± 0.000101573 (W 6.055e-05) | 0.00634 ± 0.000111879 (W 9.59177e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02316 ± 9.01499e-05 (W 0.00010304) | 0.028149 ± 0.000288444 (W 6.35154e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027759 ± 0.000112398 (W 0.000126491) | 0.02238 ± 0.000220583 (W 0.000111929) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.052038 ± 0.000203422 (W 0.000121162) | 0.067908 ± 0.000376431 (W 0.000171668) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067408 ± 0.000989392 (W 0.001507) | 0.055048 ± 0.000136236 (W 0.000235251) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.094937 ± 0.000325115 (W 0.000210642) | 0.188074 ± 0.000576391 (W 0.00107493) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.114817 ± 0.000176069 (W 0.000239619) | 0.134616 ± 0.000366402 (W 0.00166395) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.480666 ± 0.000969521 (W 0.00110447) | 1.74889 ± 0.00329243 (W 0.00456196) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.763025 ± 0.00300349 (W 0.00192237) | 0.761737 ± 0.00392315 (W 0.00218974) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.97721 ± 0.00506682 (W 0.00223877) | 14.3896 ± 0.024889 (W 0.0253532) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.15773 ± 0.0191128 (W 0.0050351) | 5.9735 ± 0.00642208 (W 0.00801594) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.359419 ± 0.000306105 (W 0.00185312) | 0.614761 ± 0.00215817 (W 0.00145941) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.3432 ± 0.00157966 (W 0.0016441) | 0.34074 ± 0.00217095 (W 0.00368481) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.0317 ± 0.0269956 (W 0.00534222) | 26.4916 ± 0.0172004 (W 0.0366196) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.5836 ± 0.0685637 (W 0.0370241) | 12.9787 ± 0.0194434 (W 0.019505) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.27631 ± 0.00555316 (W 0.0122165) | 76.0982 ± 1.22474 (W 0.166033) | - | 🔵 colmat 8.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.7937 ± 0.0809211 (W 0.224026) | 15.3981 ± 2.33928 (W 0.105015) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.292201 ± 0.00157225 (W 0.0012478) | 2.34042 ± 0.00957538 (W 0.00598984) | - | 🔵 colmat 8.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.386718 ± 0.000269629 (W 0.00102571) | 0.439036 ± 0.00155511 (W 0.00147328) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008499 ± 2.00083e-05 (W 3.85655e-05) | 0.00746 ± 5.19615e-06 (W 8.61394e-06) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008069 ± 6.60328e-05 (W 3.72451e-05) | 0.008069 ± 1.12694e-05 (W 6.03175e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047059 ± 9e-05 (W 0.000765546) | 0.059028 ± 7.63763e-05 (W 2.5044e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044629 ± 0.000105548 (W 7.52948e-05) | 0.044578 ± 3.5171e-05 (W 0.000172181) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070708 ± 8.18535e-05 (W 0.00078424) | 0.294131 ± 0.000115902 (W 0.00122247) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067068 ± 3.60555e-05 (W 0.000112916) | 0.067688 ± 0.000110151 (W 0.000844837) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.127656 ± 0.000303535 (W 0.000315943) | 0.529343 ± 0.000238607 (W 0.000925866) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.124976 ± 0.000164794 (W 0.000900052) | 0.126617 ± 0.000214795 (W 0.000887085) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.467495 ± 0.00114974 (W 0.00205195) | 1.24926 ± 0.000451387 (W 0.00145056) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.447506 ± 0.00111195 (W 0.00127172) | 0.471555 ± 0.00449837 (W 0.00137831) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.22884 ± 0.0147133 (W 0.0112755) | 3.75068 ± 0.00341173 (W 0.00452661) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.06302 ± 0.00496317 (W 0.003897) | 2.80306 ± 0.0177594 (W 0.0025723) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007149 ± 1.12694e-05 (W 3.92071e-05) | 0.00725 ± 2.3094e-05 (W 2.78244e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00889 ± 4.72582e-05 (W 7.48485e-05) | 0.00733 ± 2.12211e-05 (W 2.8674e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022559 ± 0.00018037 (W 5.14325e-05) | 0.029129 ± 0.000166433 (W 0.000670612) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028689 ± 0.000135769 (W 5.22991e-05) | 0.023529 ± 0.000181907 (W 8.63724e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.049889 ± 0.000101933 (W 0.000135419) | 0.067618 ± 0.000191572 (W 0.000798793) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068288 ± 5.50757e-05 (W 0.00166044) | 0.056358 ± 6.4291e-05 (W 0.000136756) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.090217 ± 0.000397031 (W 0.000156359) | 0.139555 ± 0.000885231 (W 0.00195318) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.114337 ± 0.000905067 (W 0.000156158) | 0.136065 ± 0.000577928 (W 0.00145635) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.461756 ± 0.0018199 (W 0.00155264) | 1.29957 ± 0.00652585 (W 0.006481) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.584962 ± 0.00203397 (W 0.00197026) | 0.589432 ± 0.00468375 (W 0.00189374) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.94149 ± 0.00530253 (W 0.00246307) | 9.84539 ± 0.025156 (W 0.0108738) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.41032 ± 0.0112681 (W 0.0065575) | 5.13091 ± 0.0112179 (W 0.00653688) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00573 ± 4.6188e-05 (W 6.34445e-05) | 0.00524 ± 2.64575e-05 (W 4.72229e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00682 ± 2.08167e-05 (W 9.47217e-05) | 0.00616 ± 6.35085e-06 (W 3.50885e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020899 ± 0.000135031 (W 0.000893142) | 0.01931 ± 0.000155885 (W 7.81748e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023379 ± 2.08167e-05 (W 0.00012864) | 0.02152 ± 0.000143841 (W 6.8958e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.047548 ± 0.000151767 (W 0.000171287) | 0.044999 ± 0.00017091 (W 9.57507e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056298 ± 0.000308275 (W 0.00153739) | 0.053599 ± 0.000677916 (W 0.00148889) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.091997 ± 0.000526909 (W 0.000786619) | 0.086797 ± 0.000280963 (W 0.000980223) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.098107 ± 0.000523482 (W 0.000744527) | 0.119616 ± 0.000737767 (W 0.000770338) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.495925 ± 0.00104046 (W 0.00191499) | 0.474125 ± 0.000977297 (W 0.00169564) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.68447 ± 0.00195496 (W 0.00132154) | 0.6656 ± 0.00543822 (W 0.00224153) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.01226 ± 0.0136208 (W 0.00446602) | 3.24569 ± 0.0167951 (W 0.00425319) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.8224 ± 0.0133198 (W 0.00153432) | 3.93927 ± 0.00321133 (W 0.00462802) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.258492 ± 0.000761774 (W 0.0011044) | 0.268711 ± 0.0011291 (W 0.000756219) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.269702 ± 0.000561596 (W 0.00170467) | 0.280091 ± 0.0010657 (W 0.0012911) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.53682 ± 0.0133669 (W 0.00622685) | 8.6845 ± 0.0287847 (W 0.00880517) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.66613 ± 0.0152542 (W 0.00750664) | 8.766 ± 0.00511491 (W 0.00523844) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.96261 ± 0.021205 (W 0.00247842) | 9.25238 ± 0.00486453 (W 0.0116671) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 10.1213 ± 0.0111822 (W 0.0126116) | 9.24743 ± 0.00741657 (W 0.00580752) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.30636 ± 0.00172917 (W 0.00156225) | 0.294001 ± 0.000959218 (W 0.00138312) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.3177 ± 0.000541972 (W 0.00140862) | 0.302351 ± 0.000335053 (W 0.00135292) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 1.1547e-05 (W 2.67806e-05) | 0.00767 ± 6.35085e-06 (W 3.06464e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00803 ± 4.64794e-05 (W 7.11498e-05) | 0.00803 ± 2.08167e-05 (W 5.32757e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043399 ± 5.2915e-05 (W 0.000810913) | 0.043749 ± 9.29157e-05 (W 0.000111338) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044629 ± 4.98029e-05 (W 0.000162454) | 0.044509 ± 7.0406e-05 (W 0.000122651) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064328 ± 0.00014 (W 0.000180887) | 0.065438 ± 5.85947e-05 (W 0.000754301) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066938 ± 0.000138924 (W 0.000206712) | 0.067358 ± 0.000130512 (W 0.000143805) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117467 ± 0.000137914 (W 0.000678961) | 0.118577 ± 0.0001345 (W 0.0006269) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121116 ± 0.000187172 (W 0.000766925) | 0.122526 ± 0.00020502 (W 0.00209038) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.403027 ± 0.000418916 (W 0.00180262) | 0.411307 ± 0.000340441 (W 0.00132345) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.416467 ± 0.000581922 (W 0.00154242) | 0.429967 ± 0.00183288 (W 0.00110552) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.89359 ± 0.000465153 (W 0.00170901) | 1.93599 ± 0.0279038 (W 0.0286317) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.93992 ± 0.00198604 (W 0.000960205) | 2.00284 ± 0.00151052 (W 0.00159919) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0063 ± 4.50925e-05 (W 5.0032e-05) | 0.0058 ± 5.1316e-05 (W 3.66224e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00743 ± 2.88675e-05 (W 3.58357e-05) | 0.00687 ± 1.52753e-05 (W 4.05869e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021629 ± 8.96289e-05 (W 7.56062e-05) | 0.02017 ± 5.80259e-05 (W 4.21094e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.023819 ± 2.88675e-05 (W 6.22921e-05) | 0.022649 ± 7.54983e-05 (W 4.0906e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.048299 ± 0.000132666 (W 0.000125922) | 0.045978 ± 0.000309204 (W 9.01294e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.060108 ± 0.00112988 (W 0.00163076) | 0.056259 ± 0.000899884 (W 0.000224925) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091377 ± 0.000385097 (W 5.61445e-05) | 0.085978 ± 0.000160935 (W 0.000140706) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.096097 ± 0.000222636 (W 0.000772899) | 0.119986 ± 0.000421165 (W 0.000777632) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.488085 ± 0.0017598 (W 0.00162608) | 0.455876 ± 0.00128415 (W 0.00203172) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.510724 ± 0.00117706 (W 0.00137325) | 0.491384 ± 0.000886578 (W 0.00134909) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.93839 ± 0.00906119 (W 0.00180418) | 2.94033 ± 0.00519971 (W 0.00696707) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.04895 ± 0.0205141 (W 0.00422942) | 3.08234 ± 0.00141266 (W 0.00403323) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `63b8564dde98e45821255bca529342826e61660f1893123723c555246d15fe4b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 1 --label p276.2-small-openblas-t1-all`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T173603Z-p276.2-small-openblas-t1-all/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2958783 kHz, mean 2973578.042 kHz, median 2973676.0 kHz; max 38 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4352 sample(s))
</details>

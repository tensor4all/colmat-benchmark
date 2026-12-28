# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:43:57.111387Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.56%, worst 28.39% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 6 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1e-05 (W 2.50998e-05) | 0.00095 ± 1e-05 (W 2.93292e-05) | 0.00077 ± 1.1547e-05 (W 2.16795e-05) | · | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006179 ± 2.09841e-05 (W 7.73641e-05) | 0.006209 ± 1.12694e-05 (W 6.56369e-05) | 0.0058 ± 9.50438e-06 (W 2.60423e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019859 ± 3.60555e-05 (W 5.71332e-05) | 0.019879 ± 5.2915e-05 (W 4.81892e-05) | 0.019259 ± 8.56174e-05 (W 3.78854e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047848 ± 0.000139105 (W 6.54164e-05) | 0.047968 ± 0.000185831 (W 9.95756e-05) | 0.059868 ± 8.96289e-05 (W 0.000762411) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160155 ± 0.000250267 (W 0.00107632) | 0.159235 ± 0.000517333 (W 0.000940349) | 0.192984 ± 0.000196977 (W 0.00109951) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379418 ± 0.00128103 (W 0.00132911) | 0.379198 ± 0.00020306 (W 0.00105544) | 0.451316 ± 0.00166752 (W 0.00136604) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25387 ± 0.0092639 (W 0.000801909) | 1.25389 ± 0.00242743 (W 0.00125753) | 1.49163 ± 0.00475134 (W 0.00168779) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94293 ± 0.023626 (W 0.00174518) | 2.9486 ± 0.00735602 (W 0.00150577) | 3.48943 ± 0.00113728 (W 0.00811513) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1389 ± 0.132434 (W 0.00961003) | 10.1137 ± 0.0721453 (W 0.00558619) | 11.5915 ± 0.0116127 (W 0.0149582) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.532763 ± 0.00244439 (W 0.00191495) | 0.531933 ± 0.0021998 (W 0.00188699) | 0.62399 ± 0.000523737 (W 0.00152111) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.494504 ± 0.00263342 (W 0.00358308) | 0.505764 ± 0.00328309 (W 0.00262865) | 0.776255 ± 0.0156849 (W 0.0122439) | · | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.398068 ± 0.00826111 (W 0.000946998) | 0.383547 ± 0.000155618 (W 0.00180454) | 0.507744 ± 0.00324876 (W 0.00260942) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413587 ± 0.00245015 (W 0.00159735) | 0.414197 ± 0.00281302 (W 0.00170204) | 0.515864 ± 0.000283608 (W 0.00515141) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 0 (W 2.88097e-05) | 0.00096 ± 5.7735e-07 (W 2.70592e-05) | 0.00077 ± 0 (W 2.77489e-05) | · | 🔴 colmat 1.25× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 2.47049e-05 (W 5.70719e-05) | 0.00621 ± 6.61589e-05 (W 6.80823e-05) | 0.005759 ± 7.86787e-05 (W 2.38579e-05) | · | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019859 ± 6.82422e-05 (W 5.96431e-05) | 0.01989 ± 0.000110817 (W 5.83292e-05) | 0.0194 ± 0.00108737 (W 3.38571e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047798 ± 0.000161122 (W 0.00011845) | 0.048088 ± 0.000237887 (W 0.000610945) | 0.059898 ± 0.000170587 (W 7.50333e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160255 ± 0.000430929 (W 0.000566392) | 0.160045 ± 0.000378197 (W 0.00129589) | 0.193144 ± 0.000151327 (W 0.000956174) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.382338 ± 0.0130263 (W 0.000967357) | 0.379518 ± 0.00426543 (W 0.000916313) | 0.450906 ± 0.000494702 (W 0.00109175) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25545 ± 0.0093403 (W 0.00134758) | 1.254 ± 0.00171292 (W 0.00560031) | 1.48335 ± 0.00172522 (W 0.00141376) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95625 ± 0.0239285 (W 0.00650645) | 2.95171 ± 0.0193333 (W 0.00196641) | 3.4925 ± 0.00260782 (W 0.00149933) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.0706 ± 0.022914 (W 0.00373682) | 10.089 ± 0.0361995 (W 0.00481236) | 11.6119 ± 0.0222147 (W 0.00944347) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.347159 ± 0.00149332 (W 0.00151785) | 0.354609 ± 0.000829478 (W 0.00166417) | 0.628 ± 0.0014353 (W 0.00148861) | · | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.511114 ± 0.00193512 (W 0.00250728) | 0.507674 ± 0.00492507 (W 0.00371402) | 0.662509 ± 0.00243484 (W 0.00659948) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.412217 ± 0.00209395 (W 0.00141507) | 0.417097 ± 0.00441701 (W 0.00161967) | 0.514124 ± 0.00109959 (W 0.00134563) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385158 ± 0.0007105 (W 0.00114883) | 0.383738 ± 0.00113188 (W 0.0014091) | 0.509634 ± 0.00242502 (W 0.0015039) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00325 ± 0 (W 3.84708e-05) | 0.003249 ± 4.99032e-05 (W 4.40817e-05) | 0.0045 ± 2.08167e-05 (W 2.99366e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023229 ± 0.000127986 (W 5.04698e-05) | 0.023339 ± 6.65833e-05 (W 3.75792e-05) | 0.032289 ± 3e-05 (W 0.000125976) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077397 ± 3.4641e-05 (W 0.000113531) | 0.077477 ± 5.64535e-05 (W 0.000108717) | 0.100917 ± 0.000405093 (W 0.000638733) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186824 ± 0.000884892 (W 0.00129583) | 0.186354 ± 0.000973242 (W 0.00102605) | 0.241342 ± 0.000555986 (W 0.00142308) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.616341 ± 0.00237467 (W 0.00134257) | 0.616691 ± 0.000779517 (W 0.00162546) | 0.783665 ± 0.00215455 (W 0.000880045) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46651 ± 0.00174649 (W 0.00137382) | 1.46865 ± 0.00290909 (W 0.00212076) | 1.86901 ± 0.00460819 (W 0.00311952) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.87871 ± 0.0162249 (W 0.00508806) | 4.85691 ± 0.00683043 (W 0.00175857) | 6.16864 ± 0.0114046 (W 0.00460117) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5407 ± 0.0116283 (W 0.00602528) | 11.5575 ± 0.0209118 (W 0.00665819) | 14.6567 ± 0.0767602 (W 0.0104894) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7594 ± 0.242471 (W 0.0466713) | 39.6497 ± 0.137829 (W 0.03822) | 49.2645 ± 0.161003 (W 0.0265417) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.51678 ± 0.0114669 (W 0.00207959) | 1.51386 ± 0.0124443 (W 0.00200128) | 2.55798 ± 0.00148288 (W 0.00338097) | · | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59842 ± 0.00461939 (W 0.00194335) | 1.59828 ± 0.00625049 (W 0.00338397) | 2.30142 ± 0.00202338 (W 0.0104982) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48983 ± 0.00416493 (W 0.00169095) | 1.50739 ± 0.0115771 (W 0.00192152) | 1.94522 ± 0.00138553 (W 0.00994131) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51105 ± 0.00253244 (W 0.00191492) | 1.51752 ± 0.00223893 (W 0.00539403) | 2.10008 ± 0.000964797 (W 0.00192489) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00326 ± 5.7735e-06 (W 3.36155e-05) | 0.00323 ± 2.3094e-05 (W 3.78153e-05) | 0.00451 ± 1.52753e-05 (W 3.36155e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023229 ± 2.91605e-05 (W 2.84482e-05) | 0.023329 ± 3.59212e-05 (W 5.62245e-05) | 0.032289 ± 5.50757e-05 (W 0.000147139) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077418 ± 0.000153971 (W 5.51752e-05) | 0.077378 ± 9.2376e-05 (W 0.00214584) | 0.101367 ± 0.000145717 (W 0.00117883) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.184974 ± 0.000437619 (W 0.000960696) | 0.185754 ± 0.00163867 (W 0.00082297) | 0.241252 ± 0.000952208 (W 0.00147571) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.61509 ± 0.000887149 (W 0.0010968) | 0.61778 ± 0.00377206 (W 0.00160051) | 0.783715 ± 0.00155706 (W 0.00149878) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46775 ± 0.00286952 (W 0.00171235) | 1.47152 ± 0.0162192 (W 0.00196945) | 1.86741 ± 0.0105583 (W 0.00159905) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.85356 ± 0.0221192 (W 0.00150545) | 4.86398 ± 0.009827 (W 0.00625087) | 6.17519 ± 0.0136087 (W 0.00589336) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5155 ± 0.0112348 (W 0.00798781) | 11.5532 ± 0.013821 (W 0.00727967) | 14.5311 ± 0.0173471 (W 0.00558324) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.763 ± 0.0723916 (W 0.026736) | 39.6451 ± 0.061659 (W 0.0313964) | 49.2638 ± 0.204352 (W 0.0278213) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35268 ± 0.00126374 (W 0.00132066) | 1.35236 ± 0.000730137 (W 0.00140778) | 2.02686 ± 0.00735781 (W 0.00196569) | · | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.59834 ± 0.00213551 (W 0.00261191) | 1.59555 ± 0.0016907 (W 0.00139524) | 2.32711 ± 0.00142093 (W 0.00204303) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51312 ± 0.0042009 (W 0.00206733) | 1.52392 ± 0.00974144 (W 0.00133302) | 2.10916 ± 0.00555067 (W 0.00232602) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48429 ± 0.00387715 (W 0.00209405) | 1.4969 ± 0.00791221 (W 0.00159328) | 1.94569 ± 7.37111e-05 (W 0.00264483) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 5.7735e-06 (W 2.60768e-05) | 0.00053 ± 5.7735e-06 (W 4.14729e-05) | 0.00045 ± 0 (W 2.33067e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 1e-05 (W 2.48998e-05) | 0.00302 ± 1e-05 (W 3.53553e-05) | 0.00288 ± 1.1547e-05 (W 2.70185e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00977 ± 6.08276e-06 (W 2.36707e-05) | 0.00979 ± 2.60832e-05 (W 3.61843e-05) | 0.00952 ± 2.64575e-05 (W 2.80571e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02437 ± 0.000133717 (W 0.000155882) | 0.024339 ± 8.88819e-05 (W 8.20804e-05) | 0.02671 ± 0.000315548 (W 0.000119148) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077507 ± 0.000111267 (W 0.00120096) | 0.077958 ± 0.000234592 (W 0.000141362) | 0.084187 ± 0.000597727 (W 0.000618133) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185904 ± 0.000456545 (W 0.0012863) | 0.186934 ± 0.00037581 (W 0.0010256) | 0.196883 ± 0.000615819 (W 0.00125929) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62298 ± 0.00318569 (W 0.00212682) | 0.617851 ± 0.00718591 (W 0.00114084) | 0.65125 ± 0.00108744 (W 0.00144703) | · | · |  |
| `gemm/512x512x512/b1` | 1.45781 ± 0.00128744 (W 0.00150817) | 1.4628 ± 0.00135737 (W 0.00111608) | 1.53079 ± 0.00687292 (W 0.00294959) | · | · |  |
| `gemm/768x768x768/b1` | 5.03027 ± 0.0373277 (W 0.00253707) | 5.04276 ± 0.0266761 (W 0.00240005) | 5.04722 ± 0.00884836 (W 0.00277345) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234262 ± 0.00513566 (W 0.000841664) | 0.234453 ± 0.00448317 (W 0.00123964) | 0.297 ± 0.000695485 (W 0.00133458) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.194214 ± 0.0020301 (W 0.00113858) | 0.196063 ± 0.00719227 (W 0.00141446) | 0.259432 ± 0.00162562 (W 0.00131177) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.185134 ± 0.00271286 (W 0.000984571) | 0.185474 ± 0.000473001 (W 0.00116399) | 0.220843 ± 0.000952908 (W 0.00178409) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205394 ± 0.0010832 (W 0.00108033) | 0.205923 ± 0.000352236 (W 0.00095499) | 0.294061 ± 0.0123627 (W 0.00114403) | · | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 1e-05 (W 2.50998e-05) | 0.00053 ± 1e-05 (W 4.1833e-05) | 0.00045 ± 0 (W 2.04939e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00303 ± 9.50438e-06 (W 3.34664e-05) | 0.00301 ± 5.7735e-06 (W 3.78444e-05) | 0.00288 ± 1.52753e-05 (W 2.90551e-05) | · | 🔴 colmat 1.05× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009799 ± 5.08953e-05 (W 1.92146e-05) | 0.00978 ± 2.12211e-05 (W 3.91574e-05) | 0.009539 ± 5.50757e-06 (W 3.06806e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024429 ± 0.000146186 (W 0.000134228) | 0.024379 ± 5.7735e-07 (W 0.000189566) | 0.026979 ± 0.000250067 (W 9.9931e-05) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077548 ± 0.000261496 (W 0.000642946) | 0.077718 ± 0.000282484 (W 0.000151027) | 0.084667 ± 0.000277273 (W 0.000404315) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185665 ± 0.000648059 (W 0.00101781) | 0.187334 ± 0.000985951 (W 0.000897006) | 0.196394 ± 0.0014238 (W 0.00119449) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61983 ± 0.00202643 (W 0.00118546) | 0.6193 ± 0.00414818 (W 0.00154968) | 0.652729 ± 0.00439235 (W 0.000936152) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46265 ± 0.0158705 (W 0.00353337) | 1.46628 ± 0.007748 (W 0.00281793) | 1.53066 ± 0.0138071 (W 0.00197265) | · | · |  |
| `gemm/768x768x768/b1` | 5.02427 ± 0.0289287 (W 0.00273124) | 5.07863 ± 0.0557923 (W 0.0023556) | 5.0545 ± 0.0088306 (W 0.00174055) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.333889 ± 0.000921852 (W 0.00129758) | 0.33486 ± 0.000173926 (W 0.00117097) | 0.275382 ± 0.000972855 (W 0.00153644) | · | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.216704 ± 0.000251596 (W 0.001271) | 0.217833 ± 0.00308918 (W 0.00128708) | 0.430376 ± 0.0260283 (W 0.00262761) | · | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.205513 ± 0.00120504 (W 0.000960297) | 0.206263 ± 0.000195533 (W 0.00122336) | 0.291991 ± 0.00253734 (W 0.00159194) | · | 🔵 colmat 1.42× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184774 ± 0.000616144 (W 0.000922739) | 0.185824 ± 0.00167781 (W 0.00102219) | 0.221323 ± 0.00455043 (W 0.00162398) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00161 ± 5.7735e-06 (W 3.30484e-05) | 0.0016 ± 1.1547e-05 (W 2.70185e-05) | 0.00224 ± 2.3094e-05 (W 4.39318e-05) | · | 🔵 colmat 1.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01215 ± 3.95011e-05 (W 3.59486e-05) | 0.01212 ± 6.08276e-06 (W 5.29368e-05) | 0.014679 ± 6.08276e-06 (W 5.79422e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038628 ± 2.13776e-05 (W 2.40894e-05) | 0.038598 ± 4.0129e-05 (W 3.44558e-05) | 0.044439 ± 0.000191338 (W 0.000220955) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090997 ± 6.55744e-05 (W 0.000601606) | 0.090807 ± 0.000180093 (W 0.000803698) | 0.102876 ± 4.41626e-05 (W 0.000421827) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.306121 ± 0.000265393 (W 0.000976939) | 0.30647 ± 0.00104701 (W 0.00111889) | 0.332439 ± 0.000442233 (W 0.00142558) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732936 ± 0.00435821 (W 0.00159234) | 0.732587 ± 0.00286079 (W 0.00110262) | 0.783075 ± 0.00169223 (W 0.00192276) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43458 ± 0.00687501 (W 0.0020249) | 2.42937 ± 0.0019114 (W 0.00223789) | 2.54727 ± 0.00447306 (W 0.00156223) | · | · |  |
| `gemm/512x512x512/b1` | 5.7355 ± 0.00521814 (W 0.00794297) | 5.74587 ± 0.00718659 (W 0.00238932) | 6.02664 ± 0.0134711 (W 0.00172486) | · | · |  |
| `gemm/768x768x768/b1` | 19.5526 ± 0.0233929 (W 0.0130806) | 19.5752 ± 0.0358978 (W 0.0190913) | 20.1007 ± 0.0831931 (W 0.00606791) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761696 ± 0.00151414 (W 0.00162663) | 0.760756 ± 0.0181926 (W 0.0014353) | 0.910441 ± 0.000443772 (W 0.00193488) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.805585 ± 0.0136882 (W 0.00168449) | 0.801744 ± 0.0104613 (W 0.00240242) | 1.10621 ± 0.000572742 (W 0.00122455) | · | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.768496 ± 0.00108264 (W 0.00133298) | 0.770115 ± 0.00120035 (W 0.00131302) | 0.895921 ± 0.00156144 (W 0.000941086) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.762936 ± 0.00422355 (W 0.0015298) | 0.767746 ± 0.00901053 (W 0.00713843) | 1.02146 ± 0.00108336 (W 0.00214706) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 5.7735e-06 (W 2.9141e-05) | 0.00159 ± 1e-05 (W 3.20936e-05) | 0.002209 ± 1.00167e-05 (W 3.83406e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01217 ± 3.21455e-05 (W 3.37979e-05) | 0.01212 ± 3.09892e-05 (W 5.18681e-05) | 0.014759 ± 0.00241334 (W 0.000810254) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038629 ± 4.98029e-05 (W 4.01024e-05) | 0.038628 ± 1.51767e-05 (W 4.38326e-05) | 0.044338 ± 3.27159e-05 (W 7.27069e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091307 ± 0.000270617 (W 5.94138e-05) | 0.090957 ± 0.000209094 (W 0.000141669) | 0.103016 ± 7.60285e-05 (W 0.000402382) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30556 ± 0.000245011 (W 0.000988826) | 0.30577 ± 0.000193443 (W 0.000938197) | 0.332399 ± 0.00129014 (W 0.00109013) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.732846 ± 0.00370475 (W 0.00108637) | 0.731307 ± 0.000992918 (W 0.00158324) | 0.784605 ± 0.000945533 (W 0.00110714) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43079 ± 0.00362604 (W 0.00185334) | 2.4299 ± 0.00369858 (W 0.00212992) | 2.54758 ± 0.0117207 (W 0.00225852) | · | · |  |
| `gemm/512x512x512/b1` | 5.73358 ± 0.0173268 (W 0.002923) | 5.73741 ± 0.00716658 (W 0.00329605) | 6.09559 ± 0.0161687 (W 0.00246902) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.5708 ± 0.0310994 (W 0.013239) | 19.5873 ± 0.0182084 (W 0.0129198) | 20.0964 ± 0.0907712 (W 0.0152523) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.796925 ± 0.000849853 (W 0.00198427) | 0.794975 ± 0.0022228 (W 0.00128456) | 0.94281 ± 0.000952523 (W 0.000950752) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.800234 ± 0.00630547 (W 0.000925242) | 0.803415 ± 0.00114945 (W 0.00486526) | 1.14199 ± 0.00326083 (W 0.00213916) | · | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.763556 ± 0.00360029 (W 0.00283523) | 0.765446 ± 0.00472356 (W 0.00105184) | 1.0209 ± 0.00164366 (W 0.00206201) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.770176 ± 0.000443419 (W 0.000996921) | 0.767195 ± 0.00180178 (W 0.00135564) | 0.895081 ± 0.00272641 (W 0.00103771) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `a228dd5bb8ec91317f3c91378d5011ab0b6e31904dc83b62b1d55088597e152b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-openblas-1t --job-id 4615 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T173711Z-p281.5-before-colmat-kernels-openblas-1t/`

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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2967096 kHz, mean 2978123.837 kHz, median 2978008.5 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1324 sample(s))
</details>

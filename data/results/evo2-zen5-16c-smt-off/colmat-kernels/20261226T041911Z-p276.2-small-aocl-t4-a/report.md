# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T04:42:06.630465Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 599.49% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 144 of 1126 engine cells exceed 5% and carry `!`; median within-process relative SD 0.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 4.72582e-05 (W 4.219e-05) | 0.00215 ± 5.2915e-05 (W 0.000132349) | 0.00088 ± 1e-05 (W 2.70185e-05) | 🔵 colmat 2.36× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00253 ± 8.18535e-05 (W 9.20326e-05) | 0.010959 ± 0.000240251 (W 0.000993459) | 0.00325 ± 8.41843e-05 (W 0.000107703) | 🔵 colmat 4.33× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00592 ± 6.30106e-05 (W 4.65639e-05) | 0.037919 ± 0.00902521 (W 0.00867304) | 0.00659 ± 0.000112398 (W 0.000165651) | 🔵 colmat 6.41× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013719 ± 5.11892e-05 (W 5.29556e-05) | 0.046398 ± 0.0142963 (W 0.0129044) | 0.013589 ± 5.89661e-05 (W 7.74358e-05) | 🔵 colmat 3.38× faster than `faer` (marginal: spread 0.85 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041999 ± 0.000169873 (W 0.000105115) | 0.079567 ± 0.00203538 (W 0.00240697) | 0.039889 ± 4.32474e-05 (W 0.000102163) | 🔵 colmat 1.89× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.098307 ± 0.000309246 (W 0.00043729) | 0.129746 ± 0.00693229 (W 0.0151059) | 0.096247 ± 0.00147797 (W 0.00110226) | 🔵 colmat 1.32× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32124 ± 0.00155147 (W 0.00121668) | 0.327361 ± 0.00306887 (W 0.0035125) | 0.322391 ± 0.0161223 (W 0.0020139) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.782856 ± 0.00113635 (W 0.00291809) | 0.782436 ± 0.00203007 (W 0.00280829) | 1.10118 ± 0.027981 (W 0.0115544) | · | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.59749 ± 0.0151071 (W 0.00938945) | 2.61341 ± 0.0143307 (W 0.00789606) | 2.64615 ± 0.258259 (W 0.00482312) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.134366 ± 0.000135277 (W 0.000944378) | 0.186184 ± 0.000393446 (W 0.000964313) | 0.112496 ± 0.000938968 (W 0.000983654) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.147496 ± 0.00875541 (W 0.0107366) | 0.209813 ± 0.00127424 (W 0.016182) | 0.176265 ± 0.000782535 (W 0.00135383) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097447 ± 0.000591862 (W 0.00147028) | 0.121716 ± 0.000477912 (W 0.000684105) | 0.098167 ± 0.000641561 (W 0.000252646) | 🔵 colmat 1.25× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107247 ± 0.000979047 (W 0.000613775) | 0.118856 ± 0.000434749 (W 0.00127104) | 0.128755 ± 0.0017597 (W 0.00128721) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00088 ± 2.08167e-05 (W 6.1887e-05) | 0.002089 ± 0.000101129 (W 9.31622e-05) | 0.00086 ± 5.7735e-06 (W 3.11448e-05) | 🔵 colmat 2.37× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0024 ± 8.14453e-05 (W 8.46759e-05) | 0.010589 ± 0.000289367 (W 0.000647754) | 0.0033 ± 1e-05 (W 9.81692e-05) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005829 ± 1.95021e-05 (W 4.03733e-05) | 0.022569 ± 0.00748535 (W 0.00876104) | 0.00663 ± 5.70117e-05 (W 0.000108278) | 🔵 colmat 3.87× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013779 ± 3.51188e-05 (W 9.18276e-05) | 0.034599 ± 0.00916558 (W 0.00923978) | 0.01346 ± 4.04145e-05 (W 0.000105661) | 🔵 colmat 2.51× faster than `faer` (marginal: spread 0.77 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042029 ± 0.000128103 (W 9.39372e-05) | 0.077677 ± 0.000779508 (W 0.00241134) | 0.039948 ± 8.07486e-05 (W 7.81025e-05) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097667 ± 0.00101264 (W 0.0001521) | 0.133886 ± 0.00593274 (W 0.0126041) | 0.093777 ± 0.000406325 (W 0.00102789) | 🔵 colmat 1.37× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32182 ± 0.00229814 (W 0.00128822) | 0.32712 ± 0.0032367 (W 0.00245279) | 0.340779 ± 0.0167565 (W 0.00170549) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.785026 ± 0.00224029 (W 0.00307332) | 0.783846 ± 0.00155087 (W 0.00258858) | 1.12908 ± 0.0167388 (W 0.0130061) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.6015 ± 0.0149561 (W 0.00809043) | 2.60803 ± 0.0047707 (W 0.00761676) | 3.13969 ± 0.352527 (W 0.00609652) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096417 ± 0.000382797 (W 0.000524566) | 0.406547 ± 0.000439705 (W 0.00321349) | 0.100716 ± 7.19745e-05 (W 0.000379455) | 🔵 colmat 4.22× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.164415 ± 0.0114276 (W 0.00269008) | 0.184874 ± 0.00353347 (W 0.00198125) | 0.183194 ± 0.000797642 (W 0.000872639) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.106447 ± 0.000856757 (W 0.00203826) | 0.119156 ± 0.00044456 (W 0.00116524) | 0.129816 ± 0.0137875 (W 0.00113083) | 🔵 colmat 1.12× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098237 ± 0.00141099 (W 0.000576177) | 0.121257 ± 0.000771188 (W 0.000879258) | 0.098517 ± 0.00105192 (W 0.000970055) | 🔵 colmat 1.23× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00149 ± 2e-05 (W 3.04959e-05) | 0.00329 ± 1.67432e-05 (W 2.62145e-05) | 0.00244 ± 3.51188e-05 (W 7.56968e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00696 ± 3.21455e-05 (W 3.67723e-05) | 0.018819 ± 0.00117577 (W 0.00184223) | 0.00775 ± 2.88675e-05 (W 5.6588e-05) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0205 ± 5.27289e-05 (W 2.28736e-05) | 0.040969 ± 0.000280535 (W 0.00291935) | 0.021449 ± 0.000223137 (W 0.000140251) | 🔵 colmat 2.00× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046728 ± 0.000230847 (W 5.01926e-05) | 0.064728 ± 0.000920942 (W 0.00411105) | 0.049029 ± 4.52806e-05 (W 0.000555828) | 🔵 colmat 1.39× faster than `faer` | · |  |
| `gemm/192x192x192/b1` | 0.156745 ± 0.000619919 (W 0.000166793) | 0.159295 ± 0.000320364 (W 0.00123147) | 0.162715 ± 0.00164928 (W 0.00112081) | · | · |  |
| `gemm/256x256x256/b1` | 0.377858 ± 0.00455978 (W 0.00104543) | 0.382708 ± 0.00130977 (W 0.00151423) | 0.483345 ± 0.0049995 (W 0.00159395) | · | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23214 ± 0.00177513 (W 0.00180101) | 1.23467 ± 0.00164267 (W 0.00249548) | 1.32678 ± 0.00941268 (W 0.00417371) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.91618 ± 0.00819462 (W 0.00554762) | 2.93452 ± 0.00806384 (W 0.00165498) | 3.85911 ± 0.0135771 (W 0.00715393) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.98321 ± 0.0401574 (W 0.004394) | 9.99359 ± 0.0190056 (W 0.00759711) | 13.0637 ± 0.0307497 (W 0.00872648) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.388948 ± 0.00521786 (W 0.00191536) | 0.557612 ± 0.000184609 (W 0.00140536) | 0.391948 ± 0.00962144 (W 0.00216808) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.412927 ± 0.000635295 (W 0.0019205) | 0.485995 ± 0.00141099 (W 0.00402413) | 0.375549 ± 0.0031457 (W 0.00245208) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.376739 ± 0.00195005 (W 0.00120861) | 0.408807 ± 0.00163531 (W 0.00371974) | 0.394168 ± 0.00124313 (W 0.00131001) | 🔵 colmat 1.09× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385008 ± 0.000949052 (W 0.00190711) | 0.397478 ± 0.000640026 (W 0.00105978) | 0.475656 ± 0.0095275 (W 0.00190954) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00153 ± 2.5632e-05 (W 6.06811e-05) | 0.00328 ± 1.73205e-05 (W 2.16795e-05) | 0.0024 ± 4.3589e-05 (W 3.40176e-05) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00693 ± 0.000198578 (W 2.92951e-05) | 0.019419 ± 0.000610246 (W 0.00205138) | 0.00784 ± 2.08167e-05 (W 4.35569e-05) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02046 ± 5.70117e-05 (W 5.88583e-05) | 0.042219 ± 0.00221068 (W 0.0051677) | 0.02142 ± 9.05005e-05 (W 7.31389e-05) | 🔵 colmat 2.06× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046708 ± 0.000433851 (W 0.000736345) | 0.066278 ± 0.00202593 (W 0.00259036) | 0.049308 ± 9.60052e-05 (W 0.000152602) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156875 ± 0.000211266 (W 0.000727887) | 0.159555 ± 0.00101106 (W 0.00100523) | 0.164165 ± 0.000326241 (W 0.00116206) | · | · |  |
| `gemm/256x256x256/b1` | 0.378448 ± 0.00400271 (W 0.00156337) | 0.382628 ± 0.00127845 (W 0.00162722) | 0.490865 ± 0.00359652 (W 0.00144096) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23679 ± 0.00171217 (W 0.00395514) | 1.23678 ± 0.00238782 (W 0.00182328) | 1.33065 ± 0.00237364 (W 0.00386899) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.9153 ± 0.0017569 (W 0.00261976) | 2.91773 ± 0.00822027 (W 0.0050862) | 3.879 ± 0.00451241 (W 0.00888495) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.97883 ± 0.0192402 (W 0.00755262) | 9.97252 ± 0.021225 (W 0.0050944) | 13.1035 ± 0.0070752 (W 0.004563) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.343869 ± 0.000550182 (W 0.0016509) | 0.977659 ± 0.00661582 (W 0.0127363) | 0.391708 ± 0.000817931 (W 0.00157079) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.416817 ± 0.00392117 (W 0.00173366) | 0.466346 ± 0.00145197 (W 0.00406041) | 0.418717 ± 0.00280524 (W 0.00143651) | 🔵 colmat 1.12× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.382678 ± 0.000733508 (W 0.00130788) | 0.398148 ± 0.000909517 (W 0.0013126) | 0.464475 ± 0.0025734 (W 0.00182641) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.374618 ± 0.00187644 (W 0.00125866) | 0.405918 ± 0.00231658 (W 0.0029176) | 0.391978 ± 0.00138942 (W 0.00145471) | 🔵 colmat 1.08× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1e-05 (W 1.92354e-05) | 0.0017 ± 9.07377e-05 (W 0.000127794) | 0.00175 ± 3.05505e-05 (W 8.89944e-05) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00174 ± 6.50641e-05 (W 0.000176667) | 0.00526 ± 0.000796403 (W 0.000818147) | 0.00294 ± 1.57162e-05 (W 6.64545e-05) | 🔵 colmat 3.02× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00363 ± 7.76745e-05 (W 8.52643e-05) | 0.018809 ± 0.0004084 (W 0.000580671) | 0.00479 ± 2.04206e-05 (W 5.27371e-05) | 🔵 colmat 5.18× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006579 ± 0.000392794 (W 1.58177e-05) | 0.044859 ± 0.000526299 (W 0.00439694) | 0.007629 ± 0.000105025 (W 9.06708e-05) | 🔵 colmat 6.82× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020869 ± 9.50438e-06 (W 4.05376e-05) | 0.115657 ± 0.0259923 (W 0.0208875) | 0.027299 ± 0.000108167 (W 6.93556e-05) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050328 ± 0.000181853 (W 0.00017141) | 0.121087 ± 0.00435002 (W 0.0146726) | 0.048149 ± 3.76431e-05 (W 0.000133904) | 🔵 colmat 2.41× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.157655 ± 0.000678454 (W 0.000919413) | 0.231022 ± 0.00129946 (W 0.00290422) | 0.155025 ± 0.000834286 (W 0.00100415) | 🔵 colmat 1.47× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.370748 ± 0.00365906 (W 0.00185389) | 0.450366 ± 0.0241171 (W 0.0164348) | 0.478235 ± 0.0143883 (W 0.00217856) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29661 ± 0.00601803 (W 0.00562114) | 1.29145 ± 0.00268794 (W 0.00540411) | 1.33591 ± 0.00448623 (W 0.002421) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063318 ± 0.000548003 (W 0.000148944) | 0.178404 ± 0.000556184 (W 0.00111795) | 0.064088 ± 0.000453468 (W 0.000287837) | 🔵 colmat 2.82× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.050199 ± 0.00026119 (W 0.000251599) | 0.084738 ± 0.000757404 (W 0.0015826) | 0.049128 ± 0.000408975 (W 0.000139123) | 🔵 colmat 1.69× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.046579 ± 0.000104165 (W 7.75003e-05) | 0.061248 ± 0.000823731 (W 0.000799365) | 0.047369 ± 0.00010635 (W 0.000112842) | 🔵 colmat 1.31× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052359 ± 0.000255344 (W 0.000177303) | 0.065688 ± 0.000763741 (W 0.00151693) | 0.060268 ± 0.00370168 (W 0.000655424) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` (marginal: spread 0.93 of the difference) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.1547e-05 (W 2.28035e-05) | 0.00165 ± 0.000100167 (W 7.23187e-05) | 0.00177 ± 2.02567e-05 (W 0.000113004) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00183 ± 6.50641e-05 (W 8.98332e-05) | 0.0059 ± 0.00044238 (W 0.000356499) | 0.00297 ± 5.56776e-05 (W 4.97996e-05) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0035 ± 0.000134128 (W 0.000112584) | 0.01948 ± 0.000430171 (W 0.000605181) | 0.004729 ± 8.48548e-05 (W 9.65826e-05) | 🔵 colmat 5.57× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00716 ± 0.000305505 (W 0.000138092) | 0.043838 ± 0.00424778 (W 0.00444986) | 0.00768 ± 5e-05 (W 8.93264e-05) | 🔵 colmat 6.12× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020849 ± 3.78594e-05 (W 2.96361e-05) | 0.115516 ± 0.00171243 (W 0.0212539) | 0.027549 ± 0.00012108 (W 0.000710014) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050398 ± 0.000101589 (W 0.000122181) | 0.115867 ± 0.0135544 (W 0.0156372) | 0.048099 ± 0.000104165 (W 0.000102544) | 🔵 colmat 2.30× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158125 ± 9.16515e-05 (W 0.00130678) | 0.229522 ± 0.00124949 (W 0.00421161) | 0.154015 ± 0.000432528 (W 0.000305745) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.371808 ± 0.00068514 (W 0.00107591) | 0.417067 ± 0.01467 (W 0.0170541) | 0.487885 ± 0.0132075 (W 0.00317299) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.28779 ± 0.000594508 (W 0.00713595) | 1.29352 ± 0.0046402 (W 0.00480903) | 1.3267 ± 0.00833853 (W 0.00366021) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085187 ± 0.000401123 (W 0.000133005) | 0.240413 ± 0.00243614 (W 0.00284383) | 0.127096 ± 0.00072 (W 0.0005228) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.056758 ± 0.000601105 (W 0.000146629) | 0.067448 ± 0.000648999 (W 0.000469287) | 0.057108 ± 0.000925761 (W 0.000689152) | 🔵 colmat 1.19× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.052638 ± 0.000865795 (W 0.00016456) | 0.065248 ± 0.000603987 (W 0.00161673) | 0.058068 ± 0.00520355 (W 0.000413183) | 🔵 colmat 1.24× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.047178 ± 0.000271846 (W 0.000848588) | 0.061688 ± 0.000531445 (W 0.00169675) | 0.047739 ± 0.000207846 (W 0.000137823) | 🔵 colmat 1.31× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0011 ± 7.57188e-05 (W 2.16795e-05) | 0.00281 ± 3.21455e-05 (W 0.000149276) | 0.00208 ± 2.08167e-05 (W 5.24404e-05) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00384 ± 1.52753e-05 (W 0.00010052) | 0.01329 ± 0.000379685 (W 0.000755671) | 0.00464 ± 0.000113227 (W 4.61519e-05) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010549 ± 3.59212e-05 (W 3.21139e-05) | 0.042748 ± 0.000650528 (W 0.00829651) | 0.01123 ± 2.95014e-05 (W 5.03806e-05) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024699 ± 6.55744e-05 (W 3.18009e-05) | 0.042258 ± 0.00848705 (W 0.0048666) | 0.02506 ± 4.7085e-05 (W 0.000104734) | 🔵 colmat 1.71× faster than `faer` (marginal: spread 0.94 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077817 ± 0.000190238 (W 0.000129264) | 0.109737 ± 0.00137394 (W 0.00187166) | 0.077458 ± 0.000198008 (W 7.11639e-05) | 🔵 colmat 1.41× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183534 ± 0.000530503 (W 0.00126136) | 0.212573 ± 0.00120018 (W 0.00607151) | 0.182934 ± 0.00385076 (W 0.000984977) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.614871 ± 0.00214028 (W 0.00223073) | 0.61618 ± 0.000591355 (W 0.00183315) | 0.611411 ± 0.0013 (W 0.00141185) | · | · |  |
| `gemm/512x512x512/b1` | 1.48012 ± 0.000574056 (W 0.00286272) | 1.48035 ± 0.0032628 (W 0.0043352) | 2.2102 ± 0.0107459 (W 0.0129689) | · | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.94081 ± 0.00477643 (W 0.00571458) | 4.94317 ± 0.0036179 (W 0.0063202) | 5.07316 ± 0.0741518 (W 0.00688764) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208963 ± 0.00272924 (W 0.000904989) | 0.282301 ± 0.00152207 (W 0.00140941) | 0.208243 ± 0.000915114 (W 0.00102217) | 🔵 colmat 1.35× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.206434 ± 0.000316555 (W 0.00151746) | 0.260602 ± 0.00073228 (W 0.00754571) | 0.194724 ± 0.00443895 (W 0.00122237) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.75 of the difference) |  |
| `gemm/4096x64x64/b1` | 0.193804 ± 0.000737586 (W 0.00150864) | 0.217443 ± 0.000251595 (W 0.00160985) | 0.183484 ± 0.000848251 (W 0.000883681) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195944 ± 0.00133065 (W 0.000451365) | 0.203604 ± 0.000713246 (W 0.00111325) | 0.240173 ± 0.00252199 (W 0.00146182) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00117 ± 5.50757e-05 (W 2.48998e-05) | 0.002779 ± 8.00021e-05 (W 0.000129527) | 0.0021 ± 2.88675e-05 (W 8.15475e-05) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00376 ± 7.54983e-05 (W 6.54996e-05) | 0.012709 ± 0.000377664 (W 0.000635299) | 0.00456 ± 5.1316e-05 (W 8.5488e-05) | 🔵 colmat 3.38× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010949 ± 0.000306491 (W 0.000232461) | 0.043109 ± 0.000168791 (W 0.000965675) | 0.011309 ± 7.53459e-05 (W 9.91373e-05) | 🔵 colmat 3.94× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024659 ± 9.0185e-05 (W 5.56255e-05) | 0.049489 ± 0.0020902 (W 0.00834493) | 0.025089 ± 0.000118745 (W 8.00956e-05) | 🔵 colmat 2.01× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077727 ± 0.000204035 (W 0.000125233) | 0.110546 ± 0.000805254 (W 0.00158734) | 0.077418 ± 0.000235245 (W 0.000971398) | 🔵 colmat 1.42× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183145 ± 0.000437981 (W 0.000810512) | 0.212413 ± 0.00108956 (W 0.0071589) | 0.186474 ± 0.0079126 (W 0.000630516) | 🔵 colmat 1.16× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.61525 ± 0.00150778 (W 0.00156538) | 0.617171 ± 0.00277769 (W 0.00334178) | 0.61256 ± 0.000290844 (W 0.000955617) | · | · |  |
| `gemm/512x512x512/b1` | 1.47567 ± 0.00246795 (W 0.00366887) | 1.47872 ± 0.00355542 (W 0.00383112) | 2.18973 ± 0.00821896 (W 0.0108647) | · | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.93371 ± 0.00811019 (W 0.00466311) | 4.94408 ± 0.0096259 (W 0.00662144) | 5.06752 ± 0.0050927 (W 0.00575316) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.201513 ± 0.000237803 (W 0.00143996) | 0.516654 ± 0.00102432 (W 0.00375457) | 0.173185 ± 0.000325115 (W 0.00108774) | 🔵 colmat 2.56× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.204504 ± 0.000395664 (W 0.00198358) | 0.232103 ± 0.000400666 (W 0.00256518) | 0.224643 ± 0.00166148 (W 0.00139897) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.193624 ± 0.000228554 (W 0.00108458) | 0.204443 ± 0.000519423 (W 0.00102366) | 0.243802 ± 0.00769685 (W 0.00184503) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193424 ± 0.000394775 (W 0.000788334) | 0.215953 ± 0.0012885 (W 0.00266204) | 0.183855 ± 0.000640021 (W 0.00111943) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.172285 ± 0.00236286 (W 0.00178923) | 0.586502 ± 0.00385198 (W 0.00440646) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183434 ± 0.00127884 (W 0.000964619) | 0.282581 ± 0.00201001 (W 0.00104426) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.69105 ± 0.0475793 (W 0.00834582) | 22.4795 ± 0.144625 (W 0.0565816) | - | 🔵 colmat 8.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.43096 ± 0.0167807 (W 0.0328834) | 7.97775 ± 0.0324965 (W 0.0247733) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66221 ± 0.0172145 (W 0.0045509) | 35.869 ± 15.4273 (W 4.81964) | - | 🔵 colmat 21.58× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.92932 ± 0.110108 (W 0.0110655) | 13.5923 ± 12.3218 (W 1.50889) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.076138 ± 0.00209328 (W 0.001144) | 1.09949 ± 0.0103236 (W 0.254022) | - | 🔵 colmat 14.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.135045 ± 0.00122292 (W 0.000994789) | 0.275541 ± 0.0226277 (W 0.00684558) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.32264 ± 0.000355949 (W 0.00148068) | 0.768726 ± 0.00578321 (W 0.00341915) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.337649 ± 0.00220913 (W 0.0023708) | 0.542613 ± 0.00127237 (W 0.00222508) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.57402 ± 0.0436652 (W 0.0157247) | 31.7172 ± 0.112156 (W 0.0630448) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.55123 ± 0.0546591 (W 0.0820417) | 16.0183 ± 0.00657269 (W 0.0189441) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.22306 ± 0.0489138 (W 0.0074643) | 10.5654 ± 2.82496 (W 0.0138519) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.747 ± 0.0632647 (W 0.170879) | 31.1966 ± 6.07122 (W 1.11148) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.228382 ± 0.00057 (W 0.000963342) | 0.506044 ± 0.00153262 (W 0.00215324) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.358748 ± 0.0032303 (W 0.00203164) | 0.818654 ± 0.00170166 (W 0.00319162) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.355338 ± 0.00172414 (W 0.00144349) | 2.14819 ± 0.0336809 (W 0.0790662) | - | 🔵 colmat 6.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.14835 ± 0.0218557 (W 0.0203526) | 48.714 ± 1.80688 (W 0.324184) | - | 🔵 colmat 7.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.53814 ± 5.64202 (W 0.020519) | 6.10416 ± 0.934656 (W 0.0265774) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.387678 ± 0.00177471 (W 0.00267143) | 0.442466 ± 0.00124022 (W 0.00250595) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.450586 ± 0.00227073 (W 0.00248387) | 2.02833 ± 0.0492929 (W 0.0949354) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.64853 ± 0.00185111 (W 0.00224467) | 0.861192 ± 0.0221254 (W 0.0175572) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.6335 ± 0.268531 (W 0.0333793) | 52.5606 ± 0.342181 (W 0.235366) | - | 🔵 colmat 4.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.3842 ± 0.0679056 (W 0.0232331) | 20.1569 ± 1.93929 (W 0.032807) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 6.68158 ± 2.57645 (W 0.0214776) | 5.9652 ± 0.21568 (W 0.0189935) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.62532 ± 0.0347502 (W 0.0251827) | 9.22442 ± 31.8396 (W 0.0429022) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.405337 ± 0.00121196 (W 0.00310156) | 0.458166 ± 0.00228763 (W 0.00293521) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.213213 ± 0.00350016 (W 0.00146778) | 0.369849 ± 0.0049167 (W 0.00277583) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.561482 ± 0.00502629 (W 0.00436499) | 0.994739 ± 0.00542323 (W 0.00546103) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.561582 ± 0.00193975 (W 0.00310786) | 0.994539 ± 0.00379969 (W 0.00285163) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.4343 ± 0.0523115 (W 0.0242073) | 19.6324 ± 0.0310798 (W 0.0697923) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.4861 ± 0.0448906 (W 0.01707) | 19.6054 ± 0.0177661 (W 0.0499109) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.36206 ± 0.00527867 (W 0.00777227) | 15.5519 ± 0.0490905 (W 0.012108) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.36706 ± 0.02924 (W 0.0187307) | 15.5214 ± 0.0346181 (W 0.0108911) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.512604 ± 0.00285068 (W 0.00188724) | 0.94825 ± 0.00347293 (W 0.0034605) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.509394 ± 0.00230104 (W 0.002301) | 0.94789 ± 0.00267381 (W 0.00237466) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.831833 ± 0.00312468 (W 0.00439418) | 1.35986 ± 0.00191384 (W 0.00549717) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.830223 ± 0.00575627 (W 0.0037872) | 1.36682 ± 0.00505829 (W 0.00557276) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.2601 ± 0.0373601 (W 0.0353365) | 25.3687 ± 0.0600604 (W 0.0396659) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.3597 ± 0.0312776 (W 0.0342374) | 25.5022 ± 0.0258983 (W 0.0906762) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.2811 ± 0.0568815 (W 0.0373319) | 21.3929 ± 0.109857 (W 0.0380408) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.2647 ± 0.0352118 (W 0.026681) | 21.5321 ± 0.0575955 (W 0.0321452) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.770975 ± 0.00201281 (W 0.0012597) | 1.326 ± 0.00208106 (W 0.00246339) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.777266 ± 0.00120282 (W 0.00172981) | 1.33452 ± 0.00214271 (W 0.00277334) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.082168 ± 0.000898786 (W 0.00231317) | 0.073508 ± 0.000768076 (W 0.0011146) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.080747 ± 0.00103274 (W 0.00215436) | 0.074588 ± 0.000844616 (W 0.000675933) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.74933 ± 0.025103 (W 0.0157974) | 3.66473 ± 0.0223263 (W 0.063823) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.71526 ± 0.0175543 (W 0.00955999) | 3.60779 ± 0.00663164 (W 0.00769576) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109626 ± 0.000460941 (W 0.00077664) | 0.212273 ± 0.000882432 (W 0.00152944) | 0.133186 ± 0.00169742 (W 0.00119247) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128376 ± 0.000404269 (W 0.000933659) | 0.226563 ± 0.00102806 (W 0.00141763) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.02869 ± 0.0268933 (W 0.00226228) | 3.6618 ± 0.00607562 (W 0.011248) | 4.92822 ± 0.0561296 (W 0.00720612) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.22044 ± 0.0416969 (W 0.0102446) | 3.90493 ± 0.0219262 (W 0.0153709) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.53481 ± 0.0065061 (W 0.0051403) | 2.87547 ± 0.0180791 (W 0.225404) | 4.70975 ± 0.00286357 (W 0.00778974) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.7632 ± 0.00308662 (W 0.00410719) | 2.78077 ± 0.119146 (W 0.154547) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.059088 ± 0.000292803 (W 0.000306475) | 0.071628 ± 0.014769 (W 0.0121182) | 0.066218 ± 0.000342101 (W 0.000323914) | · | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071708 ± 8.71799e-05 (W 0.000963071) | 0.100536 ± 0.00913124 (W 0.00774021) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.263192 ± 0.00143054 (W 0.00181267) | 0.522204 ± 0.00150985 (W 0.00195786) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.279001 ± 0.00244984 (W 0.00220641) | 0.488195 ± 0.00743062 (W 0.00851094) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.7389 ± 0.00916043 (W 0.0196695) | 10.3398 ± 0.0465614 (W 0.0138768) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.20675 ± 0.0112219 (W 0.010976) | 9.70762 ± 0.0126557 (W 0.0226228) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.66921 ± 0.0433637 (W 0.00899594) | 22.3819 ± 0.0631483 (W 0.0669001) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.4848 ± 0.132195 (W 0.0107609) | 20.7848 ± 0.0948156 (W 0.101519) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.296351 ± 0.00202057 (W 0.000801761) | 0.705588 ± 0.00281255 (W 0.00220707) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.297281 ± 0.0014839 (W 0.00103833) | 0.680078 ± 0.00275447 (W 0.00253431) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.31485 ± 0.00043 (W 0.00116565) | 0.525433 ± 0.0030733 (W 0.00119494) | 0.399838 ± 0.00353579 (W 0.00245863) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 5.74221 ± 0.0212461 (W 0.00605458) | 8.17587 ± 0.0356655 (W 0.0130123) | 4.39305 ± 0.0296346 (W 0.0102856) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.90676 ± 0.00559146 (W 0.00586844) | 3.04241 ± 0.0103729 (W 0.0104352) | 16.1186 ± 0.00748186 (W 0.0191773) | · | 🔵 colmat 5.55× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.125476 ± 0.00042548 (W 0.00109723) | 0.155245 ± 0.00108503 (W 0.00175916) | 0.673429 ± 0.0091612 (W 0.00518208) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 5.37× faster than `lapack-aocl` |  |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.405557 ± 0.00184641 (W 0.000993894) | 0.61687 ± 0.00284054 (W 0.00297889) | 0.754936 ± 0.0096324 (W 0.00739229) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.590062 ± 0.00508524 (W 0.0026076) | 0.843043 ± 0.0201136 (W 0.0201299) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 9.49562 ± 0.105995 (W 0.0151981) | 11.9408 ± 0.0207177 (W 0.0182422) | 12.6369 ± 1.17272 (W 0.0248935) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 12.7674 ± 0.00978125 (W 0.0212592) | 12.6497 ± 0.0974223 (W 0.256378) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.0998 ± 0.00630487 (W 0.00338143) | 3.24217 ± 0.0135667 (W 0.00535388) | 17.2108 ± 0.0471117 (W 0.0299805) | · | 🔵 colmat 5.55× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.41449 ± 0.00332224 (W 0.00758652) | 3.5925 ± 0.0760419 (W 0.00536903) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.137326 ± 0.000511892 (W 0.00100142) | 0.170464 ± 0.00299226 (W 0.00130813) | 0.742396 ± 0.0130962 (W 0.0029832) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 5.41× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.152335 ± 0.000155027 (W 0.000224266) | 0.186704 ± 0.0015176 (W 0.00135773) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.507764 ± 0.00362506 (W 0.00154728) | 0.940271 ± 0.00227061 (W 0.00522437) | 0.650129 ± 0.00578488 (W 0.00417639) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.507724 ± 0.00398696 (W 0.00153392) | 0.940651 ± 0.00352221 (W 0.00731894) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.28159 ± 0.00474041 (W 0.0163669) | 15.5902 ± 0.0133856 (W 0.0224186) | 10.6547 ± 0.0587547 (W 0.0201041) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.29589 ± 0.0210286 (W 0.0134371) | 15.5662 ± 0.0353104 (W 0.028119) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.3737 ± 0.0373271 (W 0.0187426) | 19.6379 ± 0.010434 (W 0.0186008) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.4509 ± 0.047297 (W 0.0424956) | 19.6491 ± 0.0115663 (W 0.0449413) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.554633 ± 0.00539796 (W 0.00553343) | 0.985268 ± 0.00468045 (W 0.00824098) | 1.35888 ± 0.00136539 (W 0.00810292) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.556303 ± 0.00374078 (W 0.00355562) | 0.983658 ± 0.00118187 (W 0.00388085) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.782525 ± 0.00606842 (W 0.00133542) | 1.32783 ± 0.0012642 (W 0.00284321) | 1.30509 ± 0.0112978 (W 0.00388603) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.783845 ± 0.00222855 (W 0.00232654) | 1.33301 ± 0.00346298 (W 0.00410495) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.1861 ± 0.0382742 (W 0.0282244) | 21.4242 ± 0.0401727 (W 0.0333396) | 25.2081 ± 0.854171 (W 0.0586223) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.2668 ± 0.0286573 (W 0.0409129) | 21.5136 ± 0.05967 (W 0.0604403) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.1946 ± 0.0559879 (W 0.0509527) | 25.4077 ± 0.12305 (W 0.0350939) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.2367 ± 0.0343643 (W 0.0377672) | 25.494 ± 0.0396678 (W 0.194818) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.831501 ± 0.0067847 (W 0.00599087) | 1.36415 ± 0.0032745 (W 0.00402685) | 2.86653 ± 0.00832655 (W 0.0321464) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.833573 ± 0.00088865 (W 0.0036746) | 1.37945 ± 0.00217512 (W 0.00444932) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.105516 ± 0.00556101 (W 0.000854032) | 0.097307 ± 0.00684755 (W 0.000908807) | 0.195424 ± 0.00165844 (W 0.00221836) | · | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.103376 ± 0.00239665 (W 0.000954569) | 0.098107 ± 0.00122349 (W 0.00100143) | 0.341939 ± 0.00031225 (W 0.00385545) | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.85 of the difference) | 🔵 colmat 3.31× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.47494 ± 0.139544 (W 0.128788) | 4.35225 ± 0.706213 (W 0.00532336) | 9.03983 ± 2.32693 (W 0.0658955) | · | 🔵 colmat 2.02× faster than `lapack-aocl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.56917 ± 0.916329 (W 0.0153061) | 4.41666 ± 1.94674 (W 0.0128067) | 8.09331 ± 0.640606 (W 0.0320539) | · | 🔵 colmat 1.77× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.353499 ± 0.00208347 (W 0.00108255) | 0.873713 ± 0.0148088 (W 0.0126059) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.387717 ± 0.00561179 (W 0.00155406) | 0.461936 ± 0.0033616 (W 0.00182613) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.93326 ± 0.0341151 (W 0.0320798) | 41.5566 ± 0.0486955 (W 0.211674) | - | 🔵 colmat 4.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.3709 ± 0.354286 (W 0.0517223) | 17.4871 ± 0.0760958 (W 0.0640552) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.73371 ± 0.0122792 (W 0.0114225) | 39.9844 ± 0.222042 (W 8.52667) | - | 🔵 colmat 8.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.14888 ± 0.15078 (W 0.0392098) | 13.1064 ± 0.608246 (W 1.0997) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.160865 ± 0.00102178 (W 0.00123068) | 1.18281 ± 0.265731 (W 0.201798) | - | 🔵 colmat 7.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.233973 ± 0.00269813 (W 0.00176942) | 0.304411 ± 0.0274241 (W 0.0232446) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.556123 ± 0.00121646 (W 0.00236744) | 1.73959 ± 0.0675709 (W 0.0134809) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.600531 ± 0.00262763 (W 0.00487728) | 1.17744 ± 0.00914896 (W 0.00266158) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 20.5843 ± 0.101241 (W 0.0412842) | 55.5114 ± 0.312546 (W 0.0505873) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 22.3083 ± 0.167184 (W 0.0744415) | 33.6548 ± 1.31859 (W 0.0419392) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.1494 ± 0.0633488 (W 0.0207669) | 20.4474 ± 0.212183 (W 0.0178075) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 23.045 ± 0.551545 (W 0.0942934) | 69.2749 ± 90.2215 (W 0.110985) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.405267 ± 0.00430442 (W 0.00178996) | 1.06621 ± 0.00594715 (W 0.00231273) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.525533 ± 0.00345696 (W 0.0016956) | 1.68461 ± 0.0694527 (W 0.00769318) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.666729 ± 0.00186658 (W 0.00288826) | 2.40532 ± 0.0442649 (W 0.0465403) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 16.4145 ± 0.0369947 (W 0.028382) | 88.2262 ± 4.58958 (W 0.17142) | - | 🔵 colmat 5.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 14.1586 ± 2.22635 (W 0.0252071) | 15.9123 ± 2.60992 (W 0.0356125) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.539273 ± 0.0238225 (W 0.00306002) | 0.61296 ± 0.0160247 (W 0.00321406) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.924771 ± 0.0101921 (W 0.00360145) | 2.70628 ± 0.0868964 (W 0.0324885) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.35174 ± 0.00441965 (W 0.00542883) | 1.69134 ± 0.0109455 (W 0.0242733) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 31.625 ± 0.180256 (W 0.148408) | 94.1451 ± 0.946056 (W 0.361504) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 38.9413 ± 0.314347 (W 0.126683) | 50.6105 ± 6.11836 (W 0.224725) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.819 ± 0.461556 (W 0.00945736) | 13.1243 ± 0.206355 (W 0.0286473) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.9637 ± 0.0689544 (W 0.02862) | 16.8454 ± 0.948052 (W 0.0321553) | - | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.569892 ± 0.00171358 (W 0.00266537) | 0.63246 ± 0.00434893 (W 0.00345928) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.462105 ± 0.00373781 (W 0.00274825) | 0.564113 ± 0.000260634 (W 0.0025225) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.970889 ± 0.00621289 (W 0.00214634) | 1.46472 ± 0.00805107 (W 0.00386523) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.983439 ± 0.00919427 (W 0.00179556) | 1.46024 ± 0.00418367 (W 0.00551081) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 28.9306 ± 0.169863 (W 0.0600694) | 39.2955 ± 0.0471323 (W 0.0511521) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 28.8445 ± 0.177707 (W 0.0764382) | 39.3818 ± 0.149593 (W 0.0478201) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 20.4065 ± 0.0506664 (W 0.0306738) | 30.3103 ± 0.030937 (W 0.0346586) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 20.3869 ± 0.0256825 (W 0.0426097) | 30.5003 ± 0.0955154 (W 0.0500628) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.919111 ± 0.0034424 (W 0.0025366) | 1.411 ± 0.0058948 (W 0.00424185) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.916132 ± 0.001725 (W 0.00240951) | 1.41413 ± 0.00306068 (W 0.00500051) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.46592 ± 0.00100664 (W 0.0049115) | 2.08343 ± 0.00607869 (W 0.00395119) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.47882 ± 0.00556563 (W 0.00311365) | 2.10939 ± 0.0280538 (W 0.005384) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 45.9839 ± 0.12484 (W 0.0443569) | 56.3693 ± 0.438478 (W 0.0662721) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 46.2397 ± 0.223911 (W 0.116173) | 56.7401 ± 0.0475627 (W 0.0698152) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 38.1192 ± 0.144318 (W 0.0577093) | 48.1741 ± 0.25143 (W 0.0462686) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 38.1587 ± 0.0332458 (W 0.0360436) | 48.068 ± 0.0694414 (W 0.040242) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.42244 ± 0.0028959 (W 0.0030188) | 2.04885 ± 0.00323641 (W 0.00420313) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.42935 ± 0.00886606 (W 0.00348107) | 2.0628 ± 0.0157122 (W 0.00410729) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.242812 ± 0.00226809 (W 0.00199703) | 0.226883 ± 0.000871883 (W 0.00100182) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.239142 ± 0.00239306 (W 0.00168621) | 0.227363 ± 0.0061621 (W 0.00136526) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.5021 ± 0.0269149 (W 0.0175272) | 13.1316 ± 0.0825557 (W 0.0393645) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.4895 ± 0.0496385 (W 0.0363297) | 13.0358 ± 0.0668937 (W 0.0662683) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.286171 ± 0.00231561 (W 0.000525826) | 0.361808 ± 0.00439704 (W 0.00201035) | 0.2999 ± 0.00308122 (W 0.00284921) | 🔵 colmat 1.26× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.32573 ± 0.000980143 (W 0.00220761) | 0.394197 ± 0.00294158 (W 0.00145425) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.49324 ± 0.225132 (W 0.00856528) | 7.97173 ± 0.198923 (W 0.0124536) | 6.58362 ± 0.114643 (W 0.019614) | 🔵 colmat 1.23× faster than `faer` | · | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.07202 ± 0.0455113 (W 0.0351009) | 8.51005 ± 0.0203388 (W 0.0191273) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.65575 ± 0.00972122 (W 0.00921659) | 7.73226 ± 0.414118 (W 0.594189) | 12.0799 ± 0.0177958 (W 0.0216198) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.22024 ± 0.0143682 (W 0.0175363) | 7.92305 ± 0.319213 (W 1.07785) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.136375 ± 0.000406325 (W 0.00182556) | 0.184955 ± 0.0182451 (W 0.0287928) | 0.129016 ± 0.000284881 (W 0.00147662) | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.67 of the difference) | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.164394 ± 0.000445743 (W 0.000642838) | 0.228452 ± 0.0084604 (W 0.0238287) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.495544 ± 0.00271767 (W 0.00244327) | 1.09231 ± 0.00484222 (W 0.00139056) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.530104 ± 0.000920994 (W 0.00249011) | 1.09701 ± 0.00156873 (W 0.0013966) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.4703 ± 0.0439792 (W 0.020794) | 20.5374 ± 0.270084 (W 0.0304132) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 19.241 ± 0.0135015 (W 0.0207476) | 21.1999 ± 2.85841 (W 0.0445963) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 21.2969 ± 0.242216 (W 0.0443247) | 41.0536 ± 0.204343 (W 0.0523095) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.2728 ± 0.244372 (W 0.0365797) | 39.6603 ± 0.206101 (W 0.156105) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.433736 ± 0.00455297 (W 0.00172509) | 1.51934 ± 0.00463613 (W 0.00756148) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.452456 ± 0.00147648 (W 0.00134162) | 1.46578 ± 0.0222092 (W 0.01161) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.630941 ± 0.00998767 (W 0.00251486) | 0.922331 ± 0.00249193 (W 0.00176399) | 0.834153 ± 0.0144816 (W 0.00540476) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 14.7607 ± 5.0353 (W 0.0165531) | 19.5437 ± 0.362654 (W 0.0241116) | 34.5883 ± 0.274087 (W 0.176829) | · | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.49767 ± 0.0390996 (W 0.0140409) | 9.65585 ± 0.128472 (W 0.0111318) | 47.5751 ± 0.707368 (W 0.127158) | · | 🔵 colmat 5.01× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.32614 ± 0.000341585 (W 0.00198814) | 0.360539 ± 0.000728536 (W 0.00125093) | 1.2347 ± 0.0106021 (W 0.00254248) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.79× faster than `lapack-aocl` |  |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.888222 ± 0.00603137 (W 0.00398279) | 1.18175 ± 0.00814414 (W 0.00386681) | 1.53206 ± 0.0112097 (W 0.00505206) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.27861 ± 0.00416952 (W 0.00302509) | 1.60542 ± 0.0155034 (W 0.0178392) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 28.5503 ± 0.181531 (W 0.0270824) | 32.8138 ± 0.211247 (W 0.042459) | 58.1911 ± 58.2053 (W 0.623325) | 🔵 colmat 1.15× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 36.6607 ± 0.131745 (W 0.241775) | 41.6664 ± 0.233226 (W 0.206449) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1038 ± 0.070998 (W 0.0205264) | 10.4425 ± 0.0649918 (W 0.0171625) | 49.0755 ± 1.0417 (W 0.135798) | · | 🔵 colmat 4.86× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.4902 ± 0.0566237 (W 0.0197658) | 10.7783 ± 0.0454639 (W 0.0230398) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.362189 ± 0.000699522 (W 0.00156131) | 0.406177 ± 0.00109722 (W 0.00104774) | 1.34314 ± 0.00673224 (W 0.00227234) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.395518 ± 0.000968086 (W 0.00176718) | 0.445696 ± 0.000586325 (W 0.00185189) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.92805 ± 0.00370455 (W 0.00910381) | 1.40726 ± 0.000585577 (W 0.00218084) | 1.15816 ± 0.00807421 (W 0.00619125) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.919281 ± 0.00229968 (W 0.00298145) | 1.41619 ± 0.00288968 (W 0.00298779) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 20.3708 ± 0.4395 (W 0.0234643) | 30.3392 ± 0.197687 (W 0.0379093) | 44.1486 ± 1.30703 (W 0.0651724) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 20.6147 ± 0.114306 (W 0.0361712) | 30.3363 ± 0.0732325 (W 0.0260208) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 28.961 ± 0.0503048 (W 0.0596523) | 39.203 ± 2.69376 (W 0.0632811) | 121.337 ± 3.22485 (W 3.87108) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 28.8417 ± 0.0806019 (W 0.0305087) | 39.2573 ± 0.144293 (W 0.0527597) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.97152 ± 0.00211055 (W 0.00186449) | 1.46172 ± 0.00678468 (W 0.0042294) | 2.38041 ± 0.0358701 (W 0.0078214) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.974129 ± 0.00179071 (W 0.00276904) | 1.46232 ± 0.00353278 (W 0.00306679) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.39375 ± 0.00383686 (W 0.0041504) | 2.02321 ± 0.00277899 (W 0.00753995) | 2.39196 ± 0.0154772 (W 0.00680801) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.40223 ± 0.00359487 (W 0.00396302) | 2.04155 ± 0.00673482 (W 0.00487324) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 37.6623 ± 0.0871933 (W 0.0292605) | 47.485 ± 0.192881 (W 0.0588255) | 87.9202 ± 0.276475 (W 0.115325) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 37.8198 ± 0.0646851 (W 0.0336737) | 47.9723 ± 0.128976 (W 0.0648852) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 46.257 ± 0.152188 (W 0.0342231) | 56.7884 ± 0.261569 (W 0.0690534) | 237.126 ± 2.56725 (W 3.6592) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 5.13× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 46.5298 ± 0.0430379 (W 0.123) | 57.0563 ± 0.119863 (W 0.0600492) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.48271 ± 0.0132072 (W 0.00498384) | 2.11629 ± 0.00346308 (W 0.00387811) | 4.99959 ± 0.0872436 (W 0.00740915) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.48911 ± 0.0111005 (W 0.00284737) | 2.12564 ± 0.00880504 (W 0.00236597) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.289541 ± 0.0191957 (W 0.00113016) | 0.263142 ± 0.00938072 (W 0.00185412) | 0.428666 ± 0.006704 (W 0.00875927) | · | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.271461 ± 0.00846637 (W 0.00176491) | 0.283691 ± 0.0123662 (W 0.000641024) | 0.62576 ± 0.0029293 (W 0.00526573) | · | 🔵 colmat 2.31× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 15.0551 ± 0.22695 (W 0.0113716) | 15.2214 ± 2.62154 (W 0.0657452) | 15.7763 ± 3.07551 (W 0.032557) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.4439 ± 4.51537 (W 0.737289) | 15.0479 ± 0.179901 (W 0.0147099) | 25.937 ± 2.32193 (W 0.0662742) | 🔴 colmat 1.62× slower than `faer` (marginal: spread 0.88 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.138755 ± 0.00226386 (W 0.00170574) | 0.516764 ± 0.00734879 (W 0.00587582) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.159795 ± 0.000750489 (W 0.00138156) | 0.196003 ± 0.00197674 (W 0.00342746) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.06075 ± 0.0215791 (W 0.0186078) | 15.6074 ± 0.188039 (W 0.0596324) | - | 🔵 colmat 7.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.85743 ± 0.00506181 (W 0.0613808) | 4.87636 ± 0.0728019 (W 0.0341055) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.00269 ± 0.0131767 (W 0.00689823) | 23.4791 ± 0.70209 (W 5.23832) | - | 🔵 colmat 23.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.38566 ± 0.0287438 (W 0.103474) | 7.57908 ± 8.25702 (W 0.228255) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051178 ± 0.000477214 (W 0.000382546) | 0.64182 ± 0.0142215 (W 0.248438) | - | 🔵 colmat 12.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.127496 ± 0.000820731 (W 0.00148134) | 0.211213 ± 0.0101258 (W 0.00765589) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.253472 ± 0.00195409 (W 0.00239531) | 0.598711 ± 0.00851263 (W 0.00262116) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.275411 ± 0.00286323 (W 0.00183526) | 0.341449 ± 0.00325995 (W 0.0036766) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.15087 ± 0.0400338 (W 0.0271176) | 18.7068 ± 0.0875638 (W 0.0397789) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.94385 ± 0.0545548 (W 0.0813885) | 8.18292 ± 0.0309966 (W 0.00777013) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.43937 ± 0.00741584 (W 0.00564162) | 6.17851 ± 0.0820875 (W 0.00722959) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.17572 ± 0.0747339 (W 0.305828) | 24.9348 ± 41.3845 (W 0.167186) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.166225 ± 0.00224581 (W 0.00105896) | 0.302021 ± 0.000471933 (W 0.00170641) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.340989 ± 0.00175123 (W 0.00129369) | 0.691628 ± 0.00753059 (W 0.00230792) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.301261 ± 0.000412893 (W 0.00148868) | 1.41081 ± 0.0160722 (W 0.0309047) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.37858 ± 0.015557 (W 0.0231887) | 33.3517 ± 0.0150277 (W 0.121299) | - | 🔵 colmat 7.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.20389 ± 0.0706991 (W 0.0193674) | 4.36265 ± 0.261006 (W 0.0237201) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.376818 ± 0.00130539 (W 0.00341738) | 0.427856 ± 0.00296698 (W 0.00333352) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.361689 ± 0.00180001 (W 0.00250157) | 1.48122 ± 0.0326717 (W 0.0188425) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.453185 ± 0.00145128 (W 0.00162221) | 0.614271 ± 0.0089298 (W 0.0156238) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.44325 ± 0.0628071 (W 0.0274849) | 35.0403 ± 0.17987 (W 0.123302) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.60488 ± 0.117033 (W 0.0195601) | 11.4147 ± 0.0688008 (W 0.0786568) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.07114 ± 0.685527 (W 0.0148145) | 4.56334 ± 0.086034 (W 0.0224759) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.56248 ± 0.0659356 (W 0.185014) | 8.24718 ± 1.10976 (W 0.0309567) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.386618 ± 0.00201085 (W 0.00259777) | 0.442096 ± 0.0025463 (W 0.00410909) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.230822 ± 0.00161805 (W 0.00279477) | 0.31147 ± 0.00542172 (W 0.00205878) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.452065 ± 0.000818688 (W 0.00329654) | 0.820814 ± 0.001341 (W 0.00540841) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.454426 ± 0.00230628 (W 0.00579893) | 0.820294 ± 0.00487976 (W 0.00421364) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.89394 ± 0.32201 (W 0.0353662) | 13.3874 ± 0.0141287 (W 0.0217531) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.90106 ± 0.0108497 (W 0.0177697) | 13.3851 ± 0.0151652 (W 0.0151206) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.76785 ± 0.0273476 (W 0.00767483) | 11.2754 ± 0.0346035 (W 0.0159709) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.74339 ± 0.0451391 (W 0.00985082) | 11.2249 ± 0.0486452 (W 0.0202544) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.418527 ± 0.00392069 (W 0.00156528) | 0.801525 ± 0.000825577 (W 0.00292821) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.415996 ± 0.001465 (W 0.00132184) | 0.801554 ± 0.00205583 (W 0.00417766) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.640439 ± 0.000846452 (W 0.00454629) | 0.967759 ± 0.00247278 (W 0.0046727) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.6435 ± 0.00204126 (W 0.0021512) | 0.977949 ± 0.00159211 (W 0.00264515) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.9116 ± 0.0853281 (W 0.0220204) | 16.3976 ± 0.0402249 (W 0.0310954) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.0002 ± 0.0364505 (W 0.0395037) | 16.3931 ± 0.0203977 (W 0.0384864) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.81329 ± 0.0715546 (W 0.0140951) | 14.4118 ± 0.0270899 (W 0.0276711) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.94625 ± 0.0780154 (W 0.011047) | 14.378 ± 0.11305 (W 0.0422044) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.61851 ± 0.00149744 (W 0.00119759) | 0.967459 ± 0.00375752 (W 0.00476059) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.62193 ± 0.00384721 (W 0.00257734) | 0.970789 ± 0.00158017 (W 0.0062559) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.048019 ± 0.00123686 (W 0.00151221) | 0.044149 ± 0.00032187 (W 0.00112521) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.047548 ± 0.000215933 (W 0.00166351) | 0.043869 ± 0.000799748 (W 0.000543076) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.6853 ± 0.00520398 (W 0.00668145) | 1.67712 ± 0.00413621 (W 0.00550404) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.69245 ± 0.00763551 (W 0.00532714) | 1.66993 ± 0.00434548 (W 0.00807106) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085377 ± 0.000352184 (W 0.000870043) | 0.155845 ± 0.000987269 (W 0.001318) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094367 ± 0.000671218 (W 0.000596699) | 0.162164 ± 0.0024815 (W 0.00191654) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38455 ± 0.00603609 (W 0.00276057) | 2.52522 ± 0.00427464 (W 0.00851334) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.5319 ± 0.0089619 (W 0.00404919) | 2.66445 ± 0.00618137 (W 0.00963265) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02739 ± 0.00231635 (W 0.0036908) | 1.50116 ± 0.0857366 (W 0.157521) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.15597 ± 0.00836517 (W 0.00157046) | 1.79888 ± 0.0438207 (W 0.11003) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050169 ± 0.000185581 (W 0.000353388) | 0.075708 ± 0.000816415 (W 0.0118646) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.056958 ± 0.000331713 (W 0.00024825) | 0.083208 ± 0.00791961 (W 0.00943211) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.198183 ± 0.00781002 (W 0.00207748) | 0.31803 ± 0.00519115 (W 0.00111642) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.209763 ± 0.00273965 (W 0.00385965) | 0.2997 ± 0.0014187 (W 0.00172946) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 4.90754 ± 0.0346889 (W 0.0287557) | 6.17957 ± 0.081297 (W 0.00902276) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.66043 ± 0.0384935 (W 0.0146615) | 5.91881 ± 0.201395 (W 0.00695601) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.26802 ± 0.0455202 (W 0.00945701) | 12.0906 ± 0.0974131 (W 0.0793569) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.93694 ± 0.0165487 (W 0.00417191) | 11.7596 ± 0.235732 (W 0.0253125) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.276121 ± 0.000314611 (W 0.00148645) | 0.540543 ± 0.00464212 (W 0.00373563) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.275271 ± 0.00140488 (W 0.00127528) | 0.532833 ± 0.016061 (W 0.00823343) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.249411 ± 0.000285116 (W 0.000757559) | 0.480613 ± 0.0020076 (W 0.00241699) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.88637 ± 0.0165975 (W 0.00578485) | 6.59539 ± 0.0325748 (W 0.0132044) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.01157 ± 0.00680889 (W 0.00890764) | 2.1915 ± 0.00976629 (W 0.00925259) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.101167 ± 4.3589e-05 (W 0.000723209) | 0.135185 ± 0.000873911 (W 0.00115788) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.30233 ± 0.000657292 (W 0.00165761) | 0.532313 ± 0.00338365 (W 0.0026901) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.385338 ± 0.00145697 (W 0.00111702) | 0.573521 ± 0.00320446 (W 0.0121988) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.98626 ± 0.00325269 (W 0.0125652) | 8.6203 ± 0.0744615 (W 0.0129592) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.44675 ± 0.10406 (W 0.0258586) | 9.14346 ± 0.0882828 (W 0.0232827) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.14695 ± 0.0117622 (W 0.0301097) | 2.31671 ± 0.0121424 (W 0.00861416) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.29363 ± 0.0144297 (W 0.00617832) | 2.53555 ± 0.0123762 (W 0.00784951) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.110626 ± 0.000537764 (W 0.000295327) | 0.149026 ± 0.000889931 (W 0.00148163) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.160845 ± 0.00151771 (W 0.00344843) | 0.161444 ± 0.00121915 (W 0.00117) | - | · | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.420307 ± 0.00198484 (W 0.001436) | 0.795732 ± 0.000282353 (W 0.00307565) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.419237 ± 0.000197689 (W 0.00167863) | 0.798403 ± 0.00152755 (W 0.00292793) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.7341 ± 0.0198653 (W 0.0100261) | 11.3875 ± 0.0259314 (W 0.0317062) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.72348 ± 0.0123354 (W 0.00449757) | 11.308 ± 0.0590132 (W 0.0214594) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.81101 ± 0.041044 (W 0.0120326) | 13.4256 ± 0.0307535 (W 0.016637) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.84901 ± 0.0251206 (W 0.0140543) | 13.4177 ± 0.0027575 (W 0.0342782) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.451765 ± 0.00364083 (W 0.00242764) | 0.824804 ± 0.0045465 (W 0.00324829) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.450115 ± 0.00264417 (W 0.00380991) | 0.821884 ± 0.00193466 (W 0.00236067) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.6149 ± 0.00224921 (W 0.00268362) | 0.975119 ± 0.00176136 (W 0.00316011) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.61746 ± 0.00360256 (W 0.00147407) | 0.980399 ± 0.00410338 (W 0.00350665) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.8444 ± 0.0718584 (W 0.0113098) | 14.5551 ± 0.116177 (W 0.0453258) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.96292 ± 0.0689167 (W 0.00783347) | 14.4314 ± 0.0610599 (W 0.0449121) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.8841 ± 0.0539871 (W 0.0179897) | 16.3933 ± 0.0189098 (W 0.04404) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.0005 ± 0.0407598 (W 0.0132034) | 16.3929 ± 0.0354578 (W 0.035608) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.642169 ± 0.00178888 (W 0.00360812) | 0.966119 ± 0.00342667 (W 0.00191759) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.643889 ± 0.00111821 (W 0.00366194) | 0.977438 ± 0.0049968 (W 0.00348904) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.052898 ± 0.000577391 (W 0.000492269) | 0.050238 ± 0.000558149 (W 0.000499226) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.053058 ± 0.000468039 (W 0.000248697) | 0.050088 ± 0.000460066 (W 0.000256623) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.02024 ± 0.0667768 (W 0.0063233) | 1.93141 ± 0.016426 (W 0.00376515) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.98787 ± 0.0216618 (W 0.0049923) | 1.96829 ± 0.0180571 (W 0.0059726) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.288571 ± 0.000534051 (W 0.000940415) | 0.594661 ± 0.000429543 (W 0.00339246) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31642 ± 0.000438634 (W 0.00107786) | 0.31651 ± 0.00115935 (W 0.00288395) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.0362 ± 0.0167928 (W 0.0152535) | 21.856 ± 0.169428 (W 0.0940525) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.0109 ± 0.0854994 (W 0.0104477) | 8.91126 ± 0.0119445 (W 0.0289701) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68958 ± 0.0217681 (W 0.0131114) | 38.3126 ± 6.76733 (W 6.7056) | - | 🔵 colmat 14.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.46613 ± 0.0138422 (W 0.0465967) | 10.5426 ± 0.625792 (W 0.602045) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115666 ± 0.00133452 (W 0.00163913) | 1.18449 ± 0.280268 (W 0.272879) | - | 🔵 colmat 10.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.187694 ± 0.000406735 (W 0.00192241) | 0.29629 ± 0.0234029 (W 0.0118241) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.413647 ± 0.00176834 (W 0.00154076) | 0.876472 ± 0.00285635 (W 0.00794131) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.443956 ± 0.00254752 (W 0.00323889) | 0.667889 ± 0.00335743 (W 0.00410272) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0896 ± 0.00701283 (W 0.0262821) | 32.8878 ± 0.0396843 (W 0.0294988) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.0842 ± 0.124805 (W 0.0429659) | 17.8174 ± 0.0145715 (W 0.0333602) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.19069 ± 0.0026227 (W 0.0110866) | 11.5713 ± 0.0436348 (W 0.0326614) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.7479 ± 0.0910574 (W 0.0277566) | 34.1674 ± 2.15949 (W 0.247663) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.254412 ± 0.00168257 (W 0.00172719) | 0.570761 ± 0.000976234 (W 0.00118582) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.415577 ± 0.00173682 (W 0.00276889) | 0.966509 ± 0.0151421 (W 0.00346295) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.473985 ± 0.000524815 (W 0.00147725) | 2.08316 ± 0.0487453 (W 0.0654724) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 10.2265 ± 0.0189811 (W 0.0336422) | 46.9003 ± 0.109276 (W 0.194628) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.54171 ± 0.283301 (W 0.0303727) | 8.08577 ± 0.0951367 (W 0.0312052) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.431417 ± 0.00162411 (W 0.00142406) | 0.450925 ± 0.00159708 (W 0.00289854) | - | · | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.62725 ± 0.00245995 (W 0.00250859) | 2.1945 ± 0.0287014 (W 0.0432315) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.834993 ± 0.00182201 (W 0.00350372) | 1.19103 ± 0.00412238 (W 0.0342783) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.4875 ± 0.025377 (W 0.0576674) | 54.0972 ± 0.58351 (W 0.166608) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 21.4791 ± 0.00989225 (W 0.0289721) | 25.2751 ± 1.97232 (W 0.0380994) | - | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 8.01925 ± 0.157062 (W 0.0160584) | 8.27773 ± 0.0660725 (W 0.0192103) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.60992 ± 0.0353688 (W 0.0635225) | 11.9776 ± 0.197035 (W 0.0141541) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.455645 ± 0.00245807 (W 0.0042739) | 0.479255 ± 0.00187953 (W 0.00345622) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.331009 ± 0.0032177 (W 0.00129126) | 0.447466 ± 0.0230537 (W 0.0023363) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.671888 ± 0.000961348 (W 0.00556844) | 1.15535 ± 0.00428475 (W 0.00411759) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.670809 ± 0.00432487 (W 0.00391345) | 1.15142 ± 0.00490677 (W 0.00339516) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 17.0776 ± 0.0212043 (W 0.0149855) | 24.2502 ± 0.0334712 (W 0.0362568) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 17.0843 ± 0.0459832 (W 0.0120733) | 24.2043 ± 0.0475581 (W 0.0315567) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 13.1293 ± 0.0116154 (W 0.0156861) | 20.1938 ± 0.0581128 (W 0.0189746) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.1241 ± 0.00508675 (W 0.0163316) | 20.1961 ± 0.0547929 (W 0.0276657) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.6281 ± 0.0022303 (W 0.0022515) | 1.09447 ± 0.00308088 (W 0.00344681) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.62887 ± 0.000870019 (W 0.0015614) | 1.0954 ± 0.00466018 (W 0.00326959) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.977609 ± 0.00164518 (W 0.00767599) | 1.41394 ± 0.00243853 (W 0.0071482) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.981169 ± 0.00316583 (W 0.00443434) | 1.42155 ± 0.000878882 (W 0.00463416) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 25.7272 ± 0.0218578 (W 0.0140033) | 32.9184 ± 0.116972 (W 0.0502839) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.7827 ± 0.019335 (W 0.02217) | 33.0009 ± 0.0302788 (W 0.0683085) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.9802 ± 0.0762895 (W 0.0273839) | 29.0128 ± 0.114177 (W 0.0303115) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 22.0209 ± 0.00695251 (W 0.0205516) | 29.1246 ± 0.0162338 (W 0.0560479) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.94761 ± 0.00104518 (W 0.0035958) | 1.40335 ± 0.00302464 (W 0.00505486) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.952149 ± 0.00190741 (W 0.00273054) | 1.41492 ± 0.00502444 (W 0.00625843) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.134986 ± 0.0012105 (W 0.00205194) | 0.126076 ± 0.00162133 (W 0.000918515) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133685 ± 0.00183656 (W 0.0017828) | 0.126666 ± 0.00177542 (W 0.00105328) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.2821 ± 0.00549564 (W 0.00913894) | 6.18101 ± 0.0121239 (W 0.00439099) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.27792 ± 0.0120107 (W 0.0151509) | 6.17802 ± 0.0258099 (W 0.0131474) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.223043 ± 0.00118095 (W 0.00115837) | 0.243512 ± 0.000941701 (W 0.0014762) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.241323 ± 0.000694853 (W 0.00137937) | 0.261091 ± 0.0015308 (W 0.00146744) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.10688 ± 0.0120061 (W 0.00758935) | 4.61658 ± 0.0155885 (W 0.00797543) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.33875 ± 0.00658745 (W 0.00548085) | 4.8109 ± 0.00548218 (W 0.00638474) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66563 ± 0.00341705 (W 0.00289782) | 3.3661 ± 0.212255 (W 0.248933) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.92015 ± 0.00432157 (W 0.00931518) | 3.68399 ± 0.104292 (W 0.233954) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.094467 ± 0.000168028 (W 0.000211021) | 0.138036 ± 0.015148 (W 0.0234669) | - | 🔵 colmat 1.46× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.108277 ± 0.00068593 (W 0.000307113) | 0.164374 ± 0.00718575 (W 0.022385) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.339169 ± 0.00205107 (W 0.00128173) | 0.604041 ± 0.00264402 (W 0.00217156) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.365318 ± 0.000173312 (W 0.00160144) | 0.609771 ± 0.000944934 (W 0.00221601) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.5753 ± 0.0768274 (W 0.0134602) | 11.6938 ± 0.0334138 (W 0.0124414) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.5356 ± 0.0195412 (W 0.0119132) | 11.6134 ± 0.0396727 (W 0.0198668) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.0621 ± 0.128372 (W 0.00898585) | 23.8381 ± 0.150941 (W 0.0630411) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.2909 ± 0.0315614 (W 0.00820312) | 22.6362 ± 0.0479287 (W 0.0261981) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.328139 ± 0.00317271 (W 0.00229313) | 0.804274 ± 0.00376086 (W 0.00237114) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.331479 ± 0.00130123 (W 0.00184157) | 0.800864 ± 0.0230603 (W 0.00384859) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to these shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.424056 ± 0.000775263 (W 0.00154836) | 0.762986 ± 0.0027205 (W 0.00322583) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.76446 ± 0.0734968 (W 0.0127078) | 13.4712 ± 0.00786497 (W 0.0207911) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.53292 ± 0.000871184 (W 0.00421926) | 5.70561 ± 0.0479908 (W 0.00757654) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.215103 ± 0.00106165 (W 0.000867641) | 0.250142 ± 0.00257659 (W 0.00140666) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.567982 ± 0.00441083 (W 0.00229644) | 0.902412 ± 0.00203575 (W 0.00272008) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.763316 ± 0.00597304 (W 0.002908) | 1.13881 ± 0.0255994 (W 0.0289464) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.4938 ± 0.0127021 (W 0.0206485) | 20.1602 ± 0.0428915 (W 0.0155774) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.598 ± 0.0261002 (W 0.057003) | 24.0738 ± 1.80881 (W 0.115044) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.78476 ± 0.0441271 (W 0.0051021) | 6.09981 ± 0.0359391 (W 0.00701985) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 5.99574 ± 0.00850968 (W 0.00725939) | 6.32304 ± 0.0213784 (W 0.0105257) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.233842 ± 0.000562895 (W 0.000926067) | 0.280441 ± 0.00131607 (W 0.00118209) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.250712 ± 0.00101096 (W 0.00101032) | 0.301261 ± 0.0016596 (W 0.00117647) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.6299 ± 0.000652253 (W 0.00217961) | 1.09872 ± 0.00250673 (W 0.0058692) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.63226 ± 0.000646323 (W 0.00208266) | 1.09853 ± 0.00287347 (W 0.00171431) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.0966 ± 0.0259382 (W 0.0141538) | 20.2343 ± 0.117913 (W 0.0404958) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.1055 ± 0.00443848 (W 0.0129536) | 20.2172 ± 0.0268918 (W 0.0289559) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 17.0652 ± 0.0476738 (W 0.0223093) | 24.2228 ± 0.0406202 (W 0.0364598) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 17.078 ± 0.0290182 (W 0.0228231) | 24.2707 ± 0.080906 (W 0.0315996) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.673509 ± 0.00310297 (W 0.00473894) | 1.13748 ± 0.00690684 (W 0.00532119) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.675678 ± 0.00396238 (W 0.00264645) | 1.14058 ± 0.00239607 (W 0.00977676) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.93744 ± 0.00196456 (W 0.00263442) | 1.40019 ± 0.00167964 (W 0.00425628) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.9409 ± 0.00263223 (W 0.00195502) | 1.40559 ± 0.00864009 (W 0.00697402) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.728 ± 0.0443073 (W 0.00842978) | 28.862 ± 0.029058 (W 0.0329869) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.7406 ± 0.00636285 (W 0.0154209) | 28.9163 ± 0.0531242 (W 0.0722937) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 25.9066 ± 0.0377943 (W 0.0166112) | 33.0862 ± 0.0407659 (W 0.0357865) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.0139 ± 0.0341658 (W 0.030953) | 33.2318 ± 0.0559074 (W 0.0688298) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.997308 ± 0.0052823 (W 0.00439334) | 1.4275 ± 0.00127961 (W 0.00432114) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00383 ± 0.00174192 (W 0.00494308) | 1.43997 ± 0.00141074 (W 0.00526636) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to these shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.155235 ± 0.0049621 (W 0.00132273) | 0.150125 ± 0.000402616 (W 0.000592196) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.152895 ± 0.00061492 (W 0.00102458) | 0.150716 ± 0.00122262 (W 0.000698976) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 7.28524 ± 0.0311859 (W 0.0230517) | 8.81185 ± 1.26385 (W 0.125307) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.19535 ± 0.115744 (W 0.024275) | 7.23705 ± 1.40499 (W 0.025678) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to these shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `aed2f0749989b6dea3bbf54b761d1c0f923e620a3e8640bdf2fce17328a11182`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-aocl-t4-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T041911Z-p276.2-small-aocl-t4-a/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 21 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2929531.103 kHz, median 2968771.5 kHz; max 48.875 °C; observer `8-15`; min_freq_khz 2850000 (15 cell(s), 3453 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (208 sample(s) across 11 cell(s); recorded; run kept).**
</details>

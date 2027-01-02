# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:13:06.635738Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.33%, worst 76.62% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 54 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.92%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00093 ± 4.04145e-05 (W 3.97492e-05) | 0.00239 ± 3.78594e-05 (W 0.000110318) | 0.00089 ± 5.7735e-06 (W 3.04959e-05) | 🔵 colmat 2.57× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00176 ± 4.16333e-05 (W 2.19089e-05) | 0.00467 ± 0.000100167 (W 9.68514e-05) | 0.00307 ± 6.55744e-05 (W 8.32658e-05) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00391 ± 4.72582e-05 (W 0.000109864) | 0.00884 ± 2.58908e-05 (W 0.000183074) | 0.00493 ± 2.5697e-05 (W 0.000160562) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00729 ± 5.85947e-05 (W 6.0789e-05) | 0.040439 ± 0.0162485 (W 0.0147491) | 0.00884 ± 0.000204076 (W 0.000191983) | 🔵 colmat 5.55× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021059 ± 6.08276e-05 (W 2.70037e-05) | 0.107997 ± 0.0228715 (W 0.0265461) | 0.02159 ± 6.82422e-05 (W 0.000178503) | 🔵 colmat 5.13× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051779 ± 0.00026831 (W 0.00016055) | 0.148935 ± 0.00268201 (W 0.0270327) | 0.054498 ± 0.00300234 (W 0.000357533) | 🔵 colmat 2.88× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.160345 ± 0.000721965 (W 0.00109436) | 0.242072 ± 0.000333947 (W 0.0059771) | 0.161125 ± 0.00247297 (W 0.000200998) | 🔵 colmat 1.51× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.417216 ± 0.00197093 (W 0.00291913) | 0.475925 ± 0.0112905 (W 0.0100577) | 0.653929 ± 0.00932641 (W 0.00725872) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.34092 ± 0.00673452 (W 0.00497978) | 1.3485 ± 0.00410157 (W 0.00892466) | 1.34229 ± 0.0282514 (W 0.00248583) | · | · |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068438 ± 0.000717101 (W 0.000309952) | 0.189614 ± 0.000554256 (W 0.000717405) | 0.072557 ± 0.00530011 (W 0.000834984) | 🔵 colmat 2.77× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.137336 ± 3.46458e-05 (W 0.0223278) | 0.141666 ± 0.00011547 (W 0.00142045) | 0.139916 ± 0.00112046 (W 0.00966448) | · | · |  |
| `gemm/4096x64x64/b1` | 0.049968 ± 0.000546745 (W 0.000202352) | 0.091987 ± 0.000568929 (W 0.00536031) | 0.051018 ± 0.000203397 (W 9.66556e-05) | 🔵 colmat 1.84× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052628 ± 0.000215516 (W 7.76357e-05) | 0.075708 ± 0.00055216 (W 0.000380856) | 0.064028 ± 0.000988551 (W 0.000510167) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00094 ± 1.1547e-05 (W 1.92354e-05) | 0.00229 ± 4.50925e-05 (W 0.000116919) | 0.00089 ± 0 (W 3.28634e-05) | 🔵 colmat 2.44× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.66 of the difference) | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00178 ± 1.73205e-05 (W 3.27109e-05) | 0.00487 ± 0.0002004 (W 0.000193327) | 0.00314 ± 6.37207e-05 (W 6.77732e-05) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00349 ± 2.64575e-05 (W 4.43847e-05) | 0.00966 ± 2.64575e-05 (W 0.000162099) | 0.00485 ± 9.07377e-05 (W 8.75169e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00796 ± 4.16333e-05 (W 3.99162e-05) | 0.068827 ± 0.0162841 (W 0.0158412) | 0.00893 ± 4.04145e-05 (W 5.09823e-05) | 🔵 colmat 8.65× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022599 ± 7.93725e-05 (W 3.09225e-05) | 0.119376 ± 0.0254571 (W 0.0211209) | 0.021669 ± 8.77895e-05 (W 9.30715e-05) | 🔵 colmat 5.28× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051488 ± 0.000361387 (W 0.000142173) | 0.150275 ± 0.00960828 (W 0.0285552) | 0.052489 ± 0.00175125 (W 0.00020362) | 🔵 colmat 2.92× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.168815 ± 0.000711822 (W 0.000838081) | 0.241023 ± 0.0037551 (W 0.00284119) | 0.165375 ± 0.00541742 (W 0.00108526) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.416337 ± 0.00312591 (W 0.00384053) | 0.472205 ± 0.00401882 (W 0.00966916) | 0.663139 ± 0.0147748 (W 0.0127658) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.33932 ± 0.000956609 (W 0.00762461) | 1.3397 ± 0.00161147 (W 0.00640365) | 1.32246 ± 0.136859 (W 0.00353032) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052449 ± 0.000252151 (W 0.000212813) | 0.736627 ± 0.0162072 (W 0.00898647) | 0.055298 ± 0.00153613 (W 0.000273796) | 🔵 colmat 14.04× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` (marginal: spread 0.97 of the difference) |  |
| `gemm/4096x16x240/b1` | 0.138026 ± 0.0006205 (W 0.00552278) | 0.166785 ± 0.0134314 (W 0.0012529) | 0.151546 ± 0.0126115 (W 0.0171387) | 🔵 colmat 1.21× faster than `faer` (marginal: spread 0.84 of the difference) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052389 ± 0.00016784 (W 0.000247152) | 0.075707 ± 0.000395517 (W 0.000314981) | 0.063238 ± 0.000410163 (W 0.000881039) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050719 ± 0.00088035 (W 0.000144915) | 0.096197 ± 0.00172782 (W 0.00232221) | 0.050979 ± 0.000563747 (W 8.24093e-05) | 🔵 colmat 1.90× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 5.2915e-05 (W 2.77705e-05) | 0.00328 ± 2.08167e-05 (W 2.54008e-05) | 0.0026 ± 2e-05 (W 0.0001) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0044 ± 4.72582e-05 (W 0.000103239) | 0.010449 ± 4.0501e-05 (W 0.000100853) | 0.00568 ± 2.25167e-05 (W 0.000109687) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01099 ± 4.04145e-05 (W 3.45876e-05) | 0.01505 ± 7.59627e-05 (W 0.000201292) | 0.01256 ± 4.16333e-05 (W 0.000114736) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025029 ± 7.81025e-05 (W 4.75626e-05) | 0.060988 ± 0.00283842 (W 0.00788827) | 0.028649 ± 9.11062e-05 (W 8.228e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078418 ± 0.000470298 (W 0.000115703) | 0.115317 ± 0.00158432 (W 0.00219387) | 0.085468 ± 0.000351767 (W 0.000846327) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.188274 ± 0.000613922 (W 0.00110444) | 0.216684 ± 0.00388984 (W 0.00406709) | 0.255682 ± 0.00047648 (W 0.000922778) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.62785 ± 0.00217401 (W 0.0029319) | 0.63085 ± 0.00349326 (W 0.00217794) | 0.674498 ± 0.00416422 (W 0.00114297) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49814 ± 0.00253008 (W 0.0017856) | 1.4959 ± 0.00146043 (W 0.00349359) | 1.96343 ± 0.000805258 (W 0.00484044) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01563 ± 0.00358903 (W 0.00849047) | 5.03043 ± 0.00211646 (W 0.00673573) | 6.50751 ± 0.0418006 (W 0.00735439) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.220193 ± 0.00259704 (W 0.00116332) | 0.288921 ± 0.000176163 (W 0.00122178) | 0.248152 ± 0.00847625 (W 0.0010037) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.31364 ± 0.000333067 (W 0.00454015) | 0.28914 ± 0.0192682 (W 0.00173912) | 0.32563 ± 0.00395177 (W 0.0173756) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188414 ± 0.000955667 (W 0.00116154) | 0.219923 ± 0.0126122 (W 0.0153687) | 0.199533 ± 0.00119469 (W 0.000785478) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194904 ± 0.00130828 (W 0.0012398) | 0.200514 ± 0.000732416 (W 0.00133075) | 0.241303 ± 0.000530754 (W 0.000967481) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0013 ± 3.78594e-05 (W 3.89513e-05) | 0.00329 ± 1.58219e-05 (W 2.66871e-05) | 0.00255 ± 7.81025e-05 (W 9.47629e-05) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00416 ± 4.3589e-05 (W 3.96005e-05) | 0.01055 ± 4.12351e-05 (W 0.000184101) | 0.00563 ± 8.73689e-05 (W 0.000113904) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011159 ± 4.07063e-05 (W 5.5148e-05) | 0.015 ± 2.66521e-05 (W 0.000125081) | 0.01256 ± 1e-05 (W 0.000110029) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024489 ± 0.000336066 (W 7.71635e-05) | 0.060178 ± 0.00102367 (W 0.00817187) | 0.028549 ± 6.62596e-05 (W 0.000122597) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.080608 ± 0.000287124 (W 0.000352958) | 0.114957 ± 0.00174018 (W 0.0025605) | 0.085447 ± 0.000165581 (W 0.000628398) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.195934 ± 0.00127501 (W 0.00168806) | 0.218643 ± 0.00410914 (W 0.00299158) | 0.255472 ± 0.00193001 (W 0.000954481) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.6302 ± 0.00110701 (W 0.00214126) | 0.63073 ± 0.00211473 (W 0.00384827) | 0.681559 ± 0.00510378 (W 0.00142241) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49304 ± 0.00206734 (W 0.00379518) | 1.4949 ± 0.000559404 (W 0.00294074) | 1.96825 ± 0.00499529 (W 0.00514903) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.01928 ± 0.00330946 (W 0.0100576) | 5.02113 ± 0.00399948 (W 0.0168334) | 6.52389 ± 0.0108239 (W 0.010536) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187714 ± 0.000548483 (W 0.00129112) | 1.58951 ± 0.0109169 (W 0.0136475) | 0.223393 ± 0.00822323 (W 0.00103555) | 🔵 colmat 8.47× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.31467 ± 0.0246409 (W 0.0249468) | 0.3253 ± 0.000851933 (W 0.00190603) | 0.335819 ± 0.00230994 (W 0.011788) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.195174 ± 0.000232881 (W 0.00104431) | 0.201733 ± 0.00108393 (W 0.00124488) | 0.242512 ± 0.00329979 (W 0.0013101) | · | 🔵 colmat 1.24× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188204 ± 0.000285623 (W 0.00116275) | 0.224133 ± 0.0129528 (W 0.0164526) | 0.199124 ± 0.000518588 (W 0.00168009) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.000629 ± 1.12694e-05 (W 2.58844e-05) | 0.00224 ± 0.000117898 (W 0.000291685) | 0.00235 ± 2.3094e-05 (W 5.36582e-05) | 🔵 colmat 3.56× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00173 ± 4e-05 (W 7.28093e-05) | 0.00315 ± 9.02053e-05 (W 0.000156748) | 0.002859 ± 6.03352e-05 (W 9.25754e-05) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00303 ± 0.000100167 (W 7.61262e-05) | 0.00507 ± 6.65833e-05 (W 8.47006e-05) | 0.00392 ± 0.000121655 (W 0.000738591) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00479 ± 4.52806e-05 (W 6.6251e-05) | 0.045118 ± 0.00172827 (W 0.00313912) | 0.005529 ± 1.51767e-05 (W 0.00012138) | 🔵 colmat 9.42× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011289 ± 2.0502e-05 (W 5.34154e-05) | 0.157775 ± 0.0408038 (W 0.0401001) | 0.01532 ± 5.7735e-06 (W 0.000149974) | 🔵 colmat 13.98× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.02522 ± 9.31504e-05 (W 7.89303e-05) | 0.154985 ± 0.059373 (W 0.0563202) | 0.025859 ± 4.6188e-05 (W 0.000163384) | 🔵 colmat 6.15× faster than `faer` (marginal: spread 0.92 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079627 ± 0.000243558 (W 0.000858204) | 0.279611 ± 0.0147896 (W 0.0253242) | 0.078937 ± 0.000868583 (W 0.000108196) | 🔵 colmat 3.51× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.197413 ± 0.000720819 (W 0.00156012) | 0.389028 ± 0.00837375 (W 0.0573801) | 0.257242 ± 0.01211 (W 0.0013422) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.685588 ± 0.00118568 (W 0.00237972) | 0.805244 ± 0.00175064 (W 0.00731744) | 0.62546 ± 0.0100981 (W 0.00254731) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036548 ± 0.000139608 (W 0.000253831) | 0.180154 ± 0.000185023 (W 0.00115953) | 0.054689 ± 0.000402654 (W 0.000157325) | 🔵 colmat 4.93× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.026419 ± 0.00130679 (W 0.000158114) | 0.054928 ± 0.00431915 (W 0.00355168) | 0.029699 ± 0.000385011 (W 0.000306545) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` (marginal: spread 0.76 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.024739 ± 0.000588133 (W 5.07169e-05) | 0.049318 ± 0.000887938 (W 0.00159943) | 0.025739 ± 6.05558e-05 (W 0.000115694) | 🔵 colmat 1.99× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027209 ± 0.00070812 (W 7.46324e-05) | 0.037969 ± 2e-05 (W 0.000174843) | 0.031299 ± 0.000320052 (W 0.000325315) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 2.30217e-05) | 0.00206 ± 0.000259294 (W 0.000182209) | 0.00234 ± 3.60555e-05 (W 6.74107e-05) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00141 ± 6.80686e-05 (W 4.03733e-05) | 0.0031 ± 2.64575e-05 (W 0.0001261) | 0.00297 ± 3.78594e-05 (W 0.00011887) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00231 ± 3.4641e-05 (W 2.16795e-05) | 0.00502 ± 5.7735e-05 (W 0.000138875) | 0.00386 ± 3.78594e-05 (W 0.000141598) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00412 ± 8.0829e-05 (W 4.75626e-05) | 0.045439 ± 0.0044967 (W 0.00503343) | 0.00551 ± 0.00013593 (W 0.000113751) | 🔵 colmat 11.03× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01142 ± 1.21244e-05 (W 7.37041e-05) | 0.156015 ± 0.041173 (W 0.0413612) | 0.01538 ± 1.52753e-05 (W 0.000127993) | 🔵 colmat 13.66× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026769 ± 2.12211e-05 (W 6.42651e-05) | 0.090967 ± 0.00236373 (W 0.0688004) | 0.025989 ± 0.000166233 (W 0.000147083) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.081827 ± 0.000141352 (W 0.000153712) | 0.205693 ± 0.0433109 (W 0.0527591) | 0.078608 ± 0.000124808 (W 9.94399e-05) | 🔵 colmat 2.51× faster than `faer` (marginal: spread 0.68 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.193744 ± 0.000780192 (W 0.00118544) | 0.381048 ± 0.0071708 (W 0.0478786) | 0.267611 ± 0.0168646 (W 0.00170787) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.685089 ± 0.00294624 (W 0.00339853) | 0.802405 ± 0.00239114 (W 0.00805331) | 0.6246 ± 0.0163481 (W 0.00165584) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045569 ± 0.000238384 (W 8.02515e-05) | 0.387078 ± 0.00749455 (W 0.00730344) | 0.065288 ± 0.000340196 (W 0.000284354) | 🔵 colmat 8.49× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.030789 ± 0.00106023 (W 0.000383888) | 0.047738 ± 0.000209572 (W 0.000588779) | 0.033979 ± 0.000423202 (W 0.000872055) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02826 ± 0.000623899 (W 0.000168077) | 0.037998 ± 0.000207172 (W 0.00133668) | 0.031549 ± 0.00065041 (W 0.000302952) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024379 ± 0.000247588 (W 6.77289e-05) | 0.049088 ± 0.000745274 (W 0.000955699) | 0.025629 ± 0.000214888 (W 9.14724e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 5.1316e-05 (W 1.64317e-05) | 0.00298 ± 0.000111072 (W 0.000167123) | 0.0025 ± 1.52753e-05 (W 8.04363e-05) | 🔵 colmat 2.40× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00272 ± 3.05505e-05 (W 2.30217e-05) | 0.00767 ± 3.05505e-05 (W 0.000117988) | 0.00374 ± 6.02771e-05 (W 0.000104642) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0059 ± 7e-05 (W 0.000104035) | 0.014699 ± 0.000149923 (W 0.000192887) | 0.00714 ± 6.50641e-05 (W 0.000197864) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0126 ± 0.000101392 (W 2.31149e-05) | 0.075378 ± 0.0169255 (W 0.0137809) | 0.01424 ± 0.000191051 (W 0.000109102) | 🔵 colmat 5.98× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039518 ± 0.000183567 (W 4.34546e-05) | 0.129546 ± 0.000898387 (W 0.0218534) | 0.040419 ± 0.000159478 (W 0.00013384) | 🔵 colmat 3.28× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.095767 ± 0.000536874 (W 0.000152742) | 0.168235 ± 0.00782666 (W 0.0207226) | 0.096217 ± 0.00158758 (W 0.000868497) | 🔵 colmat 1.76× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.30746 ± 0.00034356 (W 0.00107018) | 0.379948 ± 0.000782134 (W 0.00298949) | 0.31724 ± 0.00393708 (W 0.00166972) | 🔵 colmat 1.24× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.762255 ± 0.00376646 (W 0.0018781) | 0.785305 ± 0.00223608 (W 0.00646587) | 1.70139 ± 0.00829659 (W 0.01355) | · | 🔵 colmat 2.23× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50794 ± 0.00404766 (W 0.00813194) | 2.5083 ± 0.00310998 (W 0.00727429) | 2.64792 ± 0.00884992 (W 0.0124303) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102727 ± 0.000198578 (W 0.000848135) | 0.285531 ± 0.000868581 (W 0.00147137) | 0.108156 ± 0.000136163 (W 0.000570418) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.161875 ± 0.000462313 (W 0.00208045) | 0.172134 ± 0.000367859 (W 0.00154925) | 0.172795 ± 0.000988077 (W 0.00223107) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.097566 ± 0.000277627 (W 8.16701e-05) | 0.139336 ± 0.00413929 (W 0.0056727) | 0.094027 ± 0.000494099 (W 0.000696972) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096087 ± 0.000883912 (W 0.000158073) | 0.109737 ± 0.00016204 (W 0.000204652) | 0.119706 ± 0.000730776 (W 0.00154956) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00115 ± 3.05505e-05 (W 2.07364e-05) | 0.00295 ± 2.51661e-05 (W 0.000146537) | 0.002489 ± 4.90951e-05 (W 8.74643e-05) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00255 ± 6.08276e-06 (W 4.97996e-05) | 0.00763 ± 0.000103523 (W 0.000181288) | 0.00375 ± 5.54106e-05 (W 7.39473e-05) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00606 ± 0.000730502 (W 8.71504e-05) | 0.01476 ± 3.78594e-05 (W 0.000229717) | 0.00719 ± 2e-05 (W 0.000117394) | 🔵 colmat 2.44× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01318 ± 3.80832e-05 (W 3.61428e-05) | 0.049098 ± 0.0156551 (W 0.0161975) | 0.014079 ± 2.52389e-05 (W 0.000103384) | 🔵 colmat 3.73× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039788 ± 6.45781e-05 (W 6.45469e-05) | 0.123216 ± 0.00221374 (W 0.025157) | 0.040669 ± 0.000317857 (W 0.000172986) | 🔵 colmat 3.10× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.093477 ± 0.000584323 (W 0.000878059) | 0.181004 ± 0.0120838 (W 0.0170322) | 0.092907 ± 5e-05 (W 0.000129828) | 🔵 colmat 1.94× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31169 ± 0.000900167 (W 0.00133085) | 0.378558 ± 0.00277503 (W 0.00378796) | 0.31296 ± 0.000949869 (W 0.000971015) | 🔵 colmat 1.21× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.762336 ± 0.00189201 (W 0.00296544) | 0.791105 ± 0.00502956 (W 0.0133842) | 1.7081 ± 0.0135144 (W 0.0181324) | · | 🔵 colmat 2.24× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50307 ± 0.00249652 (W 0.00578156) | 2.51299 ± 0.00513443 (W 0.00327069) | 2.69163 ± 0.0055011 (W 0.00851667) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.108996 ± 0.000291994 (W 0.00107962) | 0.801445 ± 0.0106958 (W 0.0103843) | 0.094527 ± 0.000155027 (W 0.00124288) | 🔵 colmat 7.35× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.140255 ± 0.015097 (W 0.011542) | 0.168935 ± 0.00143505 (W 0.000814291) | 0.152006 ± 0.00782589 (W 0.00759852) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.095907 ± 0.000398288 (W 0.000237213) | 0.109967 ± 0.000229863 (W 0.00107236) | 0.121546 ± 0.00073835 (W 0.00124425) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098057 ± 0.000396611 (W 0.00191403) | 0.141205 ± 0.000704245 (W 0.0042517) | 0.094267 ± 0.00071143 (W 0.000137004) | 🔵 colmat 1.44× faster than `faer` | · |  |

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
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-aocl-8t --job-id 10956 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T040704Z-p281.6-before-colmat-kernels-aocl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2937393.708 kHz, median 2967793.0 kHz; max 53.25 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1153 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (48 sample(s) across 8 cell(s); recorded; run kept).**
</details>

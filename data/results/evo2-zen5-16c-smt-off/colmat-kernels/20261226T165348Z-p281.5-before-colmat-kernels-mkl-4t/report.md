# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:00:05.956934Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.82%, worst 62.31% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 35 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.62%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00089 ± 4.3589e-05 (W 5.76194e-05) | 0.00213 ± 5.82266e-05 (W 0.00012367) | 0.00357 ± 7.0946e-05 (W 9.76217e-05) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 4.01× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00229 ± 2.08167e-05 (W 1.64317e-05) | 0.010949 ± 0.000567712 (W 0.000494119) | 0.0093 ± 3.84318e-05 (W 5.89763e-05) | 🔵 colmat 4.78× faster than `faer` | 🔵 colmat 4.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0058 ± 4.68722e-05 (W 4.78257e-05) | 0.036929 ± 0.00857241 (W 0.00785045) | 0.01449 ± 7.37111e-05 (W 0.000100644) | 🔵 colmat 6.37× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01375 ± 1.52753e-05 (W 6.63348e-05) | 0.046989 ± 0.0134855 (W 0.00921291) | 0.036928 ± 0.000200866 (W 0.000273412) | 🔵 colmat 3.42× faster than `faer` (marginal: spread 0.78 of the difference) | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041779 ± 0.000389423 (W 5.77252e-05) | 0.076727 ± 0.00176815 (W 0.00257152) | 0.091048 ± 0.000178074 (W 0.000155467) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097887 ± 0.000289742 (W 0.000197297) | 0.135876 ± 0.00581954 (W 0.0114655) | 0.230843 ± 0.000385197 (W 0.00099005) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32138 ± 0.000912159 (W 0.00144541) | 0.328519 ± 0.00213395 (W 0.00201734) | 0.672539 ± 0.00212108 (W 0.00118193) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.780285 ± 0.00196665 (W 0.00239524) | 0.783605 ± 0.00191596 (W 0.0026992) | 2.17441 ± 0.139425 (W 0.00600023) | · | 🔵 colmat 2.79× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.607 ± 0.00823869 (W 0.00535756) | 2.61277 ± 0.00058046 (W 0.00473647) | 5.15572 ± 0.00907628 (W 0.00713218) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133406 ± 0.000574375 (W 0.000321666) | 0.187384 ± 0.00035473 (W 0.00173205) | 0.253302 ± 0.000585918 (W 0.001191) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.163645 ± 0.000339755 (W 0.00148175) | 0.207384 ± 0.00130696 (W 0.0186835) | 0.335349 ± 0.00115722 (W 0.00119142) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097157 ± 0.00162592 (W 0.000292891) | 0.120106 ± 0.000492643 (W 0.00130616) | 0.258402 ± 0.00105674 (W 0.0013137) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.109337 ± 0.00163567 (W 0.000488622) | 0.119936 ± 0.00131681 (W 0.00166208) | 0.226613 ± 0.00148062 (W 0.000719149) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00085 ± 1e-05 (W 2.43557e-05) | 0.00208 ± 4.58258e-05 (W 0.000114324) | 0.00348 ± 6.02771e-05 (W 6.59939e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 4.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0023 ± 1.1547e-05 (W 2.28035e-05) | 0.011279 ± 0.000336839 (W 0.00100617) | 0.00917 ± 4e-05 (W 5.16933e-05) | 🔵 colmat 4.90× faster than `faer` | 🔵 colmat 3.99× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00571 ± 1.1547e-05 (W 1.87083e-05) | 0.038239 ± 0.000666058 (W 0.00734579) | 0.014439 ± 3.25115e-05 (W 8.9651e-05) | 🔵 colmat 6.70× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01369 ± 4.10731e-05 (W 4.81477e-05) | 0.039539 ± 0.00559715 (W 0.00741829) | 0.036719 ± 8.73689e-05 (W 0.000105798) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041838 ± 5.62168e-05 (W 6.56681e-05) | 0.073758 ± 0.00337429 (W 0.00381774) | 0.091147 ± 0.000577148 (W 0.000632558) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.098407 ± 0.000640807 (W 0.000251164) | 0.127076 ± 0.0120368 (W 0.0103489) | 0.231483 ± 0.0011339 (W 0.00153816) | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32432 ± 0.00270641 (W 0.00112176) | 0.325939 ± 0.0016579 (W 0.0039502) | 0.669939 ± 0.00146739 (W 0.00143171) | · | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.784435 ± 0.000609289 (W 0.00399751) | 0.787904 ± 0.00303317 (W 0.00424548) | 2.44515 ± 0.0190027 (W 0.00534538) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.60103 ± 0.00281132 (W 0.0070914) | 2.61292 ± 0.00449715 (W 0.0048801) | 5.14943 ± 0.0102672 (W 0.00417629) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095877 ± 0.000686464 (W 0.000309144) | 0.405887 ± 0.000736274 (W 0.00314977) | 0.401938 ± 0.000336021 (W 0.0014648) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.145635 ± 0.00069347 (W 0.00181267) | 0.184395 ± 0.000584241 (W 0.0016412) | 0.339209 ± 0.00142969 (W 0.0012555) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.107486 ± 0.000916088 (W 0.000285724) | 0.118736 ± 0.00036428 (W 0.00109004) | 0.228583 ± 0.0018921 (W 0.00172917) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097347 ± 0.00021166 (W 0.0005976) | 0.120946 ± 0.00143349 (W 0.00161539) | 0.259332 ± 0.00046694 (W 0.00121792) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0015 ± 1e-05 (W 3.04959e-05) | 0.00324 ± 1e-05 (W 3.1305e-05) | 0.00931 ± 6.05558e-05 (W 9.76791e-05) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 6.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0069 ± 3.60555e-05 (W 2.64424e-05) | 0.0201 ± 0.000493001 (W 0.00167938) | 0.023649 ± 6.1101e-05 (W 0.000221166) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02055 ± 5.50485e-05 (W 4.91142e-05) | 0.040709 ± 0.00282756 (W 0.0033388) | 0.067007 ± 0.00102412 (W 0.000866989) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047428 ± 0.000240901 (W 6.54698e-05) | 0.064088 ± 0.00136294 (W 0.00367251) | 0.158385 ± 0.000813572 (W 0.00197425) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156735 ± 0.000526023 (W 0.000231884) | 0.160515 ± 0.000934897 (W 0.00109645) | 0.497864 ± 0.00174684 (W 0.00292382) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.378028 ± 0.00234547 (W 0.00126599) | 0.381698 ± 0.000230775 (W 0.00228008) | 1.21514 ± 0.00342521 (W 0.00758992) | · | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23667 ± 0.00184879 (W 0.00381413) | 1.23509 ± 0.00172998 (W 0.00250551) | 3.85946 ± 0.0066777 (W 0.00814108) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.9279 ± 0.00387007 (W 0.00812645) | 2.91914 ± 0.00346584 (W 0.00378409) | 9.2029 ± 0.0155126 (W 0.0117097) | · | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.0064 ± 0.0219237 (W 0.0113503) | 9.97598 ± 0.0173271 (W 0.0128528) | 30.7052 ± 0.003793 (W 0.0403539) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.393387 ± 0.00530985 (W 0.00170006) | 0.559543 ± 0.00303778 (W 0.00232227) | 1.25397 ± 0.0166517 (W 0.00281282) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.409057 ± 0.000916897 (W 0.00241253) | 0.489494 ± 0.000804181 (W 0.00335583) | 1.36032 ± 0.000970876 (W 0.00212644) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.375888 ± 0.00162805 (W 0.001181) | 0.410457 ± 0.00292471 (W 0.00605883) | 1.36604 ± 0.00621726 (W 0.00201293) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.386578 ± 0.00129294 (W 0.00145951) | 0.396657 ± 0.00382842 (W 0.00142774) | 1.29825 ± 0.00131165 (W 0.00476538) | · | 🔵 colmat 3.36× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00146 ± 2e-05 (W 3.27109e-05) | 0.00325 ± 5.7735e-06 (W 2.17071e-05) | 0.009309 ± 5.55908e-05 (W 7.88302e-05) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 6.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00687 ± 4.16333e-05 (W 4.3292e-05) | 0.019069 ± 0.000395192 (W 0.0020195) | 0.023779 ± 8.62168e-05 (W 0.000315322) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020519 ± 4.6694e-05 (W 2.95008e-05) | 0.040659 ± 0.00171837 (W 0.00163229) | 0.065368 ± 0.000402658 (W 0.00126085) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047068 ± 0.000452423 (W 4.97825e-05) | 0.061858 ± 0.000825853 (W 0.00503338) | 0.155335 ± 0.00130144 (W 0.00156961) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156395 ± 0.000421545 (W 0.000280348) | 0.159915 ± 0.000487887 (W 0.00110812) | 0.496874 ± 0.00192682 (W 0.0045235) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.382278 ± 0.00692192 (W 0.00117027) | 0.381958 ± 0.000235245 (W 0.0019658) | 1.20492 ± 0.00265123 (W 0.00416281) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23581 ± 0.00143419 (W 0.00201371) | 1.23447 ± 0.00188285 (W 0.0024061) | 3.83499 ± 0.00318167 (W 0.00739421) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.93421 ± 0.00647957 (W 0.00464112) | 2.93536 ± 0.01243 (W 0.00244013) | 9.11285 ± 0.0026673 (W 0.0116614) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.96351 ± 0.0343704 (W 0.00777735) | 10.0329 ± 0.0207643 (W 0.0147329) | 30.664 ± 0.0201246 (W 0.0377647) | · | 🔵 colmat 3.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34485 ± 0.000435221 (W 0.00127828) | 0.9807 ± 0.00332674 (W 0.00888933) | 6.83293 ± 1.31724 (W 0.00758998) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 19.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.409287 ± 0.0003995 (W 0.00209075) | 0.462995 ± 0.000969526 (W 0.00312611) | 1.35678 ± 0.0013267 (W 0.00276487) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.383618 ± 0.00114247 (W 0.00129581) | 0.398147 ± 0.00246756 (W 0.00132865) | 1.24136 ± 0.00268842 (W 0.00301036) | · | 🔵 colmat 3.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.375319 ± 0.000140429 (W 0.00113409) | 0.407077 ± 0.00165582 (W 0.00806977) | 1.3701 ± 0.00164178 (W 0.00168164) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 3.1305e-05) | 0.00179 ± 5.68624e-05 (W 0.000160717) | 0.00241 ± 3.45977e-05 (W 0.000107667) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 3.95× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00161 ± 3.78594e-05 (W 3.57771e-05) | 0.00572 ± 0.000332866 (W 0.000467545) | 0.00573 ± 6.02522e-05 (W 0.000747837) | 🔵 colmat 3.55× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00336 ± 9.06661e-05 (W 0.000125894) | 0.018639 ± 0.000245832 (W 0.000553625) | 0.010409 ± 6.65833e-05 (W 0.00011945) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00655 ± 2.13776e-05 (W 7.82643e-05) | 0.041909 ± 0.00357174 (W 0.00453265) | 0.024259 ± 7.93725e-05 (W 0.00032811) | 🔵 colmat 6.40× faster than `faer` | 🔵 colmat 3.70× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020889 ± 5.00033e-05 (W 2.76279e-05) | 0.114277 ± 0.0250724 (W 0.019548) | 0.066678 ± 0.000761774 (W 0.000759494) | 🔵 colmat 5.47× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050458 ± 6.65833e-05 (W 0.00020353) | 0.126076 ± 0.0234049 (W 0.0248191) | 0.171585 ± 0.00052823 (W 0.00153229) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158115 ± 0.000113725 (W 0.000461019) | 0.228303 ± 0.001245 (W 0.00499326) | 0.499374 ± 0.000806846 (W 0.001937) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.379968 ± 0.00588315 (W 0.00129148) | 0.439575 ± 0.00932955 (W 0.0206661) | 1.21951 ± 0.00278013 (W 0.00343875) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29167 ± 0.00315799 (W 0.00811494) | 1.2944 ± 0.000886926 (W 0.0040725) | 3.83925 ± 0.0028274 (W 0.00998189) | · | 🔵 colmat 2.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064168 ± 0.000260576 (W 0.000276728) | 0.178064 ± 0.000940064 (W 0.000686343) | 0.177645 ± 0.000629095 (W 0.00120862) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049518 ± 0.000396611 (W 0.000166761) | 0.084708 ± 0.00130255 (W 0.00128557) | 0.155685 ± 0.00164214 (W 0.00123488) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.046608 ± 0.000230934 (W 0.000125364) | 0.061058 ± 0.000142339 (W 0.000516991) | 0.242782 ± 0.000669433 (W 0.00150377) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.21× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052288 ± 0.000516814 (W 0.000168285) | 0.065528 ± 0.0003139 (W 0.000974613) | 0.178364 ± 0.00239258 (W 0.00128671) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1e-05 (W 2.58844e-05) | 0.001699 ± 5.04017e-05 (W 8.41427e-05) | 0.0023 ± 6.65833e-05 (W 0.000121573) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00158 ± 0.000104083 (W 0.000115888) | 0.00617 ± 0.000262742 (W 0.000783182) | 0.00567 ± 8.73689e-05 (W 0.000149994) | 🔵 colmat 3.91× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00322 ± 0.000194679 (W 0.00012055) | 0.019279 ± 0.000210317 (W 0.000502566) | 0.01028 ± 0.000125831 (W 0.00010611) | 🔵 colmat 5.99× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00659 ± 4.16333e-05 (W 5.18768e-05) | 0.044479 ± 0.00486811 (W 0.00480278) | 0.024169 ± 0.000266333 (W 0.000445108) | 🔵 colmat 6.75× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02089 ± 7.05715e-05 (W 3.63634e-05) | 0.071188 ± 0.0254245 (W 0.0199321) | 0.067738 ± 0.000315753 (W 0.000993228) | 🔵 colmat 3.41× faster than `faer` (marginal: spread 0.88 of the difference) | 🔵 colmat 3.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050568 ± 9.65419e-05 (W 0.000240448) | 0.127696 ± 0.0134836 (W 0.014714) | 0.170535 ± 0.000175519 (W 0.00136538) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158665 ± 0.000662596 (W 0.00052324) | 0.226473 ± 0.00238132 (W 0.00415026) | 0.499804 ± 0.00197806 (W 0.00331204) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371808 ± 0.000565597 (W 0.00147616) | 0.439606 ± 0.00972432 (W 0.0134158) | 1.19542 ± 0.00691789 (W 0.00499617) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29544 ± 0.00268658 (W 0.00335871) | 1.28979 ± 0.00293199 (W 0.00733309) | 3.84081 ± 0.00788265 (W 0.00967228) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084708 ± 0.00109567 (W 0.000104381) | 0.239583 ± 0.00257694 (W 0.00489993) | 0.495854 ± 0.0112371 (W 0.00268651) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 5.85× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.056748 ± 0.00056003 (W 0.000124339) | 0.066998 ± 0.000504507 (W 0.000361569) | 0.213024 ± 0.00538888 (W 0.0113352) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.053898 ± 0.0011225 (W 0.000113446) | 0.065258 ± 0.000435546 (W 0.00137485) | 0.176144 ± 0.0013766 (W 0.0019502) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046918 ± 8.32666e-05 (W 9.84139e-05) | 0.060678 ± 0.000530283 (W 0.00116992) | 0.243352 ± 0.000915114 (W 0.00131475) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 5.19× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00107 ± 2.51661e-05 (W 2.50998e-05) | 0.00268 ± 6.65833e-05 (W 7.77817e-05) | 0.0036 ± 7.02377e-05 (W 4.89816e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0039 ± 0.0001105 (W 6.6106e-05) | 0.013069 ± 0.000349476 (W 0.000504278) | 0.012779 ± 0.00011537 (W 8.91084e-05) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0105 ± 5.08953e-05 (W 3.31104e-05) | 0.042978 ± 0.00191648 (W 0.00045335) | 0.033599 ± 6.11583e-05 (W 0.000556611) | 🔵 colmat 4.09× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024779 ± 2.51661e-05 (W 3.65814e-05) | 0.043569 ± 0.00720125 (W 0.00629262) | 0.084978 ± 0.00106436 (W 0.00172742) | 🔵 colmat 1.76× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 3.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077567 ± 0.000294806 (W 0.000130967) | 0.109857 ± 0.00139343 (W 0.00170836) | 0.249182 ± 0.000575007 (W 0.0025375) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183374 ± 0.00078831 (W 0.000795343) | 0.212133 ± 0.00105567 (W 0.00522669) | 0.600571 ± 0.000931225 (W 0.00171342) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.617041 ± 0.00163632 (W 0.00144467) | 0.616291 ± 0.00142909 (W 0.00155775) | 1.93043 ± 0.00417408 (W 0.00441422) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47941 ± 0.00179538 (W 0.00356018) | 1.47907 ± 0.000487788 (W 0.00352323) | 4.71829 ± 0.0245196 (W 0.00594021) | · | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.94714 ± 0.00741206 (W 0.00827419) | 4.95108 ± 0.00430872 (W 0.00389695) | 15.1732 ± 0.0279399 (W 0.0270154) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.207964 ± 0.000738411 (W 0.00112869) | 0.283111 ± 0.00069419 (W 0.00177084) | 0.597871 ± 0.00133375 (W 0.0022512) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.212623 ± 0.000675796 (W 0.0020027) | 0.261212 ± 0.000649744 (W 0.00777834) | 0.681978 ± 0.00179194 (W 0.00174443) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.193363 ± 0.00120136 (W 0.000944901) | 0.216764 ± 0.00107309 (W 0.00151114) | 0.681379 ± 0.00119861 (W 0.00170481) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195314 ± 0.00157646 (W 0.00111015) | 0.205284 ± 0.000341819 (W 0.00136673) | 0.61363 ± 0.0029395 (W 0.00664828) | · | 🔵 colmat 3.14× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00112 ± 1.73205e-05 (W 5.9935e-05) | 0.002789 ± 1.47309e-05 (W 0.000101613) | 0.00364 ± 9.07377e-05 (W 9.98609e-05) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00373 ± 0.000145029 (W 3.42053e-05) | 0.013219 ± 0.000366924 (W 0.00125254) | 0.012699 ± 5.83124e-05 (W 0.000128597) | 🔵 colmat 3.54× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01051 ± 5.05008e-05 (W 2.63097e-05) | 0.042789 ± 0.000484025 (W 0.000675286) | 0.033849 ± 0.000366652 (W 0.000537327) | 🔵 colmat 4.07× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024749 ± 0.00012741 (W 6.6867e-05) | 0.050238 ± 0.00204861 (W 0.00765088) | 0.085857 ± 0.000400658 (W 0.00183916) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077777 ± 0.000172434 (W 0.000145668) | 0.109926 ± 0.000254395 (W 0.00423943) | 0.251092 ± 0.00134031 (W 0.00415379) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184184 ± 0.000336056 (W 0.00110959) | 0.211453 ± 0.00348366 (W 0.0053611) | 0.601221 ± 0.00120172 (W 0.00281565) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6146 ± 0.00101158 (W 0.00120887) | 0.61665 ± 0.00127845 (W 0.00323766) | 1.92351 ± 0.00694478 (W 0.00849639) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47632 ± 0.00140586 (W 0.00373622) | 1.47862 ± 0.00134804 (W 0.00225684) | 4.68851 ± 0.00250012 (W 0.0050772) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.94834 ± 0.0108936 (W 0.00424407) | 4.95561 ± 0.00981585 (W 0.00539812) | 15.186 ± 0.0160278 (W 0.0210148) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.201524 ± 0.00093827 (W 0.00123239) | 0.520494 ± 0.00207275 (W 0.00743088) | 0.97653 ± 0.00367537 (W 0.00253433) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 4.85× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.208004 ± 0.00170484 (W 0.0011767) | 0.234023 ± 0.00185045 (W 0.00291769) | 0.674829 ± 0.00112947 (W 0.00311967) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.198443 ± 0.00120166 (W 0.00116816) | 0.204683 ± 0.000626291 (W 0.00130312) | 0.61546 ± 0.000854869 (W 0.00356912) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193844 ± 0.000495008 (W 0.00127675) | 0.216823 ± 0.000514461 (W 0.00156531) | 0.682169 ± 0.00108859 (W 0.00151867) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `1166c6dced27fa15db123f562fd23525e73c5839f7b584e224ad1c79b0ad18f7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-mkl-4t --job-id 4609 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T165348Z-p281.5-before-colmat-kernels-mkl-4t/`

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
  - 4T: min 2000000 kHz, mean 2955858.131 kHz, median 2966767.5 kHz; max 44.875 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1201 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (19 sample(s) across 7 cell(s); recorded; run kept).**
</details>

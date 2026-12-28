# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T03:23:16.825837Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.80%, worst 160.02% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 175 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 1e-05 (W 1.78885e-05) | 0.00199 ± 5.85947e-05 (W 0.000160873) | 0.00339 ± 2.46374e-05 (W 6.5751e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00268 ± 2.88675e-05 (W 3.1148e-05) | 0.011359 ± 0.000319808 (W 0.000617363) | 0.009349 ± 7.93725e-05 (W 6.36105e-05) | 🔵 colmat 4.24× faster than `faer` | 🔵 colmat 3.49× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00615 ± 2.64575e-05 (W 3.70567e-05) | 0.038119 ± 0.000484521 (W 0.00720167) | 0.014619 ± 0.000112398 (W 0.000155619) | 🔵 colmat 6.20× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01425 ± 7.99396e-05 (W 7.80147e-05) | 0.039698 ± 0.00726569 (W 0.00947039) | 0.036439 ± 0.000278747 (W 0.000209316) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042419 ± 1.57162e-05 (W 0.000112766) | 0.077338 ± 0.00216388 (W 0.00178497) | 0.090607 ± 0.000193477 (W 5.86873e-05) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.098147 ± 0.000330807 (W 0.000261092) | 0.125706 ± 0.00987676 (W 0.0123021) | 0.231353 ± 0.000264878 (W 0.00102882) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32684 ± 0.00279583 (W 0.0011469) | 0.33119 ± 0.00462994 (W 0.00331482) | 0.670599 ± 0.00246806 (W 0.00234905) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.785356 ± 0.00259929 (W 0.00306823) | 0.783635 ± 0.00121607 (W 0.0023856) | 2.26792 ± 0.0209116 (W 0.00338587) | · | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.60712 ± 0.00732292 (W 0.00765275) | 2.61478 ± 0.00413726 (W 0.0077246) | 5.144 ± 0.011538 (W 0.00877842) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133796 ± 0.000165227 (W 0.000418931) | 0.186854 ± 0.000403357 (W 0.000915794) | 0.242882 ± 0.00112787 (W 0.00156303) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.163715 ± 0.0107042 (W 0.0116446) | 0.209494 ± 0.00093691 (W 0.0154708) | 0.336269 ± 0.000577504 (W 0.00105202) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100687 ± 0.000499433 (W 0.000934229) | 0.122466 ± 0.000598693 (W 0.00139964) | 0.261991 ± 0.000952082 (W 0.00151857) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106996 ± 0.00118322 (W 0.000374326) | 0.118777 ± 0.000687583 (W 0.00122912) | 0.229703 ± 0.00482351 (W 0.00140142) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00123 ± 3.15753e-05 (W 1.78885e-05) | 0.0021 ± 2.64575e-05 (W 8.14248e-05) | 0.00333 ± 2.08167e-05 (W 7.84219e-05) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00254 ± 2.64575e-05 (W 2.54951e-05) | 0.011419 ± 7.60723e-05 (W 0.00108474) | 0.00942 ± 5.1316e-05 (W 0.000113297) | 🔵 colmat 4.50× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00602 ± 4.16333e-05 (W 3.70837e-05) | 0.038039 ± 0.00902773 (W 0.0070931) | 0.01491 ± 0.000142339 (W 0.000163166) | 🔵 colmat 6.32× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01421 ± 0.000127005 (W 9.86012e-05) | 0.035229 ± 0.00644941 (W 0.00794673) | 0.037099 ± 0.000431895 (W 0.000112027) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042289 ± 8.544e-05 (W 9.08141e-05) | 0.078398 ± 0.000190998 (W 0.00265761) | 0.091058 ± 0.000139177 (W 0.000882298) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097887 ± 0.000343948 (W 0.000318936) | 0.123786 ± 0.0125395 (W 0.00929994) | 0.231603 ± 0.000317506 (W 0.000779294) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.97 of the difference) | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32156 ± 0.00155854 (W 0.00156367) | 0.33063 ± 0.00201098 (W 0.00239857) | 0.669879 ± 0.00224049 (W 0.0026429) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.783185 ± 0.0025086 (W 0.00505013) | 0.780936 ± 0.00359011 (W 0.00443314) | 2.44369 ± 0.1825 (W 0.00387038) | · | 🔵 colmat 3.12× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60697 ± 0.00322875 (W 0.00551049) | 2.62098 ± 0.00450012 (W 0.0105834) | 5.15205 ± 0.00205316 (W 0.00383182) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096447 ± 0.000505925 (W 0.000299717) | 0.398018 ± 0.00498808 (W 0.00892593) | 0.401487 ± 0.00199038 (W 0.00140254) | 🔵 colmat 4.13× faster than `faer` | 🔵 colmat 4.16× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.145575 ± 0.01122 (W 0.00831941) | 0.184674 ± 0.000813357 (W 0.00201758) | 0.341589 ± 0.00105879 (W 0.00100582) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106797 ± 0.000357562 (W 0.000266702) | 0.117676 ± 0.000442516 (W 0.00123476) | 0.229523 ± 0.00364504 (W 0.00149679) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100177 ± 0.00165402 (W 0.00106255) | 0.121966 ± 0.000766923 (W 0.00110616) | 0.261692 ± 0.00088036 (W 0.00122801) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00168 ± 6.80686e-05 (W 2.07364e-05) | 0.00327 ± 1e-05 (W 2.62145e-05) | 0.00893 ± 0.00135369 (W 5.63933e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00716 ± 4.98698e-05 (W 2.55969e-05) | 0.019729 ± 0.000431648 (W 0.00219192) | 0.023779 ± 0.000176069 (W 0.000252896) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020849 ± 6.71342e-05 (W 6.24284e-05) | 0.041699 ± 0.00186888 (W 0.00312103) | 0.065778 ± 0.000209841 (W 0.000877751) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047568 ± 4.0501e-05 (W 0.000101091) | 0.066328 ± 0.00298755 (W 0.00260138) | 0.155226 ± 0.000151163 (W 0.00146756) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156835 ± 0.000638148 (W 0.000410228) | 0.159445 ± 0.000554106 (W 0.00125834) | 0.495425 ± 0.00119137 (W 0.00474914) | · | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372518 ± 0.000124231 (W 0.00144558) | 0.382719 ± 0.000543517 (W 0.00163717) | 1.19215 ± 0.00875491 (W 0.00515458) | · | 🔵 colmat 3.20× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23492 ± 0.0011629 (W 0.00433285) | 1.23425 ± 0.0017121 (W 0.00352177) | 3.82567 ± 0.00595275 (W 0.0088535) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92442 ± 0.00894796 (W 0.00701228) | 2.92051 ± 0.00313763 (W 0.00349086) | 9.08507 ± 0.0100684 (W 0.0172973) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.97261 ± 0.030659 (W 0.00980044) | 9.98695 ± 0.0112008 (W 0.00822333) | 30.7207 ± 0.0332579 (W 0.0335833) | · | 🔵 colmat 3.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.393208 ± 0.000609289 (W 0.00165068) | 0.560823 ± 0.002858 (W 0.00257672) | 1.23701 ± 0.00142193 (W 0.00425623) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.408427 ± 0.00281503 (W 0.00310995) | 0.487994 ± 0.00147949 (W 0.00286612) | 1.35951 ± 0.00833172 (W 0.00336425) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.374028 ± 0.000797383 (W 0.00145292) | 0.407107 ± 0.00225679 (W 0.00401235) | 1.35872 ± 0.00218077 (W 0.00299867) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.383648 ± 0.00183129 (W 0.0017203) | 0.397117 ± 0.00130494 (W 0.00101488) | 1.21713 ± 0.00461922 (W 0.00467284) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00171 ± 6.08276e-06 (W 4.1833e-05) | 0.003259 ± 9.50438e-06 (W 3.28968e-05) | 0.00894 ± 0.000134859 (W 0.000110024) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 5.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00709 ± 4.08697e-05 (W 2.07894e-05) | 0.01954 ± 0.000491739 (W 0.00149179) | 0.024059 ± 5.03322e-05 (W 0.000311628) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020869 ± 3.60555e-05 (W 4.99129e-05) | 0.040008 ± 0.00149237 (W 0.00339147) | 0.066507 ± 0.000542393 (W 0.000721436) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047519 ± 0.000193418 (W 0.000125882) | 0.065228 ± 0.00162239 (W 0.00199336) | 0.155905 ± 0.00195224 (W 0.00168413) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156785 ± 0.000119304 (W 0.000965904) | 0.159985 ± 0.000628517 (W 0.00123272) | 0.498634 ± 0.00263423 (W 0.00630908) | · | 🔵 colmat 3.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.373668 ± 0.00598759 (W 0.00116566) | 0.382658 ± 0.00124909 (W 0.00118849) | 1.21066 ± 0.00328383 (W 0.00919383) | · | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23428 ± 0.00248991 (W 0.00166539) | 1.23481 ± 0.00156427 (W 0.00249586) | 3.83122 ± 0.00383907 (W 0.0103779) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92768 ± 0.00617036 (W 0.00398001) | 2.91716 ± 0.00298711 (W 0.00467054) | 9.16543 ± 0.0168104 (W 0.0156076) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.99206 ± 0.0130051 (W 0.00674804) | 9.9807 ± 0.0129782 (W 0.00399443) | 30.6946 ± 0.0103338 (W 0.0422701) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345879 ± 0.000435584 (W 0.00122989) | 0.980279 ± 0.00327951 (W 0.0130446) | 12.1768 ± 0.00571169 (W 0.00914014) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 35.21× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.410217 ± 0.00142114 (W 0.0030149) | 0.463636 ± 0.00138107 (W 0.00253362) | 1.3599 ± 0.00307389 (W 0.00350594) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.382818 ± 0.00135397 (W 0.00153022) | 0.396738 ± 0.00099969 (W 0.00131603) | 1.28722 ± 0.00539274 (W 0.0052612) | · | 🔵 colmat 3.36× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.374748 ± 0.00061777 (W 0.00142427) | 0.411257 ± 0.000923943 (W 0.00238207) | 1.35163 ± 0.00137225 (W 0.00245211) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 3.60555e-05 (W 2.94958e-05) | 0.00166 ± 7.76745e-05 (W 6.64831e-05) | 0.00233 ± 3.21455e-05 (W 0.000115798) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00194 ± 6.50641e-05 (W 6.5192e-05) | 0.00594 ± 0.000327159 (W 0.000507943) | 0.0055 ± 2.64575e-05 (W 8.59895e-05) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00343 ± 5.56776e-05 (W 3.45861e-05) | 0.01866 ± 0.00046276 (W 0.000966526) | 0.01052 ± 7.9689e-05 (W 8.20865e-05) | 🔵 colmat 5.44× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006849 ± 2.52389e-05 (W 4.91965e-05) | 0.044979 ± 0.00568124 (W 0.00432072) | 0.023819 ± 0.000240069 (W 0.000218296) | 🔵 colmat 6.57× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021399 ± 5.62168e-05 (W 0.000126729) | 0.115727 ± 0.0250748 (W 0.0239547) | 0.065948 ± 0.000110151 (W 0.00111587) | 🔵 colmat 5.41× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051018 ± 0.000245425 (W 0.000190807) | 0.123176 ± 0.00356413 (W 0.0171355) | 0.167634 ± 0.000358162 (W 0.00191436) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158375 ± 7.9689e-05 (W 0.000843309) | 0.229353 ± 0.00156713 (W 0.00509914) | 0.497474 ± 0.00135795 (W 0.00366757) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371798 ± 0.00239539 (W 0.0011581) | 0.440786 ± 0.0138732 (W 0.0214575) | 1.19039 ± 0.0119056 (W 0.00239034) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29482 ± 0.00575041 (W 0.00574083) | 1.29456 ± 0.00254292 (W 0.0033883) | 3.82068 ± 0.00433771 (W 0.0101475) | · | 🔵 colmat 2.95× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064618 ± 0.000338083 (W 0.000138816) | 0.178365 ± 0.000208495 (W 0.00144089) | 0.169894 ± 0.000344137 (W 0.00104296) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049529 ± 0.000228108 (W 0.000253504) | 0.086198 ± 0.00214099 (W 0.00118997) | 0.159195 ± 0.000225906 (W 0.00109606) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.048398 ± 0.000200749 (W 9.27211e-05) | 0.063648 ± 0.00112281 (W 0.0011258) | 0.248182 ± 0.00137503 (W 0.00136817) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 5.13× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052318 ± 0.000945419 (W 0.000119248) | 0.065438 ± 0.00074144 (W 0.00100793) | 0.193074 ± 0.00442578 (W 0.00160937) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1.1547e-05 (W 3.43511e-05) | 0.00169 ± 7.93725e-05 (W 0.000114804) | 0.00234 ± 6.65833e-05 (W 0.000114149) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00197 ± 5.50757e-05 (W 0.000111445) | 0.005879 ± 0.000740869 (W 0.000553227) | 0.00561 ± 5.68624e-05 (W 9.28978e-05) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00344 ± 2e-05 (W 3.27109e-05) | 0.01877 ± 0.000343322 (W 0.000520512) | 0.01042 ± 6.1101e-05 (W 0.000102909) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 3.03× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00685 ± 3.99625e-05 (W 2.25898e-05) | 0.045489 ± 0.00538985 (W 0.00514563) | 0.023889 ± 0.000122882 (W 0.000345194) | 🔵 colmat 6.64× faster than `faer` | 🔵 colmat 3.49× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021399 ± 4.46132e-05 (W 7.44124e-05) | 0.115416 ± 0.0255728 (W 0.0194299) | 0.066528 ± 0.000679289 (W 0.000950621) | 🔵 colmat 5.39× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051088 ± 0.000314611 (W 0.000136023) | 0.135946 ± 0.0115327 (W 0.0091629) | 0.170244 ± 0.000753689 (W 0.00126586) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158595 ± 0.000145029 (W 0.000219249) | 0.228722 ± 0.000454148 (W 0.00526167) | 0.498304 ± 0.00103443 (W 0.00225779) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.372208 ± 0.000857957 (W 0.00113359) | 0.423186 ± 0.0154772 (W 0.0233914) | 1.19867 ± 0.00832666 (W 0.0037648) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.29575 ± 0.00600515 (W 0.00590564) | 1.29671 ± 0.00197851 (W 0.00512064) | 3.8274 ± 0.00445507 (W 0.00831827) | · | 🔵 colmat 2.95× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085027 ± 0.000174738 (W 0.00014335) | 0.241582 ± 0.00144211 (W 0.00219663) | 0.494655 ± 0.0110718 (W 0.00185126) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 5.82× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.057828 ± 0.000252963 (W 0.000172853) | 0.067298 ± 0.00020306 (W 0.000449889) | 0.373208 ± 0.000708816 (W 0.00410629) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 6.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.054508 ± 0.0013147 (W 0.000221968) | 0.065588 ± 0.00116889 (W 0.00170347) | 0.190824 ± 0.00233003 (W 0.00230412) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048279 ± 0.000167432 (W 5.01318e-05) | 0.063438 ± 0.000585263 (W 0.000613694) | 0.248313 ± 0.00062075 (W 0.00141596) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.14× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00168 ± 4.50925e-05 (W 2.19089e-05) | 0.00272 ± 4.04145e-05 (W 0.000122188) | 0.00359 ± 5.7735e-05 (W 8.9851e-05) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00394 ± 2.5697e-05 (W 3.70432e-05) | 0.013889 ± 0.000236073 (W 0.000744411) | 0.012499 ± 0.000111447 (W 0.00020324) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01088 ± 6.56531e-05 (W 4.58498e-05) | 0.043389 ± 0.00026266 (W 0.00861728) | 0.033639 ± 0.000234592 (W 0.000821547) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025379 ± 5.50757e-05 (W 8.1512e-05) | 0.047489 ± 0.00574561 (W 0.0071791) | 0.085167 ± 0.000126176 (W 0.000901414) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.078157 ± 0.000321248 (W 0.00013912) | 0.108967 ± 0.00178707 (W 0.00219959) | 0.250393 ± 0.00431902 (W 0.00408305) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183614 ± 0.000820386 (W 0.000943665) | 0.212993 ± 0.00407397 (W 0.00209976) | 0.597591 ± 0.00272809 (W 0.00305178) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.25× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.618521 ± 0.00317689 (W 0.00246222) | 0.617291 ± 0.000383206 (W 0.00223451) | 1.91876 ± 0.00448347 (W 0.00614547) | · | 🔵 colmat 3.10× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48155 ± 0.000934108 (W 0.00378371) | 1.47836 ± 0.00126585 (W 0.00422632) | 4.64998 ± 0.0258612 (W 0.00832726) | · | 🔵 colmat 3.14× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.9442 ± 0.0134477 (W 0.00760384) | 4.94362 ± 0.00761882 (W 0.00766964) | 15.1383 ± 0.00786671 (W 0.0221062) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209514 ± 0.000604679 (W 0.00141482) | 0.282251 ± 0.000695507 (W 0.00122458) | 0.600661 ± 0.00419946 (W 0.00181497) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.208004 ± 0.000931504 (W 0.00240385) | 0.262792 ± 0.00125583 (W 0.00900784) | 0.685629 ± 0.00471174 (W 0.00167121) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.196164 ± 0.00219003 (W 0.00124301) | 0.216373 ± 0.00078526 (W 0.00230446) | 0.691428 ± 0.000342101 (W 0.0019797) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196224 ± 0.000401606 (W 0.00105208) | 0.206033 ± 0.0010058 (W 0.0013832) | 0.63944 ± 0.00195917 (W 0.00250359) | · | 🔵 colmat 3.26× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 4.50925e-05 (W 2.34521e-05) | 0.00273 ± 7.50555e-05 (W 0.000113225) | 0.00362 ± 6.08276e-05 (W 8.74643e-05) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004 ± 6.9282e-05 (W 4.78665e-05) | 0.014129 ± 0.000182392 (W 0.000515694) | 0.01249 ± 0.000202073 (W 0.000130837) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010809 ± 6.16468e-05 (W 3.58357e-05) | 0.043819 ± 0.000288848 (W 0.00102075) | 0.034329 ± 0.00024173 (W 0.000434189) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 3.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02529 ± 1.00167e-05 (W 5.73341e-05) | 0.053508 ± 0.0023639 (W 0.00760865) | 0.084888 ± 0.00143016 (W 0.0013361) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077918 ± 4.59384e-05 (W 0.000183088) | 0.111116 ± 0.000836678 (W 0.00236899) | 0.252093 ± 0.00264433 (W 0.00418848) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.184794 ± 0.000492687 (W 0.00103483) | 0.211443 ± 0.0013399 (W 0.00238276) | 0.597571 ± 0.00281894 (W 0.002324) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.615432 ± 0.00161429 (W 0.00180378) | 0.617941 ± 0.000817394 (W 0.00264226) | 1.91985 ± 0.00753099 (W 0.00994052) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.48005 ± 0.00145521 (W 0.00474583) | 1.481 ± 0.000496622 (W 0.00285497) | 4.69894 ± 0.0016937 (W 0.00859288) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.9561 ± 0.00348917 (W 0.00404992) | 4.939 ± 0.00766728 (W 0.00715629) | 15.1753 ± 0.00945966 (W 0.024127) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202034 ± 0.000188237 (W 0.00129268) | 0.517964 ± 0.00207203 (W 0.00428875) | 0.989398 ± 0.000763434 (W 0.00315444) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 4.90× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.205604 ± 0.0010986 (W 0.00176711) | 0.232853 ± 0.00057376 (W 0.00188621) | 0.681158 ± 0.00284083 (W 0.00370567) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.195554 ± 0.000645833 (W 0.00133118) | 0.204873 ± 0.00166758 (W 0.0013425) | 0.640381 ± 0.000845011 (W 0.00186926) | · | 🔵 colmat 3.27× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197804 ± 0.00240696 (W 0.00101858) | 0.218543 ± 0.000687047 (W 0.00137666) | 0.691528 ± 0.0015912 (W 0.0026178) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00446 ± 3.60555e-05 (W 3.57099e-05) | 0.00518 ± 1.76163e-05 (W 3.94867e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005889 ± 3.66106e-05 (W 9.17998e-05) | 0.00504 ± 1.1547e-05 (W 9.03172e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017199 ± 0.000159124 (W 0.000212093) | 0.02374 ± 0.000430275 (W 0.000405528) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020069 ± 8.62168e-05 (W 0.000101569) | 0.01972 ± 0.000304155 (W 0.000792117) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042879 ± 0.000396901 (W 0.000656381) | 0.056998 ± 0.000577264 (W 0.000665816) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040139 ± 6.35085e-05 (W 0.000225702) | 0.048258 ± 0.000430558 (W 0.00229222) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072928 ± 0.00125731 (W 0.00137546) | 0.179824 ± 0.000994505 (W 0.00242934) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070688 ± 0.000687205 (W 0.000496678) | 0.096047 ± 0.00238886 (W 0.00257224) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.222143 ± 0.000691689 (W 0.00137122) | 1.52595 ± 0.00460368 (W 0.0443917) | - | 🔵 colmat 6.87× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.437856 ± 0.0060088 (W 0.00343859) | 0.498425 ± 0.00677181 (W 0.00823795) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.95317 ± 0.00215012 (W 0.00544959) | 9.98245 ± 0.0572684 (W 0.311458) | - | 🔵 colmat 10.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.81404 ± 0.00272716 (W 0.0038418) | 3.92128 ± 0.00161114 (W 0.0616534) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.170744 ± 0.0030825 (W 0.00177655) | 0.590721 ± 0.00211493 (W 0.0046674) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.184304 ± 0.00434286 (W 0.00130159) | 0.279542 ± 0.00665019 (W 0.00150737) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.72446 ± 0.0218886 (W 0.0150728) | 22.3666 ± 0.134875 (W 0.0539317) | - | 🔵 colmat 8.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.41763 ± 0.0666274 (W 0.0202904) | 7.97161 ± 0.042505 (W 0.0360477) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.64714 ± 0.00581534 (W 0.00437077) | 35.7888 ± 11.2263 (W 5.7093) | - | 🔵 colmat 21.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.83975 ± 0.00105782 (W 0.0589392) | 8.66519 ± 0.328962 (W 0.184733) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075778 ± 0.0016163 (W 0.00160783) | 1.09296 ± 0.00878898 (W 0.237815) | - | 🔵 colmat 14.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.135095 ± 0.000149366 (W 0.000396692) | 0.236502 ± 0.00901156 (W 0.0108036) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0067 ± 3.4641e-05 (W 2.52032e-05) | 0.00602 ± 9.29157e-05 (W 0.00014792) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00842 ± 3e-05 (W 5.29547e-05) | 0.00728 ± 5.19615e-06 (W 6.90883e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029659 ± 6.65833e-05 (W 3.20936e-05) | 0.028109 ± 0.000202978 (W 3.15626e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035569 ± 0.000171786 (W 6.87255e-05) | 0.031159 ± 0.000180278 (W 0.000105972) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.097477 ± 0.00038553 (W 0.000788841) | 0.080097 ± 0.000854886 (W 0.000768666) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.117937 ± 0.000147208 (W 0.000773767) | 0.089357 ± 0.000106663 (W 0.0014251) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.187674 ± 0.00178032 (W 0.00159051) | 0.217464 ± 0.00069544 (W 0.00106239) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201244 ± 0.000155027 (W 0.00093874) | 0.206643 ± 0.00112022 (W 0.00149479) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.708778 ± 0.00485447 (W 0.00383682) | 2.14382 ± 0.000994049 (W 0.00697067) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.902732 ± 0.00326641 (W 0.00291348) | 1.83608 ± 0.00406347 (W 0.00781573) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.21392 ± 0.00984151 (W 0.00589315) | 12.6462 ± 0.0608684 (W 0.0207876) | - | 🔵 colmat 3.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.08834 ± 0.00578675 (W 0.00611642) | 11.8918 ± 0.027088 (W 0.0184286) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.33291 ± 0.0038773 (W 0.00218886) | 0.829064 ± 0.0051403 (W 0.00334451) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.33703 ± 0.00093321 (W 0.00203029) | 0.541733 ± 0.0043761 (W 0.00419684) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 9.48764 ± 0.0137012 (W 0.0167943) | 32.3773 ± 0.0123389 (W 0.112064) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.59953 ± 0.0401223 (W 0.0668062) | 15.9541 ± 1.28899 (W 1.14897) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.30399 ± 0.0149959 (W 0.00820475) | 10.4652 ± 0.0102952 (W 0.016659) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5614 ± 0.0416396 (W 0.0887298) | 26.4457 ± 0.375125 (W 0.245906) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.237112 ± 0.000961478 (W 0.0013355) | 0.514233 ± 0.00203316 (W 0.00165541) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.408477 ± 0.0206665 (W 0.00191282) | 0.827194 ± 0.013116 (W 0.00381794) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00255 ± 1.52753e-05 (W 1.64317e-05) | 0.00262 ± 2.82902e-05 (W 1.30077e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00222 ± 1.52753e-05 (W 3.27109e-05) | 0.00213 ± 0.00011547 (W 3.2912e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008429 ± 0.000134686 (W 4.9982e-05) | 0.019139 ± 0.000116762 (W 0.000858791) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0076 ± 2.5697e-05 (W 4.98217e-05) | 0.01131 ± 0.000750822 (W 3.05827e-05) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018699 ± 0.000393107 (W 9.54217e-05) | 0.040199 ± 0.0349252 (W 0.0338785) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01785 ± 8.12219e-05 (W 4.80448e-05) | 0.023269 ± 0.000907965 (W 0.00044089) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029879 ± 0.000635793 (W 6.69328e-05) | 0.187974 ± 0.0362642 (W 0.0345446) | - | 🔵 colmat 6.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034189 ± 0.000261598 (W 0.00014639) | 0.048218 ± 0.00121493 (W 0.00102223) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.101537 ± 0.00500818 (W 0.000425822) | 0.33767 ± 0.0286689 (W 0.0435218) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.128106 ± 0.00477573 (W 0.001386) | 0.241132 ± 0.00384126 (W 0.0121941) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.413917 ± 0.00500776 (W 0.00185594) | 1.30975 ± 0.0137745 (W 0.0734648) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.541103 ± 0.0110911 (W 0.00290224) | 1.44434 ± 0.0507717 (W 0.0240829) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 1e-05 (W 1.51658e-05) | 0.00045 ± 1.1547e-05 (W 1.78885e-05) | 0.00036 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00112 ± 1.73205e-05 (W 1.67332e-05) | 0.00099 ± 1e-05 (W 1.48324e-05) | 0.00074 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00188 ± 2.64575e-05 (W 1.73263e-05) | 0.0017 ± 1.73205e-05 (W 2.28035e-05) | 0.00123 ± 1e-05 (W 1.64317e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.53× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00304 ± 1.73205e-05 (W 5.89067e-05) | 0.002859 ± 2e-05 (W 3.54852e-05) | 0.00182 ± 5.7735e-06 (W 1.94936e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.67× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00793 ± 3.56417e-05 (W 0.000111979) | 0.007629 ± 2.09841e-05 (W 7.11491e-05) | 0.00524 ± 1.0504e-05 (W 1.52709e-05) | · | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0194 ± 3.59212e-05 (W 0.000209784) | 0.020259 ± 0.000317296 (W 0.000181064) | 0.02185 ± 0.000977579 (W 0.000205913) | · | 🔵 colmat 1.13× faster than `lapack-mkl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00492 ± 1e-05 (W 3.18936e-05) | 0.00568 ± 1.1547e-05 (W 4.20737e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006779 ± 7.78267e-05 (W 3.08253e-05) | 0.00575 ± 0.000112398 (W 0.000129252) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.016659 ± 8.05005e-05 (W 0.000221557) | 0.024859 ± 0.000132288 (W 0.00028188) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021579 ± 7.23418e-05 (W 8.53481e-05) | 0.019939 ± 0.000102031 (W 0.000235313) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034139 ± 0.000240069 (W 0.000362726) | 0.055458 ± 0.000147309 (W 0.000493295) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049548 ± 0.00023029 (W 0.00167983) | 0.046338 ± 0.0001195 (W 0.00124285) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.057478 ± 0.000251462 (W 0.000534575) | 0.140886 ± 0.00112903 (W 0.00164456) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072568 ± 0.000840972 (W 0.000404898) | 0.093817 ± 0.000628517 (W 0.000985258) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.231013 ± 0.000689014 (W 0.00177266) | 1.12811 ± 0.0106044 (W 0.0200858) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.266962 ± 0.00234101 (W 0.000950152) | 0.457326 ± 0.00355038 (W 0.0106446) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.918791 ± 0.00376458 (W 0.0166813) | 7.70295 ± 0.0982303 (W 0.145211) | - | 🔵 colmat 8.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.07654 ± 0.0167576 (W 0.00235716) | 3.69614 ± 0.0367175 (W 0.0350918) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.013189 ± 0.00015102 (W 8.93493e-05) | 0.028249 ± 0.000176163 (W 0.000281424) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026699 ± 0.000248797 (W 0.000121417) | 0.136625 ± 0.000526308 (W 0.0013132) | - | 🔵 colmat 5.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.063938 ± 0.000770865 (W 0.000147411) | 0.284871 ± 0.000697448 (W 0.00139629) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.122866 ± 0.000612563 (W 0.000492108) | 0.479385 ± 0.00373851 (W 0.00428352) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.433796 ± 0.00126304 (W 0.00180415) | 2.03323 ± 0.0142468 (W 0.0170556) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.8248 ± 0.00324811 (W 0.008414) | 12.3824 ± 0.0450325 (W 0.0428397) | - | 🔵 colmat 6.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.372768 ± 0.0011779 (W 0.00115657) | 1.99567 ± 0.0163251 (W 0.0737708) | - | 🔵 colmat 5.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 5.62662 ± 0.0253836 (W 0.0185217) | 48.5559 ± 0.0669292 (W 0.242868) | - | 🔵 colmat 8.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.44412 ± 0.128677 (W 0.0156889) | 5.63301 ± 0.0704327 (W 0.0116687) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.389838 ± 0.00152427 (W 0.00334423) | 0.439146 ± 0.00108316 (W 0.00397159) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02125 ± 4.64794e-05 (W 9.67693e-05) | 0.035939 ± 0.000160365 (W 0.000165889) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.013899 ± 0.0001 (W 4.95409e-05) | 0.030749 ± 0.000229122 (W 0.000329377) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.054408 ± 0.000942835 (W 0.000615492) | 0.160775 ± 0.000587906 (W 0.0010918) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.050759 ± 0.000316923 (W 0.000107057) | 0.121537 ± 0.000634618 (W 0.00101912) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.106847 ± 0.000337328 (W 0.000296834) | 0.32651 ± 0.0022754 (W 0.0016135) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.129116 ± 0.000407717 (W 0.00094925) | 0.257572 ± 0.00224892 (W 0.00206167) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.210083 ± 0.00154571 (W 0.00223249) | 0.558493 ± 0.00476941 (W 0.00472414) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.260532 ± 0.000904212 (W 0.00121571) | 0.423896 ± 0.00338827 (W 0.00212003) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.6262 ± 0.000414287 (W 0.00240929) | 2.20202 ± 0.00686304 (W 0.00941374) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.9413 ± 0.00334355 (W 0.00374501) | 1.41272 ± 0.00357646 (W 0.00320649) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.40679 ± 0.0341501 (W 0.0146162) | 14.0986 ± 0.107443 (W 0.0545778) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.23528 ± 0.0381875 (W 0.0137945) | 6.59756 ± 0.211002 (W 0.0192719) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.487815 ± 0.00193656 (W 0.00714531) | 2.10255 ± 0.100437 (W 0.0615098) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.64598 ± 0.00200333 (W 0.00339789) | 0.895572 ± 0.000805564 (W 0.0225803) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.9484 ± 0.132084 (W 0.0452573) | 52.1865 ± 0.225023 (W 0.286518) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.4774 ± 0.0641034 (W 0.0247418) | 20.354 ± 2.01194 (W 0.0443717) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.63686 ± 0.0241843 (W 0.0188188) | 5.8475 ± 0.0388546 (W 0.0182021) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 5.64898 ± 0.0057555 (W 0.0366986) | 9.12609 ± 0.179222 (W 0.0142674) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.401177 ± 0.00147127 (W 0.00210291) | 0.455935 ± 0.00183571 (W 0.00416126) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.216823 ± 0.000375109 (W 0.0010944) | 0.336109 ± 0.0306605 (W 0.00305277) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039759 ± 0.000197536 (W 7.58367e-05) | 0.093647 ± 0.000191398 (W 0.000766268) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039829 ± 2.08167e-05 (W 0.000128251) | 0.093707 ± 0.000144684 (W 0.000195755) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.144346 ± 0.000426158 (W 0.000211117) | 0.341449 ± 0.000311256 (W 0.0010142) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.144995 ± 0.000703214 (W 0.000289002) | 0.342629 ± 0.000527352 (W 0.00100347) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.352329 ± 0.00135964 (W 0.00120695) | 0.786775 ± 0.00126342 (W 0.00181622) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.352449 ± 0.000947259 (W 0.00228945) | 0.788576 ± 0.000384539 (W 0.00128293) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.670769 ± 0.00119034 (W 0.00183413) | 1.43992 ± 0.00741434 (W 0.00690908) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.675778 ± 0.00354633 (W 0.00497531) | 1.43909 ± 0.000472864 (W 0.0051666) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.91384 ± 0.00561501 (W 0.00717987) | 6.87165 ± 0.0153995 (W 0.00497613) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.93503 ± 0.0250545 (W 0.00889485) | 6.86782 ± 0.00391923 (W 0.00433803) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 17.4127 ± 0.0811494 (W 0.032167) | 30.4291 ± 0.731489 (W 0.0368901) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 16.0517 ± 0.804345 (W 0.015086) | 30.4811 ± 0.782897 (W 0.0283655) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.564433 ± 0.00111293 (W 0.00358388) | 0.992129 ± 0.00301905 (W 0.00605677) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.567052 ± 0.00434927 (W 0.00692048) | 0.991059 ± 0.0103642 (W 0.00651352) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.9763 ± 0.0243523 (W 0.020657) | 19.5177 ± 0.0498849 (W 0.0346363) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.95 ± 0.0123196 (W 0.0212797) | 19.5411 ± 0.0171383 (W 0.026731) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.86473 ± 0.0108553 (W 0.012549) | 15.5537 ± 0.027067 (W 0.010603) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.85957 ± 0.0053387 (W 0.012235) | 15.5179 ± 0.0334817 (W 0.0207701) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.513374 ± 0.00186973 (W 0.00154608) | 0.940941 ± 0.00572007 (W 0.00101831) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.512914 ± 0.000561902 (W 0.00137707) | 0.942311 ± 0.0016988 (W 0.00359375) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095557 ± 0.000519262 (W 0.000235754) | 0.121596 ± 0.0014087 (W 0.000996273) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096297 ± 0.000637887 (W 0.00107597) | 0.121926 ± 0.000536517 (W 0.0012666) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31156 ± 0.00238968 (W 0.00093803) | 0.598311 ± 0.00102297 (W 0.000751931) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31333 ± 0.00291337 (W 0.00120439) | 0.601471 ± 0.00017088 (W 0.0012435) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63144 ± 0.00367222 (W 0.0020165) | 1.37972 ± 0.000636108 (W 0.00123845) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63546 ± 0.000394525 (W 0.00206549) | 1.38682 ± 0.000735709 (W 0.00167365) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12733 ± 0.00164151 (W 0.00251088) | 1.81168 ± 0.00315216 (W 0.00668415) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.12945 ± 0.0047472 (W 0.00299941) | 1.82529 ± 0.00351862 (W 0.00569481) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.39061 ± 0.00887202 (W 0.00658827) | 8.43888 ± 0.0172993 (W 0.0135714) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.39858 ± 0.0262838 (W 0.0118095) | 8.44853 ± 0.0144287 (W 0.00763559) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.573 ± 0.702333 (W 0.0458023) | 37.0794 ± 0.0590988 (W 0.0231727) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 22.4983 ± 0.765147 (W 0.032541) | 37.158 ± 0.0158628 (W 0.0999796) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.782825 ± 0.00395073 (W 0.00303506) | 1.35763 ± 0.00749224 (W 0.00389947) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.785515 ± 0.00351288 (W 0.00426527) | 1.37333 ± 0.00424745 (W 0.00461063) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.8151 ± 0.0353978 (W 0.036083) | 25.3465 ± 0.00495688 (W 0.0330788) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 17.9294 ± 0.0627679 (W 0.0216624) | 25.4373 ± 0.0364421 (W 0.0346893) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 13.7764 ± 0.0166767 (W 0.0117854) | 21.4545 ± 0.0107577 (W 0.0267567) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 13.9496 ± 0.0166048 (W 0.0260435) | 21.59 ± 0.0940938 (W 0.028897) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.728707 ± 0.00273787 (W 0.001678) | 1.32225 ± 0.00324665 (W 0.00435763) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.734887 ± 0.00171632 (W 0.00223497) | 1.33639 ± 0.00396887 (W 0.00386229) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041808 ± 9.84226e-05 (W 0.000219593) | 0.075208 ± 0.000151767 (W 0.000158611) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.042078 ± 0.000135537 (W 0.000780775) | 0.075798 ± 0.000168306 (W 0.000928287) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114077 ± 0.000325935 (W 0.000375335) | 0.31955 ± 0.00018735 (W 0.000942032) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.121507 ± 0.000442919 (W 0.000466709) | 0.32043 ± 0.00096241 (W 0.000968994) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227003 ± 0.00137438 (W 0.00116211) | 0.751207 ± 0.001523 (W 0.00123682) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.228463 ± 0.00107714 (W 0.00123393) | 0.750996 ± 0.00129894 (W 0.00106887) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.399178 ± 0.00140872 (W 0.00226345) | 1.43498 ± 0.00102562 (W 0.00211466) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.402467 ± 0.0019272 (W 0.00186206) | 1.43708 ± 0.00269841 (W 0.00151603) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.40355 ± 0.00819482 (W 0.00436613) | 4.40318 ± 0.0289761 (W 0.00823113) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.40994 ± 0.0097279 (W 0.00488728) | 4.38533 ± 0.00758109 (W 0.0113594) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.17533 ± 0.0296048 (W 0.00661695) | 16.0337 ± 0.305493 (W 0.0246248) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.05067 ± 0.0263427 (W 0.0118197) | 15.9916 ± 0.145505 (W 0.0238056) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.187684 ± 0.000404933 (W 0.000915451) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.926421 ± 0.00114692 (W 0.00157521) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.1674 ± 0.0160185 (W 0.00417947) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.32114 ± 0.0191337 (W 0.0109449) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.8331 ± 0.0684494 (W 0.0208112) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 150.418 ± 0.129724 (W 0.0544452) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00507 ± 0.000149778 (W 0.000182975) | 0.0045 ± 2.64575e-05 (W 9.04168e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00522 ± 9.0185e-05 (W 0.000169027) | 0.00455 ± 2.88675e-05 (W 3.70135e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.011959 ± 8.7409e-05 (W 0.000165171) | 0.011689 ± 0.000130309 (W 0.00014093) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.013019 ± 0.000155275 (W 0.00020924) | 0.0115 ± 6.78994e-05 (W 0.000117891) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024959 ± 7.15565e-05 (W 0.00031313) | 0.024479 ± 4.50925e-05 (W 0.00014639) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.026189 ± 0.000220303 (W 0.000298088) | 0.0243 ± 7.00024e-05 (W 0.000165922) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043688 ± 8.38272e-05 (W 0.000490618) | 0.041338 ± 0.000228423 (W 0.000340615) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.043789 ± 0.000427707 (W 0.000699529) | 0.041399 ± 0.000187351 (W 0.000254716) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.239203 ± 0.000154306 (W 0.00126605) | 0.241322 ± 0.00206541 (W 0.00203758) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.241292 ± 0.000958299 (W 0.00113964) | 0.243632 ± 0.00220473 (W 0.00333902) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.68611 ± 0.0114589 (W 0.00605597) | 1.91653 ± 0.0049678 (W 0.00455357) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.68479 ± 0.0319211 (W 0.00629065) | 1.91711 ± 0.0385269 (W 0.00443841) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.080678 ± 0.0014954 (W 0.00205648) | 0.074928 ± 0.000152513 (W 0.00143246) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.082218 ± 0.00154557 (W 0.00202289) | 0.075438 ± 0.000587736 (W 0.0013234) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.71701 ± 0.0138954 (W 0.00793236) | 3.61844 ± 0.02445 (W 0.0115118) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.72191 ± 0.00543736 (W 0.00699358) | 3.6117 ± 0.106818 (W 0.0947542) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00369 ± 2.64575e-05 (W 4.96991e-05) | 0.00394 ± 4.10731e-05 (W 2.07364e-05) | 0.00711 ± 6.87047e-05 (W 4.70128e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00478 ± 8.66025e-05 (W 5.88065e-05) | 0.00501 ± 4e-05 (W 4.27575e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01441 ± 8.01686e-05 (W 5.1139e-05) | 0.016269 ± 0.000527039 (W 0.000582624) | 0.022999 ± 0.000199525 (W 4.77839e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016209 ± 3.60555e-05 (W 9.51331e-05) | 0.0192 ± 0.000124741 (W 0.000640876) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02729 ± 0.000198747 (W 0.00018965) | 0.036679 ± 1.48436e-05 (W 0.000510435) | 0.051209 ± 5.07642e-05 (W 0.000871428) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031989 ± 0.000237978 (W 0.000187936) | 0.046828 ± 0.000270623 (W 0.00126871) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049879 ± 0.000305996 (W 0.000354317) | 0.070808 ± 0.000944299 (W 0.00242549) | 0.093617 ± 0.000120554 (W 0.000204255) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.056978 ± 5.2915e-05 (W 0.000219916) | 0.083148 ± 0.00100127 (W 0.00173457) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.190704 ± 0.000266271 (W 0.00136274) | 0.387048 ± 0.00218836 (W 0.0110126) | 0.195094 ± 0.000566072 (W 0.0014881) | 🔵 colmat 2.03× faster than `faer` | · |  |
| `lu/n256/b1 [api-inclusive]` | 0.379318 ± 0.00172549 (W 0.00113383) | 0.406177 ± 0.00316387 (W 0.00867734) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.788195 ± 0.00356648 (W 0.00254587) | 1.79233 ± 0.0308634 (W 0.0503776) | 1.00951 ± 0.000712727 (W 0.00277732) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 1.58096 ± 0.00769744 (W 0.00372798) | 1.88135 ± 0.010071 (W 0.0189738) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111207 ± 0.000476634 (W 0.000363168) | 0.212813 ± 0.000935265 (W 0.0014202) | 0.164715 ± 0.00102033 (W 0.000852546) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128916 ± 0.000602578 (W 0.000766922) | 0.228783 ± 0.000936835 (W 0.00179948) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.01909 ± 0.00833147 (W 0.00531807) | 3.6589 ± 0.00658642 (W 0.00517856) | 7.20741 ± 0.0141514 (W 0.0090672) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.21527 ± 0.00850536 (W 0.00892069) | 3.90013 ± 0.00878882 (W 0.00993205) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.54789 ± 0.00188446 (W 0.00815739) | 2.73638 ± 0.284962 (W 0.252633) | 2.9626 ± 0.00102915 (W 0.0070893) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.77757 ± 0.00550963 (W 0.00424606) | 2.73908 ± 0.107806 (W 0.161494) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.059149 ± 0.000468039 (W 0.000221991) | 0.089047 ± 0.00974528 (W 0.0137206) | 0.140446 ± 0.000651258 (W 0.0020671) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071668 ± 0.000260832 (W 0.000309249) | 0.102077 ± 0.00236243 (W 0.0162236) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006609 ± 0.000278407 (W 2.72268e-05) | 0.006 ± 0.000149923 (W 2.91548e-05) | 0.016689 ± 0.000112947 (W 5.06784e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007439 ± 6.67108e-05 (W 6.37824e-05) | 0.00711 ± 0.00033205 (W 7.6885e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.029649 ± 3.4641e-05 (W 0.000113707) | 0.027959 ± 7.02377e-05 (W 4.6478e-05) | 0.128006 ± 0.000171561 (W 0.00107909) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 4.32× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031889 ± 0.000346458 (W 5.80517e-05) | 0.030799 ± 0.000496421 (W 7.91833e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100067 ± 0.00138508 (W 0.000506876) | 0.079567 ± 0.000115976 (W 8.2148e-05) | 0.431756 ± 0.000857671 (W 0.00108697) | 🔴 colmat 1.26× slower than `faer` | 🔵 colmat 4.31× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109437 ± 0.000545674 (W 0.00153812) | 0.088157 ± 0.000335112 (W 9.96258e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.190624 ± 0.0170763 (W 0.000975113) | 0.212253 ± 0.000263079 (W 0.00174778) | 1.03472 ± 0.000410041 (W 0.00179751) | · | 🔵 colmat 5.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.184234 ± 0.000948246 (W 0.00113214) | 0.191774 ± 0.00087489 (W 0.00107258) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.718217 ± 0.0209208 (W 0.00241057) | 1.94533 ± 0.00211093 (W 0.00586546) | 8.79569 ± 0.00937385 (W 0.00970434) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 12.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.840874 ± 0.00249708 (W 0.00282031) | 1.74355 ± 0.00448 (W 0.00497166) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.45227 ± 0.0177861 (W 0.00301515) | 10.7584 ± 0.0291902 (W 0.0140946) | 70.3692 ± 0.00655125 (W 0.0470811) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 20.38× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.84675 ± 0.0235305 (W 0.0106883) | 9.87153 ± 0.0243825 (W 0.0172862) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.269602 ± 0.000718088 (W 0.0010962) | 0.532153 ± 0.00710223 (W 0.00248784) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.283531 ± 0.000303535 (W 0.00132464) | 0.486305 ± 0.00127665 (W 0.00323669) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.75672 ± 0.0260643 (W 0.0176811) | 10.2963 ± 0.0131804 (W 0.0292193) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.24464 ± 0.0128993 (W 0.0191905) | 9.69256 ± 0.018048 (W 0.0227178) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.99968 ± 0.0468634 (W 0.00691752) | 23.2411 ± 0.0231821 (W 0.109745) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.31878 ± 0.0157516 (W 0.011767) | 20.7413 ± 0.147476 (W 0.128505) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32413 ± 0.00300247 (W 0.00126638) | 0.757247 ± 0.000104484 (W 0.00233754) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31717 ± 0.00205482 (W 0.00267505) | 0.684218 ± 0.00513613 (W 0.00131874) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00165 ± 0.000137588 (W 1.71814e-05) | 0.00167 ± 0.000210079 (W 1.94936e-05) | 0.00202 ± 2.51661e-05 (W 4.60435e-05) | · | 🔵 colmat 1.22× faster than `lapack-mkl` (marginal: spread 0.70 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 1e-05 (W 2.48998e-05) | 0.00229 ± 0.000111505 (W 3.03315e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00576 ± 0.000240208 (W 2.16795e-05) | 0.00879 ± 0.000750622 (W 2.56944e-05) | 0.008 ± 0.000280554 (W 4.83032e-05) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00746 ± 2.82902e-05 (W 5.93397e-05) | 0.0101 ± 0.000727159 (W 4.8859e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01492 ± 0.000110817 (W 0.000101505) | 0.01923 ± 0.0015345 (W 0.00028305) | 0.023179 ± 0.000114849 (W 0.000102656) | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 1.55× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01756 ± 0.000115717 (W 6.18086e-05) | 0.023099 ± 0.000685055 (W 0.000652219) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024919 ± 0.000349543 (W 0.000157297) | 0.038968 ± 0.00152015 (W 0.00196591) | 0.057688 ± 0.000295691 (W 0.000196469) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030109 ± 0.000109697 (W 0.000114316) | 0.048219 ± 0.00121311 (W 0.00144595) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.085547 ± 0.00135104 (W 0.00101247) | 0.172085 ± 0.00284819 (W 0.00851821) | 0.169325 ± 0.00384501 (W 0.00533423) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.104757 ± 0.000595343 (W 0.000492688) | 0.191214 ± 0.00161233 (W 0.0137028) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.373248 ± 0.00255815 (W 0.00143928) | 0.566712 ± 0.0128291 (W 0.0282324) | 0.966599 ± 0.0182846 (W 0.0162774) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.437806 ± 0.00028589 (W 0.00194238) | 0.652409 ± 0.0122637 (W 0.0233346) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1.52753e-05 (W 2.44949e-05) | 0.00051 ± 1e-05 (W 1.30384e-05) | 0.00033 ± 0 (W 1.64317e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.73× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00124 ± 1.52753e-05 (W 1.78885e-05) | 0.00113 ± 1e-05 (W 1.30384e-05) | 0.00069 ± 1.1547e-05 (W 1.78885e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00204 ± 1.73205e-05 (W 2.16795e-05) | 0.00189 ± 1.1547e-05 (W 1.28919e-05) | 0.00115 ± 0 (W 2.50998e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.77× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0035 ± 3.51188e-05 (W 4.89898e-05) | 0.00328 ± 1e-05 (W 5.40574e-05) | 0.00171 ± 0 (W 2.38747e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 2.05× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00867 ± 9.23598e-05 (W 8.03635e-05) | 0.00845 ± 6.05007e-05 (W 8.40964e-05) | 0.00499 ± 2.08167e-05 (W 1.61617e-05) | · | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.022879 ± 0.00102901 (W 0.000879978) | 0.023549 ± 0.000325054 (W 0.000177085) | 0.020379 ± 0.000790506 (W 0.000305868) | · | 🔴 colmat 1.12× slower than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00441 ± 1.0504e-05 (W 2.55773e-05) | 0.00427 ± 2.51661e-05 (W 2.95669e-05) | 0.00715 ± 5.56507e-05 (W 6.28427e-05) | · | 🔵 colmat 1.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00549 ± 4.6694e-05 (W 4.23816e-05) | 0.00523 ± 2.08167e-05 (W 5.41683e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01529 ± 7.81025e-05 (W 9.65987e-05) | 0.01681 ± 9.72471e-05 (W 0.000132379) | 0.022659 ± 6.1403e-05 (W 0.000103722) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01748 ± 0.000100167 (W 7.4507e-05) | 0.019109 ± 0.000172917 (W 0.000573361) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029209 ± 9.84886e-05 (W 0.000176975) | 0.035329 ± 6.55744e-05 (W 0.000886764) | 0.050438 ± 7.63763e-05 (W 0.000105296) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.041169 ± 0.000212838 (W 0.000351853) | 0.044849 ± 0.00040813 (W 0.00164912) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051439 ± 0.000216472 (W 0.00029983) | 0.066298 ± 0.0015494 (W 0.00183653) | 0.092767 ± 0.000220107 (W 0.00133661) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.056539 ± 0.000289995 (W 0.000231338) | 0.077418 ± 0.00106473 (W 0.0020079) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.177795 ± 0.000855465 (W 0.00109717) | 0.351199 ± 0.000912798 (W 0.00854377) | 0.188494 ± 0.00129894 (W 0.00180578) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.378558 ± 0.00339994 (W 0.00217184) | 0.365168 ± 0.00465539 (W 0.00809812) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.718747 ± 0.00391162 (W 0.00302499) | 1.57789 ± 0.0348584 (W 0.0610334) | 1.00144 ± 0.0113549 (W 0.00336912) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55171 ± 0.00881773 (W 0.0049647) | 1.66991 ± 0.0084493 (W 0.0266363) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00573 ± 0.00010504 (W 3.72988e-05) | 0.021379 ± 0.000273922 (W 0.000361059) | 0.0071 ± 5.68624e-05 (W 5.95919e-05) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.0207 ± 0.000168049 (W 6.55538e-05) | 0.095347 ± 0.000317857 (W 0.000934436) | 0.035499 ± 0.000141067 (W 6.10737e-05) | 🔵 colmat 4.61× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.052249 ± 0.000320094 (W 0.000117713) | 0.190054 ± 0.000863964 (W 0.00165266) | 0.109147 ± 0.000668102 (W 0.001019) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107057 ± 0.000104083 (W 0.000213463) | 0.276632 ± 0.00163766 (W 0.00207023) | 0.118786 ± 0.000422801 (W 0.00146141) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `qr_factor/n256/b1` | 0.383068 ± 0.00445165 (W 0.00159996) | 0.824834 ± 0.00935125 (W 0.00709169) | 0.383358 ± 0.00147093 (W 0.00160736) | 🔵 colmat 2.15× faster than `faer` | · |  |
| `qr_factor/n512/b1` | 1.62602 ± 0.00282255 (W 0.00290227) | 2.52735 ± 0.0088959 (W 0.0094184) | 2.21989 ± 0.00494596 (W 0.00497154) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30683 ± 0.00130124 (W 0.00126948) | 0.526344 ± 0.0038547 (W 0.00202753) | 0.226063 ± 0.000669029 (W 0.00162621) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 4.92392 ± 0.00606644 (W 0.00410906) | 8.17145 ± 0.0323621 (W 0.0138185) | 6.71844 ± 0.00731411 (W 0.0338854) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.94064 ± 0.00154272 (W 0.00470393) | 3.04481 ± 0.0110636 (W 0.00502683) | 6.86377 ± 0.0143332 (W 0.00582012) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.127476 ± 0.000221133 (W 0.000376191) | 0.156605 ± 0.00162543 (W 0.000921775) | 0.232672 ± 0.000330631 (W 0.00124969) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01125 ± 9.96009e-05 (W 3.55992e-05) | 0.028769 ± 0.000190788 (W 0.000282686) | 0.0141 ± 4.52806e-05 (W 0.000101594) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012639 ± 0.00013 (W 4.17888e-05) | 0.03039 ± 0.000402592 (W 0.000156589) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042639 ± 2.13776e-05 (W 0.00018131) | 0.114886 ± 0.000946536 (W 0.000738436) | 0.061648 ± 0.000205994 (W 0.000198293) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.046968 ± 0.000242838 (W 0.000130703) | 0.119547 ± 0.000953756 (W 0.000449735) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.091237 ± 5.85947e-05 (W 0.000108858) | 0.228312 ± 0.00125577 (W 0.00186241) | 0.160285 ± 0.000497594 (W 0.000923239) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.121116 ± 0.000292268 (W 0.00081392) | 0.254302 ± 0.000268514 (W 0.00224761) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.177744 ± 0.00082801 (W 0.0015935) | 0.343919 ± 0.00169041 (W 0.00129326) | 0.213183 ± 0.000590254 (W 0.00134382) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.244903 ± 0.00111662 (W 0.00143981) | 0.405357 ± 0.0020231 (W 0.00228125) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.575462 ± 0.00317835 (W 0.00165101) | 1.0001 ± 0.00313803 (W 0.00360928) | 1.01972 ± 0.00362582 (W 0.00341915) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.883302 ± 0.00330443 (W 0.00542315) | 1.3104 ± 0.00456231 (W 0.0041915) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.77192 ± 0.0123548 (W 0.00476619) | 3.65469 ± 0.0182462 (W 0.00786202) | 6.19635 ± 0.0448312 (W 0.00806948) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.96495 ± 0.0108088 (W 0.00738124) | 4.59027 ± 0.180786 (W 0.0117639) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.398168 ± 0.00165676 (W 0.0019193) | 0.612101 ± 0.00295273 (W 0.00246431) | 0.437637 ± 0.00114675 (W 0.00160247) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.585152 ± 0.00224514 (W 0.00259329) | 0.804304 ± 0.0202179 (W 0.0179767) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.97637 ± 0.137532 (W 0.0135738) | 11.8664 ± 0.0345304 (W 0.0350002) | 15.3484 ± 0.0872531 (W 0.0412001) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 12.0376 ± 0.0156097 (W 0.013569) | 12.6634 ± 1.94447 (W 0.627501) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.13094 ± 0.00101448 (W 0.005786) | 3.25069 ± 0.00651348 (W 0.00690966) | 7.53514 ± 0.00545467 (W 0.00964404) | · | 🔵 colmat 2.41× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.45174 ± 0.00247903 (W 0.00326544) | 3.62276 ± 0.0737504 (W 0.0127923) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.140226 ± 0.00114939 (W 0.000333729) | 0.170365 ± 0.00043062 (W 0.00117739) | 0.257611 ± 0.00085051 (W 0.00103284) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.153706 ± 0.000793587 (W 0.000806772) | 0.187424 ± 0.00150998 (W 0.00100907) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039829 ± 0.000228692 (W 0.0001096) | 0.094747 ± 9.50438e-05 (W 0.000850218) | 0.037219 ± 0.000115326 (W 8.36014e-05) | 🔵 colmat 2.38× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039959 ± 0.000248255 (W 9.1538e-05) | 0.095017 ± 8.88819e-05 (W 9.82344e-05) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145175 ± 0.000612563 (W 0.00032964) | 0.355319 ± 0.000951753 (W 0.000993041) | 0.163765 ± 0.000462313 (W 0.00103313) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146055 ± 0.000326037 (W 0.000305312) | 0.355479 ± 0.000944475 (W 0.00123404) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357799 ± 0.00182929 (W 0.000639394) | 0.789845 ± 0.00124832 (W 0.000894197) | 0.376248 ± 0.00157138 (W 0.000986147) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.359389 ± 0.00125449 (W 0.000941681) | 0.785935 ± 0.000715472 (W 0.00114711) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.659129 ± 0.00139099 (W 0.00188624) | 1.39253 ± 0.00230675 (W 0.00463951) | 0.703678 ± 0.00212586 (W 0.00129314) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.664069 ± 0.000713606 (W 0.0019592) | 1.39525 ± 0.000249039 (W 0.00353402) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.83478 ± 0.00241071 (W 0.00494294) | 6.77331 ± 0.0206028 (W 0.0131296) | 3.90209 ± 0.00810669 (W 0.00345717) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.83738 ± 0.00429319 (W 0.00793554) | 6.75458 ± 0.00924911 (W 0.00957339) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.0526 ± 0.0433446 (W 0.0317967) | 28.5543 ± 0.333375 (W 0.025963) | 18.0973 ± 0.0130908 (W 0.0249915) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 14.0094 ± 0.06886 (W 0.0255654) | 28.4632 ± 0.465724 (W 0.0193145) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.513634 ± 0.00103254 (W 0.00218774) | 0.934241 ± 0.00368185 (W 0.00214068) | 0.529924 ± 0.00281813 (W 0.00309125) | 🔵 colmat 1.82× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.514664 ± 0.00105874 (W 0.00151032) | 0.93772 ± 0.00196734 (W 0.00462847) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.84844 ± 0.0453071 (W 0.0149264) | 15.524 ± 0.0570126 (W 0.0129985) | 12.8536 ± 0.403262 (W 0.0424667) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.80366 ± 0.00797229 (W 0.00762023) | 15.5723 ± 0.10979 (W 0.0268802) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.8385 ± 0.0152264 (W 0.0244635) | 19.6516 ± 0.0491488 (W 0.0472369) | 61.5708 ± 0.137112 (W 0.050225) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 4.80× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.8668 ± 0.00590354 (W 0.0213923) | 19.6345 ± 1.34245 (W 0.0232129) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.562252 ± 0.00156449 (W 0.00400443) | 0.984039 ± 0.00362179 (W 0.00288483) | 1.35835 ± 0.00317152 (W 0.0049267) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.561402 ± 0.00182504 (W 0.00304467) | 0.977909 ± 0.00767539 (W 0.00376765) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.099137 ± 0.00200525 (W 0.000317994) | 0.123106 ± 0.00178197 (W 0.00124927) | 0.116487 ± 0.000425312 (W 0.00108497) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096537 ± 0.00245147 (W 0.000201916) | 0.123336 ± 0.000255147 (W 0.000277525) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.3121 ± 0.00616252 (W 0.00207441) | 0.6267 ± 0.0009105 (W 0.00104241) | 0.419527 ± 0.000832915 (W 0.00180106) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.3125 ± 0.00413254 (W 0.00129323) | 0.63077 ± 0.00255936 (W 0.000958602) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.634031 ± 0.000575057 (W 0.00181117) | 1.37756 ± 0.000591422 (W 0.00114046) | 0.883853 ± 0.00112186 (W 0.00337604) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63515 ± 0.00270269 (W 0.00135802) | 1.38738 ± 0.000639479 (W 0.00162708) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11057 ± 0.0030535 (W 0.00358183) | 1.7932 ± 0.00578591 (W 0.00748167) | 1.66681 ± 0.00169665 (W 0.00460658) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11238 ± 0.00182501 (W 0.00329781) | 1.80663 ± 0.00332786 (W 0.00800718) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.30865 ± 0.0128344 (W 0.00796333) | 8.36322 ± 0.00828604 (W 0.00983368) | 8.1622 ± 0.0319983 (W 0.0081551) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.30749 ± 0.0165623 (W 0.0105343) | 8.3628 ± 0.0327749 (W 0.00815747) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.4691 ± 0.0588301 (W 0.0359185) | 35.1851 ± 0.442133 (W 0.025262) | 44.1289 ± 0.186559 (W 0.126015) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 20.4843 ± 0.0784497 (W 0.0270092) | 35.1804 ± 0.0433773 (W 0.157026) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.733147 ± 0.00239558 (W 0.00263833) | 1.32623 ± 0.00399239 (W 0.00335114) | 1.15192 ± 0.00159827 (W 0.00347661) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.743887 ± 0.00194035 (W 0.00350118) | 1.3439 ± 0.000461628 (W 0.0105345) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 13.8338 ± 0.04469 (W 0.0205502) | 21.4051 ± 0.0403297 (W 0.0224211) | 29.4738 ± 0.503675 (W 0.064309) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 13.8857 ± 0.0147745 (W 0.020903) | 21.5179 ± 0.0435691 (W 0.0342605) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.7911 ± 0.0388962 (W 0.0233045) | 25.4929 ± 0.0274368 (W 0.033828) | 76.3354 ± 0.0643366 (W 0.0472435) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.942 ± 0.0111606 (W 0.0410604) | 25.5687 ± 0.040617 (W 0.0295103) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.778165 ± 0.00478474 (W 0.00466669) | 1.3615 ± 0.00264681 (W 0.00320914) | 1.99511 ± 0.00677104 (W 0.00559955) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.789065 ± 0.0042982 (W 0.00312328) | 1.37248 ± 0.00307371 (W 0.00489899) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041719 ± 0.000240639 (W 0.000217035) | 0.075348 ± 5.7735e-05 (W 0.000936037) | 0.067678 ± 0.000271846 (W 0.000662827) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.042149 ± 0.000257164 (W 0.000158408) | 0.075478 ± 0.000223451 (W 0.000123795) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.115326 ± 0.00051873 (W 0.00053047) | 0.31913 ± 0.000854927 (W 0.000763269) | 0.176445 ± 0.000746291 (W 0.000731419) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.121636 ± 8.3865e-05 (W 0.000556389) | 0.31976 ± 0.000216564 (W 0.000724755) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227303 ± 0.000723395 (W 0.00260553) | 0.750907 ± 0.000882904 (W 0.00118114) | 0.383738 ± 0.000635164 (W 0.00128778) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.229193 ± 0.0011582 (W 0.00126559) | 0.751777 ± 0.00203082 (W 0.00136985) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.393928 ± 0.000896715 (W 0.00176045) | 1.43404 ± 0.0014685 (W 0.0023387) | 0.705138 ± 0.00203914 (W 0.00269861) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.395707 ± 0.00163621 (W 0.0026126) | 1.4361 ± 0.00373677 (W 0.00541115) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.37999 ± 0.00312609 (W 0.00106919) | 4.36272 ± 0.0188595 (W 0.00601609) | 3.10425 ± 0.00206762 (W 0.0052181) | 🔵 colmat 3.16× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.37525 ± 0.00283671 (W 0.00298479) | 4.33714 ± 0.0208198 (W 0.0152866) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.04297 ± 0.0143473 (W 0.00584114) | 15.1674 ± 0.0205882 (W 0.01208) | 13.6846 ± 0.068622 (W 0.0148361) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.94412 ± 0.0648783 (W 0.0109474) | 15.1595 ± 0.0548177 (W 0.0162994) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203073 ± 0.00018037 (W 0.000778982) | - | 0.205954 ± 5.48361e-05 (W 0.000860539) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.913142 ± 0.00132011 (W 0.00159886) | - | 1.19937 ± 0.00132243 (W 0.00073414) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.00717 ± 0.00441173 (W 0.00261755) | - | 3.61235 ± 0.0053926 (W 0.00441703) | - | 🔵 colmat 1.20× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.13503 ± 0.0299022 (W 0.00435656) | - | 6.76838 ± 0.0369036 (W 0.00968446) | - | 🔵 colmat 1.32× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2066 ± 0.0761287 (W 0.0196804) | - | 26.9413 ± 0.0861829 (W 0.0165533) | - | 🔵 colmat 1.21× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 152.739 ± 0.324212 (W 0.0547432) | - | 321.004 ± 0.62851 (W 0.330724) | - | 🔵 colmat 2.10× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004649 ± 0.00011537 (W 8.1892e-05) | 0.00455 ± 3.60555e-05 (W 6.88636e-05) | 0.026309 ± 0.000341223 (W 0.00100801) | · | 🔵 colmat 5.66× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.004799 ± 3.23574e-05 (W 0.000139356) | 0.00447 ± 2.08167e-05 (W 5.38906e-05) | 0.00778 ± 3.78594e-05 (W 1.52709e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.012459 ± 6.65833e-05 (W 0.000153305) | 0.011809 ± 7.23418e-05 (W 0.000194436) | 0.030409 ± 0.000460036 (W 0.000868936) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.011979 ± 0.000286409 (W 0.000164625) | 0.011819 ± 0.000156174 (W 0.000203937) | 0.025109 ± 0.000141067 (W 0.000266774) | · | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024569 ± 9.81495e-05 (W 0.000199081) | 0.024179 ± 0.000241868 (W 0.000196044) | 0.081907 ± 0.00128534 (W 0.00530903) | · | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02466 ± 0.000183195 (W 0.000288132) | 0.024139 ± 0.000250121 (W 0.000233868) | 0.049048 ± 0.000320468 (W 0.000624929) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043439 ± 0.000166433 (W 0.000224012) | 0.042179 ± 0.000218251 (W 0.000378806) | 0.275571 ± 0.000815994 (W 0.00568876) | · | 🔵 colmat 6.34× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042669 ± 0.000120139 (W 0.000430696) | 0.042318 ± 0.000502584 (W 0.000295415) | 0.093427 ± 0.00101 (W 0.000588388) | · | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.237272 ± 0.00237076 (W 0.00156399) | 0.241282 ± 0.00137767 (W 0.0018398) | 1.33875 ± 0.00425554 (W 0.00523945) | · | 🔵 colmat 5.64× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.239583 ± 0.000538424 (W 0.00106261) | 0.243483 ± 0.00387399 (W 0.00155003) | 0.63389 ± 0.000118955 (W 0.0044594) | · | 🔵 colmat 2.65× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.66179 ± 0.0224899 (W 0.00352204) | 1.85474 ± 0.0309464 (W 0.00746122) | 10.9469 ± 0.0365288 (W 0.0204928) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 6.59× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.6199 ± 0.0247961 (W 0.00537646) | 1.84926 ± 0.00568306 (W 0.0055803) | 3.96408 ± 0.0131549 (W 0.0122897) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.105006 ± 0.00127326 (W 0.00142564) | 0.098327 ± 0.00240044 (W 0.00146496) | 0.286801 ± 0.00269934 (W 0.00533763) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 2.73× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.099997 ± 0.00196924 (W 0.000609385) | 0.097897 ± 0.00199615 (W 0.000705843) | 0.205614 ± 0.000473716 (W 0.00105531) | · | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.44067 ± 0.0073499 (W 0.00347372) | 4.4492 ± 0.0555691 (W 0.0147147) | 9.26547 ± 0.982052 (W 0.0268795) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.43566 ± 0.00725015 (W 0.00406288) | 4.41184 ± 0.0515817 (W 0.0151261) | 8.62503 ± 0.0362544 (W 0.0130165) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.009279 ± 4.74377e-05 (W 5.91718e-05) | 0.00683 ± 2.5632e-05 (W 3.22211e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010809 ± 2.0664e-05 (W 6.67705e-05) | 0.00752 ± 3.56417e-05 (W 5.96087e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037349 ± 0.000450408 (W 0.000391097) | 0.030869 ± 0.000265016 (W 0.00012522) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038459 ± 0.000210801 (W 0.000718074) | 0.030639 ± 0.000205508 (W 0.000203544) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.078767 ± 0.000232006 (W 0.000577413) | 0.078908 ± 0.000290918 (W 0.00103247) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118756 ± 0.00109382 (W 0.0010588) | 0.078388 ± 0.00107238 (W 0.00189365) | - | 🔴 colmat 1.51× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131026 ± 0.00040129 (W 0.000631324) | 0.367219 ± 0.000761223 (W 0.00313861) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.214483 ± 0.000508387 (W 0.00150299) | 0.180984 ± 0.00301 (W 0.00369505) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.488465 ± 0.000947843 (W 0.00233308) | 2.87552 ± 0.0328014 (W 0.0851179) | - | 🔵 colmat 5.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.888432 ± 0.00709337 (W 0.00223588) | 1.19317 ± 0.00919003 (W 0.00960031) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.17982 ± 0.00937691 (W 0.00667103) | 11.0335 ± 0.330928 (W 0.370566) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.78713 ± 0.0105908 (W 0.00927347) | 5.01743 ± 0.0243539 (W 0.0698899) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.347869 ± 0.000880682 (W 0.00133412) | 0.878123 ± 0.0473766 (W 0.00654257) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.374908 ± 0.00113318 (W 0.00165592) | 0.461346 ± 0.0053677 (W 0.00320393) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.62274 ± 0.0452563 (W 0.0319067) | 41.8181 ± 0.183941 (W 0.137992) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9911 ± 0.0453001 (W 0.0215575) | 17.3736 ± 0.0232262 (W 0.0382357) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.59879 ± 0.00387968 (W 0.0122932) | 40.4937 ± 9.23125 (W 7.29189) | - | 🔵 colmat 8.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 7.84297 ± 0.0144103 (W 0.022669) | 13.1585 ± 1.4451 (W 0.904321) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163255 ± 0.000279321 (W 0.00102839) | 0.755156 ± 0.2447 (W 0.258834) | - | 🔵 colmat 4.63× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.230433 ± 0.000635531 (W 0.00134483) | 0.30397 ± 0.0042735 (W 0.0329861) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0101 ± 9.84226e-05 (W 6.43529e-05) | 0.00922 ± 3.09892e-05 (W 5.62965e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012979 ± 2.64575e-05 (W 5.74917e-05) | 0.010429 ± 4.6694e-05 (W 4.2241e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.065468 ± 0.000480451 (W 0.000335783) | 0.055488 ± 0.000176438 (W 0.000145194) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076507 ± 0.000399925 (W 0.000386412) | 0.060168 ± 0.000100167 (W 0.000268645) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163325 ± 0.00173702 (W 0.000647511) | 0.174264 ± 0.000311288 (W 0.00032069) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222713 ± 0.00139608 (W 0.000900655) | 0.175705 ± 0.000265236 (W 0.000525435) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.263341 ± 0.00269668 (W 0.00106569) | 0.543013 ± 0.00085773 (W 0.00233433) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.364728 ± 0.000952838 (W 0.00172258) | 0.509355 ± 0.00393425 (W 0.0046087) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.16696 ± 0.00423515 (W 0.00295502) | 4.41304 ± 0.0371569 (W 0.00692966) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.57767 ± 0.00440862 (W 0.00583445) | 4.13137 ± 0.0808436 (W 0.00715445) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.56234 ± 0.0235067 (W 0.0104091) | 19.1021 ± 0.0124499 (W 0.0232562) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.18444 ± 0.0253996 (W 0.01304) | 18.2022 ± 0.752265 (W 0.00732235) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.561643 ± 0.00136863 (W 0.00273216) | 1.86108 ± 0.0130991 (W 0.0150944) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.592601 ± 0.00484086 (W 0.00282547) | 1.19588 ± 0.00926429 (W 0.0032688) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 21.2279 ± 0.00889912 (W 0.0318212) | 56.7249 ± 0.18541 (W 0.0631798) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.9865 ± 0.0765327 (W 0.0374087) | 34.0254 ± 0.0742438 (W 0.0150291) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.0929 ± 0.0353142 (W 0.0166156) | 20.6848 ± 0.0621587 (W 0.0229132) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.551 ± 0.116128 (W 0.0708691) | 50.0257 ± 6.36402 (W 0.088422) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.418777 ± 0.00101293 (W 0.00219763) | 1.06628 ± 0.00179586 (W 0.00405402) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.526313 ± 0.0103279 (W 0.00209693) | 1.65782 ± 0.0204445 (W 0.00599653) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0041 ± 0.000782453 (W 3.15151e-05) | 0.00602 ± 5.7735e-06 (W 1.95755e-05) | - | 🔵 colmat 1.47× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00374 ± 3.05505e-05 (W 4.76445e-05) | 0.00352 ± 4.3589e-05 (W 3.50885e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01905 ± 0.000229239 (W 0.000109295) | 0.046379 ± 0.000130347 (W 0.000179361) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018639 ± 5.23482e-05 (W 9.85409e-05) | 0.020189 ± 3.17857e-05 (W 4.08203e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044649 ± 0.000128582 (W 0.000235392) | 0.099617 ± 0.0118732 (W 0.0714632) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.045308 ± 9.2376e-05 (W 0.000136818) | 0.050389 ± 0.000268366 (W 0.000383694) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077817 ± 0.000790523 (W 0.000190371) | 0.488655 ± 0.0893736 (W 0.0697568) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.084488 ± 0.000378154 (W 0.000196118) | 0.104726 ± 0.00245752 (W 0.00170721) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.266481 ± 0.00121386 (W 0.00151336) | 1.17106 ± 0.0839355 (W 0.00829405) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.302741 ± 0.000205264 (W 0.00129831) | 0.492655 ± 0.00388262 (W 0.00516612) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.04592 ± 0.00286308 (W 0.00395084) | 2.95171 ± 0.0544419 (W 0.0716008) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.43121 ± 0.00323405 (W 0.0113905) | 2.14074 ± 0.0109568 (W 0.0659503) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 1e-05 (W 1.14018e-05) | 0.00071 ± 1e-05 (W 1.78885e-05) | 0.00065 ± 0 (W 1.94936e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.002 ± 5.50757e-06 (W 2.30695e-05) | 0.001749 ± 1.12694e-05 (W 2.50998e-05) | 0.00167 ± 1.52753e-05 (W 2.48998e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.20× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00359 ± 2.08167e-05 (W 2.26318e-05) | 0.00318 ± 1e-05 (W 2.91239e-05) | 0.00313 ± 1.52753e-05 (W 1.92354e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00532 ± 4.3589e-05 (W 5.03706e-05) | 0.00483 ± 2.51661e-05 (W 3.1305e-05) | 0.00503 ± 1.1547e-05 (W 1.88202e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.06× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01358 ± 8.41843e-05 (W 6.34295e-05) | 0.015379 ± 0.00012897 (W 4.97725e-05) | 0.017309 ± 0.000117758 (W 5.79508e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.036039 ± 0.000415492 (W 0.000256127) | 0.041598 ± 0.000372734 (W 0.000367007) | 0.064278 ± 0.000155671 (W 0.00120766) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0095 ± 5.03322e-05 (W 3.24546e-05) | 0.00761 ± 8.96289e-05 (W 3.98146e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011909 ± 0.000116047 (W 6.4933e-05) | 0.00844 ± 1.52753e-05 (W 2.85517e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033199 ± 0.000232594 (W 0.000197155) | 0.032779 ± 9.0185e-05 (W 0.000167839) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039749 ± 0.000139715 (W 0.000210825) | 0.032209 ± 0.000166233 (W 0.000684434) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068128 ± 0.000225019 (W 0.000290775) | 0.080098 ± 0.000716171 (W 0.000709693) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.078617 ± 0.000199124 (W 0.000324457) | 0.080718 ± 0.000657001 (W 0.00109661) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112027 ± 0.000604676 (W 0.000748012) | 0.248892 ± 0.00195814 (W 0.00222497) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.137686 ± 0.0013309 (W 0.000272101) | 0.174804 ± 0.000547747 (W 0.00253496) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.476125 ± 0.00287577 (W 0.00222242) | 2.17574 ± 0.0353394 (W 0.0387635) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.551643 ± 0.0046802 (W 0.00141864) | 0.94756 ± 0.032571 (W 0.0054999) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.12254 ± 0.00534292 (W 0.00456163) | 8.50881 ± 0.168951 (W 0.223674) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.82841 ± 0.00654995 (W 0.00964361) | 4.84148 ± 0.0547054 (W 0.0608217) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02447 ± 6.68356e-05 (W 0.000207449) | 0.039829 ± 0.00025482 (W 0.000354027) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059778 ± 0.000185491 (W 0.00010895) | 0.186684 ± 0.00178262 (W 0.00131714) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.183794 ± 0.00015308 (W 0.00171564) | 0.369378 ± 0.00108015 (W 0.00114686) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.293071 ± 0.00122973 (W 0.000779976) | 0.649 ± 0.00256084 (W 0.00322494) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.931421 ± 0.00285497 (W 0.00327029) | 3.14599 ± 0.0545831 (W 0.0148672) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.44447 ± 0.0108294 (W 0.00458219) | 13.3814 ± 0.0812717 (W 0.0509874) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.663449 ± 0.00192789 (W 0.00232872) | 2.44998 ± 0.0188071 (W 0.0339112) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 14.5387 ± 0.0443058 (W 0.017966) | 79.8511 ± 0.574906 (W 0.458261) | - | 🔵 colmat 5.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 11.9739 ± 0.0345501 (W 0.0157534) | 11.9643 ± 0.24187 (W 0.0158544) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.537733 ± 0.0016784 (W 0.0026979) | 0.594171 ± 0.00363776 (W 0.00407488) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.045709 ± 0.00063824 (W 0.000274551) | 0.060758 ± 0.000160416 (W 0.000368239) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024519 ± 0.000160469 (W 0.000919019) | 0.053918 ± 0.00039879 (W 0.000856551) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.100817 ± 0.000176918 (W 0.00153529) | 0.247382 ± 0.00087518 (W 0.000833364) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.103606 ± 0.000255226 (W 0.000160702) | 0.211933 ± 0.00071631 (W 0.0013295) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.267522 ± 0.00158285 (W 0.00122796) | 0.465646 ± 0.00343005 (W 0.00195437) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.333839 ± 0.000251078 (W 0.00122449) | 0.428847 ± 0.00345862 (W 0.00274761) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.448666 ± 0.00130829 (W 0.00169098) | 0.819145 ± 0.00211198 (W 0.00453927) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.573692 ± 0.00114527 (W 0.00220865) | 0.723218 ± 0.00142446 (W 0.00134513) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.55441 ± 0.00633699 (W 0.00406243) | 3.69956 ± 0.0293985 (W 0.00989033) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.16944 ± 0.0060769 (W 0.00404148) | 2.9463 ± 0.0200085 (W 0.00875255) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.01 ± 0.0332433 (W 0.00952764) | 17.4831 ± 0.545153 (W 0.0349824) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.6966 ± 0.0208593 (W 0.0134817) | 13.4855 ± 0.0317741 (W 0.0102932) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.912701 ± 0.0027993 (W 0.00237668) | 2.63476 ± 0.0245992 (W 0.0453787) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.32514 ± 0.00309995 (W 0.0031551) | 1.67186 ± 0.0147768 (W 0.0208732) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 32.653 ± 0.245707 (W 0.0752203) | 94.353 ± 0.283696 (W 2.3425) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 37.4938 ± 0.135431 (W 0.172387) | 50.8912 ± 0.325576 (W 0.120111) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.872 ± 0.0337111 (W 0.0146754) | 12.954 ± 0.18687 (W 0.0161071) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 13.9329 ± 0.0686066 (W 0.110575) | 15.6305 ± 0.159973 (W 0.0276064) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.575482 ± 0.00390322 (W 0.00291982) | 0.63996 ± 0.000848587 (W 0.00198156) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.461916 ± 0.00215684 (W 0.00121665) | 0.559623 ± 0.00117519 (W 0.00258542) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049228 ± 0.000120112 (W 4.20749e-05) | 0.106857 ± 0.000326584 (W 0.00105884) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049568 ± 0.000215523 (W 0.000906397) | 0.107596 ± 0.000245643 (W 0.00020045) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.214733 ± 0.000378946 (W 0.00081724) | 0.432986 ± 0.000438976 (W 0.00107566) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.217793 ± 0.000710211 (W 0.000879154) | 0.432396 ± 0.000525081 (W 0.00125374) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.525254 ± 0.0020257 (W 0.00239334) | 1.01404 ± 0.00173813 (W 0.000672063) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.527734 ± 0.00114532 (W 0.00224296) | 1.01388 ± 0.000437192 (W 0.00158314) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.98431 ± 0.00817974 (W 0.00345488) | 2.02468 ± 0.00252951 (W 0.00528017) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.980639 ± 0.00296298 (W 0.00309008) | 2.02429 ± 0.00708389 (W 0.00538151) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.28142 ± 0.149803 (W 0.0107315) | 11.228 ± 0.0298579 (W 0.0135742) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 4.26563 ± 0.00462931 (W 0.0136309) | 11.2492 ± 0.0151155 (W 0.0186646) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.8684 ± 0.654193 (W 0.304174) | 41.9871 ± 1.03879 (W 0.0262308) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 22.9971 ± 0.670867 (W 0.297426) | 41.053 ± 0.620463 (W 0.62152) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.95777 ± 0.00276196 (W 0.00408693) | 1.45969 ± 0.000844512 (W 0.00409489) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.96488 ± 0.00249598 (W 0.00260333) | 1.46634 ± 0.0062253 (W 0.0084201) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 26.917 ± 0.0666259 (W 0.0508034) | 39.6726 ± 1.4964 (W 0.0432006) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 26.9915 ± 0.0776774 (W 0.0157624) | 39.5337 ± 0.108743 (W 0.0503429) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.3754 ± 0.0214261 (W 0.0204638) | 30.5957 ± 0.305822 (W 0.0401732) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.3869 ± 0.0126372 (W 0.0229925) | 30.5814 ± 0.0406876 (W 0.029634) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.901182 ± 0.00402696 (W 0.00331072) | 1.40407 ± 0.0057651 (W 0.00402383) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.901151 ± 0.00212926 (W 0.0027102) | 1.40106 ± 0.010326 (W 0.00486096) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126456 ± 0.00162323 (W 0.000332821) | 0.155045 ± 0.000848764 (W 0.0008519) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125486 ± 0.0006405 (W 0.000216726) | 0.155645 ± 0.000157788 (W 0.000895014) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.428807 ± 0.0012183 (W 0.00146358) | 0.744267 ± 0.0014989 (W 0.00137342) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.431277 ± 0.00142198 (W 0.00147224) | 0.742257 ± 0.000873739 (W 0.00133937) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.913892 ± 0.00124489 (W 0.0026335) | 1.80948 ± 0.0011382 (W 0.00211531) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.917281 ± 0.00167896 (W 0.00159422) | 1.80742 ± 0.000707757 (W 0.00259309) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.63124 ± 0.0107487 (W 0.00464204) | 2.61325 ± 0.00201633 (W 0.00486802) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.65746 ± 0.00178292 (W 0.00600165) | 2.6182 ± 0.0014865 (W 0.00640021) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.88832 ± 0.0599262 (W 0.0303524) | 13.8399 ± 0.0378414 (W 0.0233909) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.74739 ± 0.0220748 (W 0.0192414) | 13.9555 ± 0.0415386 (W 0.0246994) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 35.8977 ± 0.0758863 (W 0.230066) | 55.2602 ± 1.45281 (W 0.107126) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 36.8002 ± 0.159632 (W 0.103079) | 53.9334 ± 0.263874 (W 0.613542) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.41192 ± 0.00583414 (W 0.00453531) | 2.08157 ± 0.00154156 (W 0.00288827) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.41569 ± 0.011496 (W 0.00366613) | 2.10109 ± 0.00460557 (W 0.00351752) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 43.3778 ± 0.0213325 (W 0.0572444) | 56.3743 ± 0.0367645 (W 0.0596567) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 43.5666 ± 0.0573362 (W 0.0471847) | 56.7579 ± 0.118857 (W 0.0369139) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.2666 ± 0.0398878 (W 0.0450502) | 47.9464 ± 0.054509 (W 0.0448989) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.3236 ± 0.0130969 (W 0.0441312) | 48.0531 ± 0.0319245 (W 0.045271) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.35159 ± 0.00456765 (W 0.00338455) | 2.04995 ± 0.00912757 (W 0.00790256) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.36932 ± 0.00113953 (W 0.00394013) | 2.05901 ± 0.00514909 (W 0.00415143) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052568 ± 0.000240208 (W 0.000155082) | 0.093678 ± 5.51392e-05 (W 0.000810346) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.053248 ± 0.000292973 (W 0.000111267) | 0.094137 ± 0.000119304 (W 0.000782988) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166905 ± 0.000691183 (W 0.000513957) | 0.395697 ± 0.000386299 (W 0.000857221) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168235 ± 0.000216564 (W 0.000227053) | 0.397297 ± 0.00168824 (W 0.00119799) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.349069 ± 0.000659571 (W 0.00138391) | 0.924731 ± 0.000356417 (W 0.00151643) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.350369 ± 0.000443543 (W 0.00224311) | 0.926671 ± 0.00159904 (W 0.000902425) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.603551 ± 0.00119918 (W 0.00160679) | 1.81053 ± 0.00118028 (W 0.00156668) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.605191 ± 0.00148934 (W 0.00179295) | 1.81529 ± 0.00929747 (W 0.00152081) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.4476 ± 0.00533702 (W 0.00732245) | 7.09299 ± 0.0188811 (W 0.0126536) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.46184 ± 0.0034249 (W 0.00502346) | 7.05287 ± 0.0344678 (W 0.0133486) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2587 ± 0.020144 (W 0.0102485) | 26.97 ± 0.0363285 (W 0.0291348) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.3324 ± 0.0219341 (W 0.022644) | 27.0588 ± 0.243873 (W 0.261864) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.412517 ± 0.000595215 (W 0.00161868) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19464 ± 0.00495118 (W 0.00398417) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.68357 ± 0.00820705 (W 0.00394422) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1368 ± 0.0237357 (W 0.00407594) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 45.5415 ± 0.24128 (W 0.0706011) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 188.925 ± 0.638009 (W 0.178422) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00935 ± 7.54343e-05 (W 9.77354e-05) | 0.013669 ± 3.61985e-05 (W 0.000112669) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009329 ± 5.5109e-05 (W 0.000110749) | 0.013679 ± 3.15753e-05 (W 6.00025e-05) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.035919 ± 0.000100167 (W 0.000205985) | 0.036358 ± 0.000436635 (W 0.000294839) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.035999 ± 0.000236714 (W 0.000216745) | 0.036259 ± 0.000368045 (W 0.000447449) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.077068 ± 0.000172975 (W 0.000476448) | 0.078007 ± 0.000153396 (W 0.000321584) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.076758 ± 0.000398873 (W 0.000921831) | 0.078558 ± 0.000336765 (W 0.000427691) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.122796 ± 0.00073401 (W 0.00106674) | 0.125307 ± 0.000922594 (W 0.0013678) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.123996 ± 0.000240069 (W 0.00125717) | 0.124276 ± 0.000988753 (W 0.000327567) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.768896 ± 0.000216564 (W 0.00242872) | 0.773936 ± 0.00168787 (W 0.00193609) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.770156 ± 0.00700829 (W 0.00257096) | 0.775486 ± 0.00353556 (W 0.00161629) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.32657 ± 0.00884289 (W 0.0107592) | 5.29392 ± 0.00482742 (W 0.00631917) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.34308 ± 0.032872 (W 0.00552611) | 5.28442 ± 0.0110219 (W 0.00811591) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.214643 ± 0.00069371 (W 0.00123134) | 0.230552 ± 0.00533911 (W 0.00134294) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.215923 ± 0.000721411 (W 0.000830946) | 0.230213 ± 0.00599735 (W 0.00158353) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.7989 ± 0.040512 (W 0.0992629) | 13.1319 ± 0.0294689 (W 0.0836056) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.8485 ± 0.0734107 (W 0.090904) | 13.1413 ± 0.00732671 (W 0.0801228) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00824 ± 3.51188e-05 (W 5.73515e-05) | 0.0065 ± 3.51188e-05 (W 6.20339e-05) | 0.01072 ± 3.00056e-05 (W 4.18951e-05) | 🔴 colmat 1.27× slower than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009579 ± 0.00013604 (W 5.82435e-05) | 0.007649 ± 7.55006e-05 (W 7.20014e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.03034 ± 0.000203929 (W 0.000280052) | 0.026189 ± 2.0502e-05 (W 5.5805e-05) | 0.052999 ± 0.000110183 (W 0.000172917) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034769 ± 7.37111e-05 (W 0.000291599) | 0.029509 ± 4.72582e-05 (W 6.94982e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061948 ± 0.00028 (W 0.000401721) | 0.069458 ± 0.000486621 (W 0.000861325) | 0.134286 ± 0.000488774 (W 0.00124071) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108426 ± 0.000170666 (W 0.0017573) | 0.075788 ± 0.000407161 (W 0.00163372) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.110037 ± 0.000348884 (W 0.000624085) | 0.146885 ± 0.00258612 (W 0.00449658) | 0.287791 ± 0.000559673 (W 0.00113927) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.202183 ± 0.00223723 (W 0.00152851) | 0.157175 ± 0.000660101 (W 0.00214379) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.428397 ± 0.00108726 (W 0.00250016) | 0.725437 ± 0.00640769 (W 0.00977563) | 0.593191 ± 0.00115045 (W 0.00260446) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.821805 ± 0.00128578 (W 0.003053) | 0.769256 ± 0.00521431 (W 0.0126718) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.97193 ± 0.00636894 (W 0.0044364) | 3.03089 ± 0.0658099 (W 0.0482282) | 3.85455 ± 0.00612209 (W 0.00778799) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.50171 ± 0.0164002 (W 0.00886662) | 3.18893 ± 0.0401687 (W 0.0599316) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.279121 ± 0.000547896 (W 0.000806253) | 0.363188 ± 0.00113383 (W 0.00430691) | 0.623031 ± 0.00184785 (W 0.0018215) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31642 ± 0.00247782 (W 0.000801734) | 0.393608 ± 0.00135178 (W 0.00175665) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.24921 ± 0.0281794 (W 0.0118734) | 7.83981 ± 0.0105083 (W 0.014602) | 31.2399 ± 0.0827628 (W 0.0492847) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 5.00× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 6.79111 ± 0.0103984 (W 0.0127692) | 8.38835 ± 0.0133634 (W 0.0329465) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.51729 ± 0.027018 (W 0.0123852) | 7.3702 ± 0.650258 (W 0.891351) | 12.8831 ± 0.0148998 (W 0.0117636) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.01646 ± 0.0239769 (W 0.0119161) | 7.92372 ± 0.347655 (W 0.611574) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.137346 ± 0.000681567 (W 0.00110053) | 0.186104 ± 0.0224193 (W 0.019998) | 0.32932 ± 0.000339898 (W 0.00253318) | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165484 ± 0.000313731 (W 0.00117439) | 0.186204 ± 0.0384299 (W 0.0292942) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01039 ± 4.93288e-05 (W 7.67027e-05) | 0.009239 ± 4.50925e-05 (W 4.98829e-05) | 0.014689 ± 0.000110666 (W 2.8413e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011789 ± 7.55447e-05 (W 3.1469e-05) | 0.01038 ± 5.17397e-05 (W 6.06078e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067818 ± 0.000235903 (W 0.000274682) | 0.055398 ± 7.02377e-05 (W 0.00019009) | 0.098687 ± 9.53939e-05 (W 0.000172134) | 🔴 colmat 1.22× slower than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071368 ± 0.00040104 (W 0.00027899) | 0.058968 ± 0.000115036 (W 0.000190948) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.169814 ± 0.00144282 (W 0.000956306) | 0.174344 ± 0.000456454 (W 0.000829009) | 0.31237 ± 0.000210317 (W 0.00133969) | · | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.211114 ± 0.000474078 (W 0.00122743) | 0.174514 ± 0.000480416 (W 0.00100218) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.271061 ± 0.00119491 (W 0.000885321) | 0.511373 ± 0.00220517 (W 0.00385381) | 0.810715 ± 0.00328819 (W 0.00410124) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.34629 ± 0.00278473 (W 0.00204732) | 0.491364 ± 0.000915114 (W 0.00336127) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.16368 ± 0.00454764 (W 0.00306338) | 4.01773 ± 0.0259847 (W 0.00609634) | 6.58423 ± 0.0083548 (W 0.00907887) | 🔵 colmat 3.45× faster than `faer` | 🔵 colmat 5.66× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.51115 ± 0.00383693 (W 0.00417095) | 3.84249 ± 0.0194245 (W 0.0321142) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.77992 ± 0.018926 (W 0.00642681) | 17.4473 ± 0.015637 (W 0.0149371) | 49.1981 ± 0.09594 (W 0.0346458) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 7.26× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.91427 ± 0.0244869 (W 0.00569929) | 16.318 ± 0.00813504 (W 0.0153018) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.486214 ± 0.00373754 (W 0.00303039) | 1.11884 ± 0.00214427 (W 0.00174165) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.522853 ± 0.00224205 (W 0.00269197) | 1.11532 ± 0.00378726 (W 0.00184086) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.1414 ± 0.0113464 (W 0.0170396) | 21.1376 ± 0.0435945 (W 0.0236276) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.9473 ± 0.083063 (W 0.0297635) | 20.854 ± 0.0626851 (W 0.0198032) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 21.5469 ± 0.0261041 (W 0.0441602) | 42.1866 ± 0.0841881 (W 0.0425934) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 19.5191 ± 0.0574188 (W 0.0179566) | 39.2888 ± 0.019031 (W 0.10983) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.457266 ± 0.0025304 (W 0.0017357) | 1.59255 ± 0.00880015 (W 0.00414261) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.475145 ± 0.00113331 (W 0.00153243) | 1.46775 ± 0.0133073 (W 0.00503197) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00295 ± 1.76163e-05 (W 1.22556e-05) | 0.00299 ± 3.00056e-05 (W 1.30384e-05) | 0.00467 ± 3.05505e-05 (W 3.22056e-05) | · | 🔵 colmat 1.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00378 ± 7e-05 (W 3.937e-05) | 0.00348 ± 1e-05 (W 2.79285e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015649 ± 0.000164885 (W 0.000130297) | 0.018399 ± 2.36714e-05 (W 3.9753e-05) | 0.027469 ± 7.26659e-05 (W 8.19756e-05) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.018479 ± 5.68624e-05 (W 8.74202e-05) | 0.019969 ± 2.64575e-05 (W 3.90807e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039409 ± 0.000136504 (W 0.000130699) | 0.045548 ± 0.000161081 (W 0.000163332) | 0.079107 ± 0.000103346 (W 0.000968463) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045038 ± 0.000287536 (W 0.000107774) | 0.049918 ± 6.65833e-05 (W 0.000469201) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.067948 ± 0.000155242 (W 0.000222104) | 0.092227 ± 0.00117427 (W 0.0015759) | 0.264711 ± 0.000969809 (W 0.0010101) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.077208 ± 0.000228321 (W 0.000150138) | 0.098097 ± 0.001462 (W 0.0021351) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.240453 ± 0.00198404 (W 0.000901746) | 0.365618 ± 0.00258312 (W 0.00532809) | 0.376538 ± 0.00181107 (W 0.00500356) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.273321 ± 0.000845782 (W 0.00108852) | 0.404508 ± 0.00316986 (W 0.00429728) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.976619 ± 0.000933494 (W 0.00172538) | 1.30654 ± 0.00426381 (W 0.044874) | 2.16587 ± 0.0105009 (W 0.00721396) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.26077 ± 0.00044661 (W 0.0230191) | 1.42854 ± 0.0401704 (W 0.0427881) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00092 ± 1e-05 (W 1.92354e-05) | 0.000829 ± 1.00167e-05 (W 1.64317e-05) | 0.00064 ± 0 (W 1.51658e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00222 ± 1.52753e-05 (W 2.94958e-05) | 0.0021 ± 0 (W 1.6947e-05) | 0.00166 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.34× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00365 ± 0 (W 2.64575e-05) | 0.00355 ± 5.7735e-06 (W 1.12783e-05) | 0.00313 ± 5.7735e-06 (W 1.30384e-05) | · | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00558 ± 1.52753e-05 (W 3.48597e-05) | 0.005479 ± 3.06649e-05 (W 1.87136e-05) | 0.00508 ± 5.7735e-06 (W 2.07364e-05) | · | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014359 ± 0.000110604 (W 0.000108117) | 0.016769 ± 4.62637e-05 (W 4.46576e-05) | 0.017839 ± 8.97051e-05 (W 5.5788e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.041429 ± 0.000711266 (W 0.000394214) | 0.045699 ± 0.000492859 (W 0.000437357) | 0.066598 ± 8.0829e-05 (W 8.43801e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009299 ± 6.26126e-05 (W 3.8682e-05) | 0.00711 ± 6.9282e-05 (W 3.87066e-05) | 0.0106 ± 2.82902e-05 (W 5.51933e-05) | 🔴 colmat 1.31× slower than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010599 ± 0.000139715 (W 7.80724e-05) | 0.00826 ± 6.08276e-05 (W 3.25929e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031349 ± 0.000361709 (W 0.000301579) | 0.027939 ± 7.77839e-05 (W 0.00109422) | 0.051189 ± 1.73205e-05 (W 0.000103915) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035479 ± 0.000122882 (W 0.00034217) | 0.030909 ± 0.000110604 (W 4.5257e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062838 ± 0.00020108 (W 0.00042306) | 0.071128 ± 0.000916897 (W 0.00106056) | 0.128926 ± 0.000142244 (W 0.000320266) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.070188 ± 0.000648904 (W 0.00030912) | 0.078567 ± 0.000301049 (W 0.00137285) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111136 ± 0.000670329 (W 0.000670449) | 0.139855 ± 0.00195193 (W 0.00443294) | 0.277212 ± 0.000353822 (W 0.00146959) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.200884 ± 0.00041532 (W 0.00136827) | 0.152125 ± 0.000707531 (W 0.00251819) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.416937 ± 0.000963898 (W 0.00231114) | 0.652579 ± 0.00511823 (W 0.0117539) | 0.507474 ± 0.00378355 (W 0.00306866) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.833054 ± 0.00871398 (W 0.00345828) | 0.688118 ± 0.0119373 (W 0.00861668) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.9408 ± 0.00528456 (W 0.00415568) | 2.89331 ± 0.0243127 (W 0.0535825) | 3.49135 ± 0.00865375 (W 0.00470705) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.43176 ± 0.0315112 (W 0.00580424) | 3.04845 ± 0.0163549 (W 0.0474278) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.010019 ± 0.000101046 (W 3.29135e-05) | 0.031119 ± 0.00022942 (W 0.000290293) | 0.016739 ± 0.00044238 (W 6.1158e-05) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052529 ± 0.00202364 (W 6.19056e-05) | 0.133366 ± 0.00163467 (W 0.000971088) | 0.099587 ± 0.000231467 (W 0.000984056) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.168265 ± 0.000719159 (W 0.00140869) | 0.267412 ± 0.00231535 (W 0.00202488) | 0.30964 ± 0.000447572 (W 0.000829798) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.270272 ± 0.00076271 (W 0.00123516) | 0.411767 ± 0.00364776 (W 0.00195469) | 0.269572 ± 0.000569667 (W 0.000821553) | 🔵 colmat 1.52× faster than `faer` | · |  |
| `qr_factor/n256/b1` | 0.860563 ± 0.00229993 (W 0.00111511) | 1.43987 ± 0.00698919 (W 0.00489094) | 1.01342 ± 0.000902903 (W 0.00191457) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `qr_factor/n512/b1` | 4.20959 ± 0.0167098 (W 0.00458232) | 5.2039 ± 0.0187681 (W 0.00536486) | 7.07723 ± 0.019073 (W 0.0115041) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.592921 ± 0.000801149 (W 0.00203069) | 0.910631 ± 0.00676351 (W 0.00285747) | 0.753337 ± 0.0320311 (W 0.0273898) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 12.449 ± 0.0309608 (W 0.152213) | 18.8531 ± 0.0902515 (W 0.0197868) | 19.5414 ± 0.0505726 (W 0.120579) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.51227 ± 0.0297852 (W 0.0164037) | 9.62177 ± 0.0147965 (W 0.012007) | 23.4511 ± 0.00365262 (W 0.0112043) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.32986 ± 0.00153479 (W 0.00123713) | 0.360349 ± 0.00038977 (W 0.00156037) | 0.792616 ± 0.00151072 (W 0.00204473) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021159 ± 0.000234948 (W 3.79117e-05) | 0.051919 ± 0.000330041 (W 0.00033211) | 0.034789 ± 0.00051916 (W 4.6853e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023229 ± 6e-05 (W 4.48687e-05) | 0.054368 ± 0.00047571 (W 0.000411009) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.092417 ± 0.000434856 (W 0.000311496) | 0.188794 ± 0.00198227 (W 0.00099457) | 0.173714 ± 0.00129604 (W 0.00101018) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.099747 ± 0.000592942 (W 0.000373614) | 0.210013 ± 0.0010543 (W 0.00180013) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.243053 ± 0.000107503 (W 0.00162193) | 0.353739 ± 0.00393927 (W 0.00153123) | 0.474575 ± 0.00084949 (W 0.00142997) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.3232 ± 0.00277173 (W 0.00177473) | 0.423667 ± 0.00497163 (W 0.00170632) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.412117 ± 0.000829538 (W 0.00185969) | 0.569212 ± 0.00428006 (W 0.00196345) | 0.588331 ± 0.00057969 (W 0.00249656) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.557883 ± 0.00146516 (W 0.00189984) | 0.710097 ± 0.00468926 (W 0.00238592) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.44688 ± 0.00593243 (W 0.00426619) | 2.05381 ± 0.0110377 (W 0.00314833) | 2.89397 ± 0.00696233 (W 0.012212) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.10201 ± 0.00290449 (W 0.00486118) | 2.69944 ± 0.00899542 (W 0.00501295) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.05101 ± 0.0683046 (W 0.0123983) | 9.0749 ± 0.0306774 (W 0.00619778) | 18.1042 ± 0.0180344 (W 0.0217134) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.4828 ± 0.0332554 (W 0.0152944) | 11.5648 ± 0.00941819 (W 0.0139264) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.856683 ± 0.00352273 (W 0.00230793) | 1.17047 ± 0.00393747 (W 0.0045851) | 1.51501 ± 0.00188496 (W 0.00456673) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.25802 ± 0.0072118 (W 0.00235231) | 1.56899 ± 0.0139202 (W 0.0174555) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.5369 ± 0.0556659 (W 0.0200224) | 32.5074 ± 0.0731229 (W 0.0354175) | 50.3956 ± 0.143974 (W 0.117095) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 34.6055 ± 0.03902 (W 0.164134) | 41.81 ± 4.67793 (W 0.130578) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1317 ± 0.024554 (W 0.0175536) | 10.2957 ± 0.0536704 (W 0.0208604) | 25.056 ± 0.0297386 (W 0.0119811) | · | 🔵 colmat 2.47× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5354 ± 0.022644 (W 0.0269314) | 10.7517 ± 0.0723836 (W 0.0260206) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.364648 ± 0.000232337 (W 0.00186232) | 0.406837 ± 0.00116036 (W 0.00322135) | 0.866423 ± 0.000747953 (W 0.00244601) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.398178 ± 0.000735987 (W 0.00136632) | 0.444196 ± 0.000485627 (W 0.000938129) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049809 ± 1.73205e-05 (W 7.43122e-05) | 0.105467 ± 0.000442297 (W 0.00013974) | 0.063518 ± 0.000240069 (W 0.000115974) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050178 ± 0.000361432 (W 6.6583e-05) | 0.106077 ± 0.000187705 (W 0.00113953) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.213193 ± 0.000285553 (W 0.000965947) | 0.415657 ± 0.000786787 (W 0.00122142) | 0.305471 ± 0.000628029 (W 0.0013624) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.215844 ± 0.000631174 (W 0.00159793) | 0.416897 ± 0.000798999 (W 0.00119464) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.526503 ± 0.00293159 (W 0.00170049) | 0.994389 ± 0.00144918 (W 0.000854593) | 0.857303 ± 0.000968917 (W 0.00188363) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.525164 ± 0.00144108 (W 0.00226629) | 0.995049 ± 0.000539846 (W 0.00134335) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.96512 ± 0.00161915 (W 0.00179524) | 1.99941 ± 0.00249207 (W 0.00378376) | 1.28065 ± 0.00214001 (W 0.00985344) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.96542 ± 0.00409772 (W 0.00264247) | 2.002 ± 0.00339071 (W 0.00357693) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.03811 ± 0.0133207 (W 0.0116548) | 10.9779 ± 0.0837543 (W 0.0117465) | 7.69173 ± 0.139 (W 0.0247576) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.03885 ± 0.0237088 (W 0.00759552) | 10.9719 ± 0.0821338 (W 0.0146243) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 20.9828 ± 0.243544 (W 0.0493817) | 39.2232 ± 0.129769 (W 0.0956919) | 39.9462 ± 0.222703 (W 0.0427591) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 20.9255 ± 0.105058 (W 0.0452375) | 38.728 ± 0.243469 (W 0.0293326) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.904582 ± 0.0026209 (W 0.00227218) | 1.40735 ± 0.00233346 (W 0.00289176) | 1.69958 ± 0.0128479 (W 0.00493801) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.907692 ± 0.00363547 (W 0.00265355) | 1.41369 ± 0.00610957 (W 0.00262603) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.3505 ± 0.0206391 (W 0.0190035) | 30.8121 ± 0.163693 (W 0.0479482) | 31.5179 ± 0.08959 (W 0.161354) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.3431 ± 0.00929226 (W 0.0251836) | 30.5708 ± 0.0865456 (W 0.0458385) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.0345 ± 0.0343653 (W 0.0537827) | 39.5158 ± 0.13893 (W 0.123719) | 58.8833 ± 0.057385 (W 0.126694) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 26.9595 ± 0.0652317 (W 0.0362874) | 39.563 ± 0.0703016 (W 0.0570548) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.95893 ± 0.00357522 (W 0.00225211) | 1.45965 ± 0.00424445 (W 0.0035475) | 2.34897 ± 0.00407809 (W 0.00592491) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.965829 ± 0.00149358 (W 0.00175044) | 1.48835 ± 0.01949 (W 0.0030912) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125756 ± 0.00119458 (W 0.000353448) | 0.153525 ± 0.000332626 (W 0.000989016) | 0.169404 ± 0.00105452 (W 0.000812238) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.123776 ± 0.00025632 (W 0.000394065) | 0.153855 ± 0.000345302 (W 0.00193268) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.428146 ± 0.00120445 (W 0.00104632) | 0.762406 ± 0.000549709 (W 0.00110195) | 0.652319 ± 0.00306843 (W 0.00128277) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.430806 ± 0.00136011 (W 0.00190531) | 0.762646 ± 0.00067092 (W 0.00104844) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.909882 ± 0.00305175 (W 0.00320885) | 1.77826 ± 0.00158571 (W 0.00480984) | 1.61659 ± 0.000767746 (W 0.00539482) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.915812 ± 0.00281725 (W 0.0022442) | 1.78085 ± 0.00145885 (W 0.00599252) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.6185 ± 0.00316596 (W 0.00207469) | 2.60376 ± 0.00554154 (W 0.00416389) | 2.64039 ± 0.00764533 (W 0.00614975) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.62763 ± 0.00469512 (W 0.00309139) | 2.61085 ± 0.00303184 (W 0.00672335) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.50395 ± 0.0127628 (W 0.00966266) | 13.5339 ± 0.037931 (W 0.0195448) | 14.2313 ± 0.0713711 (W 0.0387644) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 6.54305 ± 0.0290093 (W 0.0486817) | 13.5117 ± 0.0588257 (W 0.033257) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 33.8951 ± 0.230182 (W 0.0558826) | 51.5083 ± 1.79011 (W 0.0400492) | 81.7006 ± 0.322605 (W 0.0708425) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 34.1644 ± 0.129165 (W 0.0358978) | 51.403 ± 0.199856 (W 0.179502) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.34405 ± 0.00453103 (W 0.00495579) | 2.02851 ± 0.0036775 (W 0.00536245) | 3.40445 ± 0.00147472 (W 0.00641198) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.35025 ± 0.00562139 (W 0.00372088) | 2.0452 ± 0.00507502 (W 0.00407034) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 34.921 ± 0.0574086 (W 0.0291024) | 47.4868 ± 0.0231862 (W 0.0288) | 82.4381 ± 0.325527 (W 0.150162) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 34.9603 ± 0.041896 (W 0.0511489) | 47.7907 ± 0.0713333 (W 0.0344259) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 43.7722 ± 0.0360336 (W 0.0436425) | 56.8298 ± 0.116282 (W 0.0651154) | 124.649 ± 0.188944 (W 0.0798307) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 43.8129 ± 0.0517611 (W 0.0444785) | 56.9368 ± 0.0616098 (W 0.0351462) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.4189 ± 0.00406661 (W 0.00299033) | 2.11971 ± 0.00297972 (W 0.00234349) | 4.79445 ± 0.0362329 (W 0.0153882) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.43032 ± 0.00306507 (W 0.00506716) | 2.1293 ± 0.00902843 (W 0.00397007) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052458 ± 0.000388562 (W 0.000211173) | 0.093857 ± 7.40968e-05 (W 0.000906493) | 0.098327 ± 0.000344867 (W 0.000915669) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052849 ± 0.000261535 (W 0.000217093) | 0.093977 ± 0.000111355 (W 0.000865373) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.167604 ± 0.00141018 (W 0.000365676) | 0.395077 ± 0.000236925 (W 0.00125945) | 0.349379 ± 0.000924356 (W 0.000923834) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168715 ± 0.000785619 (W 0.000870803) | 0.397118 ± 0.00135756 (W 0.00132363) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348949 ± 0.000312143 (W 0.00209796) | 0.924081 ± 0.00146079 (W 0.00140767) | 0.724207 ± 0.000546168 (W 0.00192151) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.351179 ± 0.00095 (W 0.0012104) | 0.926991 ± 0.000814023 (W 0.0013374) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.595842 ± 0.00494813 (W 0.00194215) | 1.80419 ± 0.000857654 (W 0.00171268) | 1.27081 ± 0.00690792 (W 0.00422589) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.598781 ± 0.00773663 (W 0.0018456) | 1.80723 ± 0.00488842 (W 0.00517281) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.40801 ± 0.00742477 (W 0.00228452) | 6.94334 ± 0.0059129 (W 0.00851808) | 6.2306 ± 0.00786753 (W 0.00821492) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.42761 ± 0.00339106 (W 0.00415585) | 6.95453 ± 0.0109255 (W 0.0121101) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.1284 ± 0.0251344 (W 0.0157271) | 25.6515 ± 0.036004 (W 0.0204322) | 31.8318 ± 0.0175462 (W 0.0383802) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.1996 ± 0.00676879 (W 0.0130008) | 25.9448 ± 0.101146 (W 0.0485501) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.411587 ± 0.000942852 (W 0.00144671) | - | 0.63394 ± 0.00331175 (W 0.00261401) | - | 🔵 colmat 1.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18141 ± 0.00402626 (W 0.00363484) | - | 3.56163 ± 0.0383366 (W 0.00552714) | - | 🔵 colmat 1.63× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.83826 ± 0.0125591 (W 0.00794687) | - | 8.9053 ± 0.0202334 (W 0.00825663) | - | 🔵 colmat 1.53× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1436 ± 0.0128779 (W 0.00943533) | - | 17.0804 ± 0.019405 (W 0.0115607) | - | 🔵 colmat 1.68× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 45.1361 ± 0.113381 (W 0.0391121) | - | 70.0445 ± 0.127834 (W 0.0646521) | - | 🔵 colmat 1.55× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 183.479 ± 0.491065 (W 0.237374) | - | 455.631 ± 2.50331 (W 0.380503) | - | 🔵 colmat 2.48× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00968 ± 0.000145717 (W 0.00012062) | 0.01364 ± 6e-05 (W 9.14347e-05) | 0.012239 ± 0.000173235 (W 0.000155744) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00974 ± 6.55744e-05 (W 0.00010364) | 0.01362 ± 8.544e-05 (W 3.08107e-05) | 0.021329 ± 3.95011e-05 (W 1.6562e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036419 ± 0.000110151 (W 0.000175725) | 0.036439 ± 0.000130512 (W 0.000204646) | 0.062268 ± 0.000216564 (W 0.000795257) | · | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036099 ± 7.20208e-05 (W 0.000211178) | 0.036299 ± 1.52753e-05 (W 0.000203027) | 0.072978 ± 0.000326241 (W 0.000931123) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.075457 ± 0.000216796 (W 0.000405643) | 0.077177 ± 0.000161948 (W 0.000271859) | 0.142286 ± 0.000261554 (W 0.00111099) | · | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.075468 ± 0.000504678 (W 0.00032107) | 0.077177 ± 0.000183004 (W 0.000313758) | 0.159815 ± 0.000423596 (W 0.000703462) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.120686 ± 0.00122411 (W 0.00101681) | 0.122366 ± 0.000863501 (W 0.00139798) | 0.472325 ± 0.00279931 (W 0.00254016) | · | 🔵 colmat 3.91× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.120366 ± 0.00182338 (W 0.000830259) | 0.122037 ± 0.000338349 (W 0.00030492) | 0.31212 ± 0.000713394 (W 0.0007998) | · | 🔵 colmat 2.59× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.763836 ± 0.00263181 (W 0.00114925) | 0.772566 ± 0.00282301 (W 0.00228491) | 3.50611 ± 0.00585997 (W 0.00810202) | · | 🔵 colmat 4.59× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.765156 ± 0.00180581 (W 0.00236402) | 0.772455 ± 0.00240731 (W 0.0027132) | 1.85348 ± 0.00919927 (W 0.00510741) | · | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.27816 ± 0.0103771 (W 0.00501709) | 5.26875 ± 0.0157442 (W 0.0072456) | 19.8829 ± 0.0327824 (W 0.0245969) | · | 🔵 colmat 3.77× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.27038 ± 0.0748087 (W 0.00404598) | 5.26564 ± 0.0243168 (W 0.00968222) | 10.5566 ± 0.186491 (W 0.0185288) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.223063 ± 0.000842397 (W 0.0011958) | 0.263301 ± 0.00108149 (W 0.00155127) | 0.737527 ± 0.00579705 (W 0.00298327) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.223893 ± 0.000438216 (W 0.00130932) | 0.262502 ± 0.0016563 (W 0.00168906) | 0.754736 ± 0.000395677 (W 0.00234994) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.2077 ± 0.0760629 (W 0.0567318) | 15.1859 ± 0.109996 (W 0.0695896) | 39.7724 ± 0.202547 (W 0.0661144) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.1683 ± 0.0305452 (W 0.0372641) | 15.2338 ± 0.104913 (W 0.0541178) | 31.1985 ± 0.188298 (W 0.0427389) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00424 ± 3.21455e-05 (W 5.29453e-05) | 0.0051 ± 4.93288e-05 (W 1.49399e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0057 ± 0.000102632 (W 0.000151361) | 0.00489 ± 7.53459e-05 (W 3.69351e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013099 ± 8.69502e-05 (W 6.47248e-05) | 0.023179 ± 7.14866e-05 (W 0.000177571) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01761 ± 0.00014 (W 0.000148247) | 0.017009 ± 7.40968e-05 (W 0.000467168) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035449 ± 0.000485421 (W 0.00127945) | 0.058098 ± 0.000475009 (W 0.000655449) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036719 ± 0.000238956 (W 0.000204524) | 0.038689 ± 0.00040207 (W 0.000568039) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055868 ± 0.00108669 (W 0.0013586) | 0.114886 ± 0.00104902 (W 0.000961185) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060188 ± 0.000283608 (W 0.000275045) | 0.075767 ± 0.000814887 (W 0.000979538) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.181164 ± 0.000936636 (W 0.00119118) | 0.96416 ± 0.00765335 (W 0.023746) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289821 ± 0.000227156 (W 0.0015903) | 0.371119 ± 0.000838105 (W 0.0046238) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.719568 ± 0.000697639 (W 0.00215799) | 5.18753 ± 0.0810978 (W 0.111303) | - | 🔵 colmat 7.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.21923 ± 0.00327986 (W 0.00415574) | 1.90202 ± 0.0775632 (W 0.0353812) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.144796 ± 0.00181662 (W 0.00136772) | 0.518343 ± 0.00169657 (W 0.0033449) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161095 ± 0.00204099 (W 0.00132329) | 0.195944 ± 0.00223421 (W 0.00479071) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.16382 ± 0.0166871 (W 0.0137592) | 15.7487 ± 0.0855736 (W 0.0304619) | - | 🔵 colmat 7.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.7812 ± 0.0261914 (W 0.0331479) | 4.85845 ± 0.0240796 (W 0.0137739) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.96467 ± 0.0138082 (W 0.0039064) | 22.7076 ± 5.44854 (W 0.0873863) | - | 🔵 colmat 23.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.36999 ± 0.00389179 (W 0.0554938) | 6.82693 ± 0.339138 (W 0.0967229) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050978 ± 0.000165802 (W 0.00050916) | 0.645079 ± 0.262208 (W 0.256902) | - | 🔵 colmat 12.65× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.127055 ± 0.000580155 (W 0.000381725) | 0.220323 ± 0.0060362 (W 0.00507087) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00697 ± 8.02081e-05 (W 1.31985e-05) | 0.00555 ± 3.21455e-05 (W 3.24838e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008719 ± 0.000115182 (W 8.7683e-05) | 0.00687 ± 5.68624e-05 (W 2.0693e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025649 ± 0.000127005 (W 4.66069e-05) | 0.023589 ± 8.73689e-05 (W 4.21817e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030139 ± 0.000183849 (W 9.51168e-05) | 0.026339 ± 0.000291947 (W 0.000192193) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062788 ± 0.000228546 (W 4e-05) | 0.057488 ± 0.00107848 (W 5.78645e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071138 ± 0.000202237 (W 0.000344317) | 0.061548 ± 0.00039945 (W 0.000444488) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132176 ± 0.000304357 (W 0.000374448) | 0.123676 ± 9.60902e-05 (W 0.000130499) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157485 ± 0.000815128 (W 0.00036726) | 0.134196 ± 0.00156666 (W 0.000906975) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.567162 ± 0.000832887 (W 0.00322686) | 0.898001 ± 0.00049979 (W 0.00816064) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.669229 ± 0.00223108 (W 0.0025156) | 0.845603 ± 0.00166652 (W 0.00794183) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.20618 ± 0.0308992 (W 0.0106113) | 6.92688 ± 0.0207154 (W 0.0125902) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.7113 ± 0.007938 (W 0.016037) | 6.28902 ± 0.0324886 (W 0.0135786) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.265701 ± 0.00141193 (W 0.00616725) | 0.608991 ± 0.00302565 (W 0.00457756) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.275382 ± 0.0021162 (W 0.00126152) | 0.336049 ± 0.00329439 (W 0.00482942) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.86838 ± 0.0555691 (W 0.075258) | 19.2185 ± 0.0705454 (W 0.0473506) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.96228 ± 0.0319701 (W 0.0709788) | 8.17179 ± 0.532191 (W 0.0129908) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.58203 ± 0.00300501 (W 0.00487407) | 6.26833 ± 0.0102372 (W 0.0117927) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.17134 ± 0.0553764 (W 0.205365) | 17.4982 ± 1.7139 (W 0.141945) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.175314 ± 0.000614614 (W 0.00137552) | 0.304261 ± 0.00241711 (W 0.00171749) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.365618 ± 0.00180378 (W 0.00182979) | 0.697618 ± 0.00253677 (W 0.00278769) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002219 ± 1.12694e-05 (W 2.28035e-05) | 0.00259 ± 4.6188e-05 (W 1.68879e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00179 ± 1.1547e-05 (W 4.14729e-05) | 0.00172 ± 1e-05 (W 3.04335e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009219 ± 2.0664e-05 (W 3.62119e-05) | 0.01911 ± 3.45977e-05 (W 2.59287e-05) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006789 ± 4.14769e-05 (W 5.1305e-05) | 0.00675 ± 2.51661e-05 (W 3.15468e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017119 ± 0.000115443 (W 8.44707e-05) | 0.038739 ± 0.00559872 (W 0.0326097) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01335 ± 6.08276e-05 (W 9.35858e-05) | 0.016749 ± 0.000690027 (W 0.000333247) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029049 ± 0.000347707 (W 0.000170088) | 0.120696 ± 0.00135881 (W 0.0341583) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024559 ± 2.47049e-05 (W 0.000120744) | 0.032129 ± 0.000296873 (W 0.000544454) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.090548 ± 0.00218243 (W 0.000564606) | 0.328539 ± 0.0623199 (W 0.0342039) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104617 ± 0.00177895 (W 0.00113936) | 0.171885 ± 0.00126521 (W 0.00565989) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.363679 ± 0.00144276 (W 0.00249222) | 0.912922 ± 0.017878 (W 0.0556362) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.384668 ± 0.00167381 (W 0.000955264) | 0.767855 ± 0.0585934 (W 0.0177903) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 1e-05 (W 1.67332e-05) | 0.00047 ± 5.7735e-06 (W 1.30384e-05) | 0.00031 ± 5.7735e-06 (W 2.60768e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.74× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00108 ± 1e-05 (W 2.16795e-05) | 0.00096 ± 1.1547e-05 (W 8.94427e-06) | 0.0006 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00182 ± 1.1547e-05 (W 1.747e-05) | 0.00164 ± 0 (W 1.51658e-05) | 0.00093 ± 0 (W 1.73205e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.96× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00241 ± 5.7735e-06 (W 2.35627e-05) | 0.00218 ± 1.73205e-05 (W 2.07364e-05) | 0.00132 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00633 ± 3.01164e-05 (W 4.28976e-05) | 0.00596 ± 1.1547e-05 (W 4.4195e-05) | 0.00337 ± 5.7735e-06 (W 2.3435e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.88× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01492 ± 0.0001195 (W 5.41138e-05) | 0.013959 ± 0.000108214 (W 0.000744885) | 0.01054 ± 9.71253e-05 (W 3.79763e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.78 of the difference) | 🔴 colmat 1.42× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00488 ± 2.95014e-05 (W 3.34843e-05) | 0.00555 ± 0.00015885 (W 5.80534e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00672 ± 7.95005e-05 (W 7.45332e-05) | 0.00549 ± 2.91605e-05 (W 7.85824e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013009 ± 0.000131721 (W 5.19837e-05) | 0.023709 ± 0.000434856 (W 0.000352043) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01866 ± 0.00012644 (W 8.3608e-05) | 0.01738 ± 0.000141952 (W 0.000466653) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029809 ± 0.000288444 (W 0.000495308) | 0.056388 ± 0.000266271 (W 0.000470318) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038139 ± 0.000281839 (W 0.000129932) | 0.037329 ± 0.000100664 (W 0.000320891) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046298 ± 0.000553712 (W 0.000813615) | 0.108527 ± 0.00162172 (W 0.000904851) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062728 ± 0.000288376 (W 0.00045246) | 0.073008 ± 0.000878155 (W 0.00132988) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.188334 ± 0.000604071 (W 0.00169393) | 0.674943 ± 0.0144309 (W 0.00998621) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.211391 ± 0.00160719 (W 0.00195527) | 0.358419 ± 0.002931 (W 0.00516342) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.690972 ± 0.00131304 (W 0.002454) | 4.08158 ± 0.0111144 (W 0.0752239) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.857715 ± 0.00281359 (W 0.00446345) | 1.8006 ± 0.0352825 (W 0.031706) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01256 ± 0.000127005 (W 5.85431e-05) | 0.025689 ± 4.6694e-05 (W 0.000209686) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.023859 ± 7.13933e-05 (W 0.000148193) | 0.131176 ± 0.00156481 (W 0.00150735) | - | 🔵 colmat 5.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.053348 ± 0.00020664 (W 0.000163509) | 0.269262 ± 0.00245026 (W 0.00105717) | - | 🔵 colmat 5.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.093237 ± 0.000684257 (W 0.000523273) | 0.428693 ± 0.00465686 (W 0.00313726) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.382078 ± 0.000851694 (W 0.00250678) | 1.52487 ± 0.0130272 (W 0.0117048) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.39368 ± 0.00552687 (W 0.00274186) | 7.55439 ± 0.00944226 (W 0.0280824) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.298931 ± 9.84886e-05 (W 0.00142773) | 1.41562 ± 0.00475206 (W 0.0134243) | - | 🔵 colmat 4.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 4.18791 ± 0.0152831 (W 0.00982662) | 33.2863 ± 0.102974 (W 0.162814) | - | 🔵 colmat 7.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.02965 ± 0.0474385 (W 0.00854814) | 4.41437 ± 0.0693834 (W 0.0510533) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.376818 ± 0.00346766 (W 0.00545881) | 0.428727 ± 0.00187629 (W 0.00443333) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.0195 ± 0.000131721 (W 8.26275e-05) | 0.032139 ± 0.000287924 (W 0.000230065) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.013679 ± 0.000226606 (W 5.90195e-05) | 0.027979 ± 0.0003005 (W 0.000197282) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.044879 ± 0.000877633 (W 0.000339613) | 0.157715 ± 0.000596518 (W 0.00118014) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046518 ± 0.000199817 (W 0.000215519) | 0.118017 ± 0.000800142 (W 0.00156246) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096117 ± 0.000762693 (W 0.000349614) | 0.32108 ± 0.00122663 (W 0.00263297) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099157 ± 0.000352184 (W 0.000347664) | 0.233143 ± 0.000637207 (W 0.00172336) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.165205 ± 0.00234628 (W 0.00200008) | 0.510439 ± 0.00729581 (W 0.00170714) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.185122 ± 0.0023325 (W 0.00196444) | 0.363605 ± 0.00435246 (W 0.00263123) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.510924 ± 0.00438581 (W 0.00155258) | 1.6739 ± 0.00505065 (W 0.014403) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.675259 ± 0.00278511 (W 0.00255281) | 1.07593 ± 0.0179282 (W 0.0036708) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.12281 ± 0.00626 (W 0.00402872) | 8.19984 ± 0.180755 (W 0.0199245) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.78281 ± 0.000664663 (W 0.00893181) | 4.17577 ± 0.0428196 (W 0.0119093) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.388948 ± 0.00274676 (W 0.0072883) | 1.47778 ± 0.0145744 (W 0.0170863) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.463076 ± 0.00114028 (W 0.00213849) | 0.620591 ± 0.00574172 (W 0.0161329) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.52815 ± 0.0133742 (W 0.0209758) | 35.2241 ± 0.136554 (W 0.141609) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.86648 ± 0.0449141 (W 0.0222753) | 11.2956 ± 0.0331744 (W 0.0129901) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.17337 ± 0.0315676 (W 0.0131634) | 4.52448 ± 0.0426416 (W 0.0193577) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 4.58153 ± 0.0308139 (W 0.0238506) | 7.60507 ± 1.18168 (W 0.00918947) | - | 🔵 colmat 1.66× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.391357 ± 0.00233047 (W 0.0051679) | 0.446186 ± 0.000774102 (W 0.00386744) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.236602 ± 0.000126176 (W 0.00306409) | 0.310871 ± 0.00280903 (W 0.00174262) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032729 ± 0.00049813 (W 6.89202e-05) | 0.072997 ± 0.000208327 (W 0.000780613) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032889 ± 0.000184481 (W 0.000109006) | 0.073218 ± 0.000138924 (W 0.000157036) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116156 ± 0.000471487 (W 0.000966864) | 0.264112 ± 0.0010161 (W 0.000878415) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116196 ± 0.000461476 (W 0.000356075) | 0.264432 ± 0.000183785 (W 0.000991402) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.257451 ± 0.00118878 (W 0.00130436) | 0.585432 ± 0.000655561 (W 0.00120691) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.258012 ± 0.00100803 (W 0.000870447) | 0.585352 ± 0.000811349 (W 0.001602) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.476095 ± 0.0017606 (W 0.00132597) | 0.9495 ± 0.000842457 (W 0.00112953) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.475645 ± 0.00225444 (W 0.00170687) | 0.94919 ± 0.000850506 (W 0.00150394) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.02892 ± 0.00452167 (W 0.00595482) | 4.35759 ± 0.0135625 (W 0.00811439) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.01998 ± 0.00566424 (W 0.00755842) | 4.35484 ± 0.0146886 (W 0.00554462) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.21992 ± 0.110952 (W 0.00924691) | 18.7743 ± 0.195858 (W 0.0186789) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.23162 ± 0.247375 (W 0.00349154) | 19.1433 ± 0.130736 (W 0.0241357) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.457336 ± 0.000350552 (W 0.00235095) | 0.822615 ± 0.00164605 (W 0.00334665) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.456176 ± 0.0047622 (W 0.00285627) | 0.823684 ± 0.00478313 (W 0.00313718) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.69451 ± 0.010434 (W 0.00745605) | 13.4171 ± 0.050742 (W 0.0110497) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.68268 ± 0.0200265 (W 0.00828529) | 13.3492 ± 0.0752647 (W 0.0127507) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.53291 ± 0.00881387 (W 0.00646396) | 11.1557 ± 0.0240094 (W 0.0278787) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.53813 ± 0.00535484 (W 0.00563842) | 11.1893 ± 0.0438864 (W 0.0141302) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.419677 ± 0.00137074 (W 0.00133211) | 0.792655 ± 0.00275752 (W 0.00373438) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.420136 ± 0.0024106 (W 0.00149748) | 0.795815 ± 0.00326062 (W 0.0035611) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082757 ± 0.000797099 (W 0.000221448) | 0.090538 ± 6.50922e-05 (W 0.000983724) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.083157 ± 0.000924365 (W 0.000273083) | 0.091217 ± 0.000179258 (W 0.000153118) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.242012 ± 0.00217302 (W 0.00113066) | 0.358409 ± 0.00483789 (W 0.00107525) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.252972 ± 0.00723869 (W 0.00196471) | 0.359419 ± 0.00366322 (W 0.00102373) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.458186 ± 0.000973259 (W 0.00105279) | 1.01045 ± 0.00116976 (W 0.00149699) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.459406 ± 0.00193251 (W 0.001514) | 1.01002 ± 0.00226302 (W 0.00174472) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.783426 ± 0.00275164 (W 0.00211583) | 1.18582 ± 0.00251995 (W 0.00278442) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.792086 ± 0.00516235 (W 0.00252544) | 1.18793 ± 0.0033011 (W 0.00191336) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.81928 ± 0.010044 (W 0.00745886) | 5.36084 ± 0.0257556 (W 0.0223678) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.8311 ± 0.00687026 (W 0.00727739) | 5.3984 ± 0.0172698 (W 0.026995) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.5333 ± 0.215911 (W 0.0267858) | 22.6902 ± 0.316578 (W 0.0271521) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 12.0148 ± 0.361044 (W 0.567987) | 23.0105 ± 0.22613 (W 0.117118) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.607931 ± 0.00176117 (W 0.00311221) | 0.984699 ± 0.0059436 (W 0.00515623) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.615231 ± 0.00279951 (W 0.00270201) | 0.985369 ± 0.00509448 (W 0.00392197) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.2396 ± 0.0269624 (W 0.0136812) | 17.341 ± 0.574101 (W 0.0587156) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.4048 ± 0.0277143 (W 0.0216274) | 17.3261 ± 0.526589 (W 0.0339762) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.15234 ± 0.00605572 (W 0.0233483) | 14.5872 ± 0.065352 (W 0.027029) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.32047 ± 0.00926686 (W 0.0186286) | 14.6152 ± 0.0375048 (W 0.0218204) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.571593 ± 0.00234769 (W 0.00158694) | 0.97324 ± 0.000515933 (W 0.00246244) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.576962 ± 0.000995641 (W 0.00218447) | 0.974969 ± 0.0027214 (W 0.00371101) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037339 ± 1.1547e-05 (W 0.000130181) | 0.058068 ± 2.0502e-05 (W 0.00120065) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037889 ± 5.7735e-05 (W 0.000184919) | 0.058478 ± 0.000149778 (W 0.000128102) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103787 ± 0.000141905 (W 0.000494029) | 0.217663 ± 0.000919054 (W 0.00102164) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.104647 ± 0.000777014 (W 0.000544165) | 0.219023 ± 0.000823219 (W 0.000948729) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.214773 ± 0.000630582 (W 0.0012702) | 0.497764 ± 0.00169153 (W 0.00172511) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.215543 ± 0.00211472 (W 0.00149687) | 0.499714 ± 0.00151566 (W 0.00132047) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.349729 ± 0.00150879 (W 0.0014996) | 0.95872 ± 0.00436127 (W 0.00188352) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.348939 ± 0.000265141 (W 0.00138823) | 0.95862 ± 0.00397427 (W 0.000815025) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.15046 ± 0.00147842 (W 0.0025129) | 2.66319 ± 0.0027959 (W 0.0101714) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.15949 ± 0.00542603 (W 0.00244952) | 2.65863 ± 0.00658056 (W 0.0126872) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.42217 ± 0.00587955 (W 0.00741896) | 9.35246 ± 0.0330342 (W 0.00951406) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.41256 ± 0.0180677 (W 0.00590844) | 9.31607 ± 0.0248106 (W 0.0032503) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.003949 ± 5.11892e-05 (W 4.73202e-05) | 0.004 ± 1.57162e-05 (W 3.52732e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00403 ± 4.93288e-05 (W 6.49323e-05) | 0.00398 ± 2.64575e-05 (W 2.04939e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00909 ± 0.000130512 (W 0.000142302) | 0.008899 ± 0.000189579 (W 0.000115197) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.009109 ± 5.51392e-05 (W 0.000128819) | 0.00866 ± 0.000114136 (W 0.000164749) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02038 ± 0.000225389 (W 0.000184514) | 0.019629 ± 5.50757e-05 (W 0.000364924) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.021249 ± 0.000392726 (W 0.000503484) | 0.0194 ± 0.000228496 (W 0.000437921) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.029199 ± 0.000215174 (W 0.000275554) | 0.027259 ± 0.000122202 (W 0.000206954) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.031019 ± 0.000412189 (W 0.000355429) | 0.027029 ± 0.000136504 (W 0.000270185) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.136026 ± 0.000592205 (W 0.0010666) | 0.135295 ± 0.000969194 (W 0.000623378) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.136716 ± 0.00021362 (W 0.000708908) | 0.135086 ± 0.00063498 (W 0.00186002) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.858204 ± 0.00634212 (W 0.00302318) | 0.854643 ± 0.00876455 (W 0.00254621) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.858584 ± 0.00241881 (W 0.00223241) | 0.855803 ± 0.00512545 (W 0.00341602) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.049108 ± 0.00116248 (W 0.00172468) | 0.044359 ± 0.000541286 (W 0.000261945) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048339 ± 0.00059445 (W 0.000784191) | 0.044729 ± 0.000322739 (W 0.00091797) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.72284 ± 0.0175889 (W 0.00266685) | 1.68851 ± 0.0156428 (W 0.00455416) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.70794 ± 0.00559003 (W 0.00279456) | 1.67973 ± 0.0165287 (W 0.0079993) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.003339 ± 4.03361e-05 (W 2.55186e-05) | 0.00364 ± 2.64575e-05 (W 3.31994e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00433 ± 5.7735e-06 (W 5.52286e-05) | 0.00446 ± 3.60555e-05 (W 4.66905e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011619 ± 0.000106209 (W 0.000151352) | 0.0142 ± 0.0001905 (W 7.23623e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013269 ± 9.65764e-05 (W 0.000172853) | 0.01579 ± 0.000467148 (W 0.000533512) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023949 ± 6e-05 (W 0.000193779) | 0.033349 ± 0.000193477 (W 0.000542015) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026689 ± 0.000147309 (W 0.000135323) | 0.036439 ± 0.000398037 (W 0.000686292) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039449 ± 0.000172946 (W 0.000149353) | 0.064118 ± 0.000500899 (W 0.00138234) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044568 ± 0.000270186 (W 0.000320338) | 0.070128 ± 0.000451811 (W 0.00112383) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129746 ± 0.000268887 (W 0.00125405) | 0.285731 ± 0.00263016 (W 0.00363333) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222663 ± 0.000527763 (W 0.000843653) | 0.309051 ± 0.00129347 (W 0.00580473) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.544733 ± 0.00166064 (W 0.00297054) | 1.17933 ± 0.0124275 (W 0.0532297) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.930231 ± 0.00223773 (W 0.00335217) | 1.29999 ± 0.0308507 (W 0.0475498) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086547 ± 0.00138009 (W 0.000721614) | 0.157195 ± 0.000360046 (W 0.00169485) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094837 ± 0.000655922 (W 0.000619814) | 0.163265 ± 0.0012248 (W 0.00212614) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.3936 ± 0.00405718 (W 0.00282357) | 2.51385 ± 0.00264161 (W 0.0135761) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53452 ± 0.000447784 (W 0.00302172) | 2.65825 ± 0.00360201 (W 0.0130695) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02579 ± 0.00189759 (W 0.00151725) | 1.54309 ± 0.0595033 (W 0.118317) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14845 ± 0.00534207 (W 0.004544) | 1.76726 ± 0.0856783 (W 0.0872983) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050049 ± 0.000503048 (W 0.000309691) | 0.076028 ± 0.00824231 (W 0.00624034) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057409 ± 0.000701648 (W 0.000357715) | 0.084298 ± 0.00525407 (W 0.0109258) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00628 ± 8.14453e-05 (W 5.01318e-05) | 0.00558 ± 5.03322e-05 (W 3.97643e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007209 ± 7.64875e-05 (W 5.80103e-05) | 0.0065 ± 6.75056e-05 (W 3.58218e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02471 ± 5.56776e-05 (W 9.6422e-05) | 0.023589 ± 0.000285715 (W 6.99871e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026209 ± 0.000315647 (W 7.50347e-05) | 0.025379 ± 0.000202237 (W 0.000161936) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059078 ± 0.00019218 (W 0.000773841) | 0.055858 ± 0.00146647 (W 0.000798504) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061438 ± 0.000181475 (W 0.000301904) | 0.059128 ± 0.00100504 (W 0.000826406) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135625 ± 0.00421517 (W 0.000499052) | 0.124826 ± 0.000614898 (W 0.000603175) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.139456 ± 0.000646364 (W 0.000822679) | 0.129016 ± 0.00179257 (W 0.00139299) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.533593 ± 0.0173345 (W 0.00785187) | 0.839424 ± 0.00210471 (W 0.00231296) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.602201 ± 0.00172471 (W 0.0043635) | 0.778885 ± 0.00243738 (W 0.00440801) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.16853 ± 0.00911278 (W 0.0044655) | 5.99973 ± 0.0301416 (W 0.0118705) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.40077 ± 0.0107568 (W 0.00950733) | 5.65909 ± 0.0204981 (W 0.0161238) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.205743 ± 0.00312266 (W 0.00479216) | 0.31931 ± 0.000785451 (W 0.00164307) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.211323 ± 0.00057111 (W 0.00162286) | 0.300541 ± 0.00124559 (W 0.0025317) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.02875 ± 0.0327318 (W 0.0433415) | 6.27928 ± 0.0195774 (W 0.0159737) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.68898 ± 0.0276091 (W 0.0484985) | 5.92913 ± 0.0111695 (W 0.0143296) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.47351 ± 1.15807 (W 0.0100442) | 12.4343 ± 0.0448057 (W 0.0232936) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.98223 ± 0.0234519 (W 0.0132942) | 11.5354 ± 0.186838 (W 0.02616) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.296971 ± 0.00230773 (W 0.00137267) | 0.549563 ± 0.00852973 (W 0.00524875) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.2912 ± 0.00182938 (W 0.000810105) | 0.555463 ± 0.0174058 (W 0.00582747) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00134 ± 1.52753e-05 (W 8.94427e-06) | 0.00129 ± 5.7735e-06 (W 1.51658e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 1.73205e-05 (W 3.4641e-05) | 0.00166 ± 2.08167e-05 (W 3.2912e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00571 ± 1e-05 (W 1.63463e-05) | 0.00564 ± 2.3094e-05 (W 4.60435e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.006749 ± 3.00056e-05 (W 3.84994e-05) | 0.006579 ± 1.00167e-05 (W 4.10146e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01109 ± 8.73689e-05 (W 3.81615e-05) | 0.014059 ± 4.93288e-05 (W 0.000321119) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01313 ± 3.66106e-05 (W 5.38544e-05) | 0.016719 ± 6.08276e-05 (W 0.000340808) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02018 ± 7.93725e-05 (W 0.000112327) | 0.027349 ± 0.000641327 (W 0.00119757) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.024 ± 0.000128415 (W 0.000156238) | 0.031799 ± 0.000947435 (W 0.000754672) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.067938 ± 0.000165742 (W 0.000618428) | 0.135006 ± 0.00200439 (W 0.00386874) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.081278 ± 0.000650223 (W 0.000430921) | 0.148585 ± 0.00379015 (W 0.00442855) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.233913 ± 0.000248255 (W 0.00125994) | 0.395147 ± 0.014831 (W 0.0284823) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.284071 ± 0.000794124 (W 0.00152893) | 0.466426 ± 0.0150508 (W 0.0256474) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 0 (W 1.78885e-05) | 0.00051 ± 1e-05 (W 1.14018e-05) | 0.0003 ± 5.7735e-06 (W 2.60768e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.90× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00121 ± 5.7735e-06 (W 2.16795e-05) | 0.0011 ± 1.73205e-05 (W 1.41421e-05) | 0.00058 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00188 ± 5.7735e-06 (W 2.34563e-05) | 0.00177 ± 2.3094e-05 (W 1.54984e-05) | 0.00088 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00281 ± 2.64575e-05 (W 4.26615e-05) | 0.00256 ± 1e-05 (W 1.64317e-05) | 0.00125 ± 0 (W 1.81659e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00759 ± 6.65833e-05 (W 4.6478e-05) | 0.00715 ± 2.3094e-05 (W 2.3816e-05) | 0.0032 ± 1.1547e-05 (W 1.48324e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.37× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.017759 ± 0.000332656 (W 0.000123516) | 0.017849 ± 0.000247771 (W 0.000312212) | 0.01013 ± 6.7159e-05 (W 4.31532e-05) | · | 🔴 colmat 1.75× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 2.51661e-05 (W 2.47022e-05) | 0.004029 ± 2.85832e-05 (W 3.14674e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 3.05505e-05 (W 7.81102e-05) | 0.00495 ± 1.73205e-05 (W 4.98718e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012299 ± 0.000105832 (W 7.39615e-05) | 0.01456 ± 0.000101737 (W 0.000346096) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014019 ± 7.26659e-05 (W 3.39013e-05) | 0.016339 ± 8.99463e-05 (W 0.000517722) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025379 ± 0.000314118 (W 0.000163787) | 0.032339 ± 0.000155349 (W 0.000336675) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028029 ± 0.000300888 (W 0.000276405) | 0.035509 ± 0.000355387 (W 0.000495164) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040848 ± 0.000436815 (W 0.00025577) | 0.063357 ± 0.000631934 (W 0.00105168) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044669 ± 0.000404117 (W 0.000276827) | 0.067777 ± 0.00164715 (W 0.00115999) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.133824 ± 0.000249482 (W 0.000902542) | 0.265332 ± 0.00273436 (W 0.00477146) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.220891 ± 0.000837593 (W 0.0016326) | 0.293301 ± 0.00135638 (W 0.00458438) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.510574 ± 0.00300223 (W 0.0020625) | 1.10201 ± 0.0226272 (W 0.0400008) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.922591 ± 0.00587407 (W 0.00381147) | 1.18844 ± 0.0183466 (W 0.0277163) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0057 ± 0.000111132 (W 3.36482e-05) | 0.019849 ± 0.000186388 (W 0.000183751) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.018769 ± 9.70069e-05 (W 0.000143907) | 0.093527 ± 0.000471275 (W 0.00132627) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.041739 ± 8.66025e-05 (W 0.00019892) | 0.182224 ± 0.000674648 (W 0.0019906) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.078568 ± 0.000498359 (W 0.000411891) | 0.267711 ± 0.00358923 (W 0.000892479) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.32247 ± 0.00137715 (W 0.00141241) | 0.759687 ± 0.00461164 (W 0.0038437) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.20342 ± 0.00154668 (W 0.001768) | 2.16856 ± 0.00674861 (W 0.00947371) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.241502 ± 0.000965162 (W 0.00122556) | 0.483995 ± 0.00296297 (W 0.00149617) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.41086 ± 0.0162601 (W 0.0031048) | 6.57557 ± 0.0225807 (W 0.0179728) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.01541 ± 0.00519774 (W 0.00419584) | 2.19538 ± 0.00270934 (W 0.00819064) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.104246 ± 0.000761713 (W 0.000175412) | 0.135796 ± 0.000316697 (W 0.00120625) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011229 ± 0.000246841 (W 6.73958e-05) | 0.0258 ± 0.0001155 (W 0.000278586) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012609 ± 0.000233624 (W 0.000123066) | 0.027529 ± 0.000156312 (W 0.000241021) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.039549 ± 2.51661e-05 (W 0.000172743) | 0.113696 ± 0.000355012 (W 0.000875278) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.042179 ± 0.000383141 (W 0.000217755) | 0.116637 ± 0.000177314 (W 0.000946857) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.083997 ± 0.000504857 (W 0.000215859) | 0.224513 ± 0.00254552 (W 0.00106545) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.089188 ± 0.000396334 (W 0.000582304) | 0.228432 ± 0.0015753 (W 0.00178832) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.141886 ± 0.000664964 (W 0.000277817) | 0.32997 ± 0.00223355 (W 0.00165885) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.167804 ± 0.00105 (W 0.00139456) | 0.355749 ± 0.00273949 (W 0.00151176) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.452806 ± 0.00224239 (W 0.00178013) | 0.883042 ± 0.00973481 (W 0.00379749) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.608331 ± 0.00178373 (W 0.00193428) | 1.02915 ± 0.0202191 (W 0.00190766) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.86279 ± 0.000510147 (W 0.00425617) | 2.82876 ± 0.0195684 (W 0.00963395) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.50685 ± 0.00314199 (W 0.0051536) | 3.48357 ± 0.0167509 (W 0.017617) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.30243 ± 0.00121485 (W 0.00173288) | 0.535793 ± 0.00117784 (W 0.002799) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.394217 ± 0.000512081 (W 0.00204175) | 0.572342 ± 0.0120315 (W 0.0129039) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 6.15353 ± 0.0171797 (W 0.00721313) | 8.57269 ± 0.0392748 (W 0.0128229) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.65913 ± 0.0413164 (W 0.0157235) | 9.08457 ± 0.777739 (W 0.287734) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.14755 ± 0.00458168 (W 0.00266703) | 2.33617 ± 0.00396444 (W 0.00736012) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.30878 ± 0.005061 (W 0.00514992) | 2.55041 ± 0.0162684 (W 0.00893396) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.114676 ± 0.000670895 (W 0.000440754) | 0.150525 ± 0.00132787 (W 0.00132587) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.166884 ± 0.00284143 (W 0.00400549) | 0.162655 ± 0.000979234 (W 0.00192999) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033379 ± 0.000278388 (W 7.79102e-05) | 0.072638 ± 0.000266271 (W 7.62056e-05) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033389 ± 0.000311341 (W 0.000123491) | 0.072688 ± 1.18462e-05 (W 0.00013236) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.117096 ± 0.000383563 (W 0.00027234) | 0.265512 ± 0.000246644 (W 0.000971298) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117716 ± 0.000773585 (W 0.000307482) | 0.264802 ± 0.000205508 (W 0.00110927) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.259982 ± 0.000686319 (W 0.00166233) | 0.575122 ± 0.00184849 (W 0.0010943) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.260012 ± 0.00107271 (W 0.000982795) | 0.574102 ± 0.00103568 (W 0.00234674) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.468745 ± 0.00268972 (W 0.00163763) | 0.928821 ± 0.00212226 (W 0.00145667) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.468515 ± 0.00150011 (W 0.00152719) | 0.929101 ± 0.00130539 (W 0.000902541) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.95023 ± 0.00522402 (W 0.00295033) | 4.23684 ± 0.00263198 (W 0.00512363) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.95167 ± 0.00346964 (W 0.00709411) | 4.25617 ± 0.0332314 (W 0.00501668) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.70151 ± 0.0039884 (W 0.00913323) | 18.2094 ± 0.137726 (W 0.0220941) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.6854 ± 0.0252263 (W 0.0038827) | 18.2139 ± 0.0974124 (W 0.0143604) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.421977 ± 0.000788057 (W 0.00140653) | 0.799005 ± 0.00373847 (W 0.00441938) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.422647 ± 0.00113534 (W 0.00213942) | 0.795475 ± 0.00201107 (W 0.00270097) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.48064 ± 0.018518 (W 0.0141744) | 11.2604 ± 0.112131 (W 0.0150008) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.47242 ± 0.00767362 (W 0.0082477) | 11.2443 ± 0.122142 (W 0.0134276) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.59458 ± 0.00996709 (W 0.00994839) | 13.3865 ± 0.0663044 (W 0.0157357) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.5832 ± 0.000199803 (W 0.00763053) | 13.4089 ± 0.613966 (W 0.0205865) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.454736 ± 0.000768136 (W 0.00323312) | 0.825404 ± 0.00786588 (W 0.00487436) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.455915 ± 0.00331427 (W 0.0015441) | 0.827844 ± 0.00221419 (W 0.0039008) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.086127 ± 0.00470006 (W 0.0004047) | 0.097047 ± 0.000525198 (W 0.000884551) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085967 ± 0.000439811 (W 0.000277659) | 0.097187 ± 9.53939e-05 (W 0.000764418) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.238202 ± 0.00043359 (W 0.00122202) | 0.360448 ± 0.000261069 (W 0.00111746) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.246592 ± 0.000550757 (W 0.00178304) | 0.361409 ± 0.00216317 (W 0.00122662) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.462945 ± 0.00132478 (W 0.00143971) | 1.00516 ± 0.00107194 (W 0.00100744) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.463516 ± 0.000828328 (W 0.00171422) | 1.00623 ± 0.00168365 (W 0.00132513) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.779955 ± 0.00121983 (W 0.00279975) | 1.19375 ± 0.00386631 (W 0.00971924) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.782075 ± 0.000866978 (W 0.00238376) | 1.19322 ± 0.00440591 (W 0.00407342) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.74839 ± 0.00955914 (W 0.00706258) | 5.36329 ± 0.0173805 (W 0.0230877) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.76302 ± 0.00590619 (W 0.0055709) | 5.40104 ± 0.0176664 (W 0.0165962) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.8503 ± 0.0241558 (W 0.0164962) | 22.1484 ± 0.0178202 (W 0.0424043) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 10.9399 ± 0.0262587 (W 0.0144866) | 22.2182 ± 0.0333174 (W 0.106828) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.577952 ± 0.0025269 (W 0.00188318) | 0.978079 ± 0.00327822 (W 0.00659047) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.579911 ± 0.00219476 (W 0.00224201) | 0.986199 ± 0.00346463 (W 0.0011973) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.20517 ± 0.0221524 (W 0.016106) | 14.7283 ± 0.0684331 (W 0.0288058) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.32986 ± 0.0597165 (W 0.0196493) | 14.7595 ± 0.0698093 (W 0.0408772) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.207 ± 0.0250836 (W 0.0176801) | 16.3312 ± 0.52718 (W 0.0346149) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.4009 ± 0.00902648 (W 0.0156064) | 16.417 ± 0.0347691 (W 0.0283086) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.61014 ± 0.00145864 (W 0.00333979) | 0.972349 ± 0.0106264 (W 0.00375572) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.615521 ± 0.00330965 (W 0.00158019) | 0.9759 ± 0.00410659 (W 0.00291334) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037438 ± 0.000153266 (W 0.000186425) | 0.057838 ± 0.000240069 (W 0.00010362) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037719 ± 0.00010724 (W 0.00013876) | 0.058508 ± 0.00024924 (W 0.000144341) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.103377 ± 0.000553887 (W 0.000456708) | 0.217244 ± 0.0011281 (W 0.000513996) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103546 ± 0.000564801 (W 0.000339691) | 0.217213 ± 0.00148323 (W 0.0011125) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.214673 ± 0.00158184 (W 0.00115313) | 0.496644 ± 0.00152907 (W 0.00185923) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.215483 ± 0.00147968 (W 0.000718289) | 0.500724 ± 0.00277307 (W 0.0015163) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.347039 ± 0.00106275 (W 0.00224988) | 0.96077 ± 0.0018469 (W 0.00164441) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.347779 ± 0.001068 (W 0.00147687) | 0.96224 ± 0.00070342 (W 0.00119755) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.13031 ± 0.00339338 (W 0.00269884) | 2.63609 ± 0.00744573 (W 0.0129867) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.13274 ± 0.00122241 (W 0.00439557) | 2.65845 ± 0.0121198 (W 0.0107549) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.29773 ± 0.0142485 (W 0.0109881) | 9.13935 ± 0.0260609 (W 0.00855325) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.29539 ± 0.0107284 (W 0.00723242) | 9.09192 ± 0.0440674 (W 0.0115936) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00411 ± 5.50757e-05 (W 0.000131313) | 0.00436 ± 2e-05 (W 4.3359e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00415 ± 9.29157e-05 (W 9.88433e-05) | 0.004389 ± 3.5171e-05 (W 2.58844e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.00908 ± 0.000131683 (W 0.000237828) | 0.008699 ± 0.0001205 (W 0.00019976) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00905 ± 0.000164743 (W 0.000164503) | 0.00861 ± 6.35085e-06 (W 0.000229609) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.018239 ± 8.46778e-05 (W 0.000375625) | 0.017509 ± 0.000114849 (W 0.000246543) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.01862 ± 0.0001006 (W 0.000295347) | 0.01732 ± 0.000119654 (W 0.000185435) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.030769 ± 0.000297377 (W 0.000267862) | 0.029499 ± 0.00022745 (W 0.000138311) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030349 ± 0.000225462 (W 0.000208519) | 0.029899 ± 0.000195021 (W 0.00022753) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.140625 ± 0.00032997 (W 0.000859606) | 0.140926 ± 0.000614356 (W 0.000666906) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.141146 ± 0.000336646 (W 0.00118433) | 0.140706 ± 0.000778805 (W 0.000970376) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.870583 ± 0.00954888 (W 0.00255861) | 0.852403 ± 0.00274268 (W 0.00254726) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.872223 ± 0.00279694 (W 0.0021651) | 0.851193 ± 0.00413965 (W 0.00268972) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.052878 ± 0.000280571 (W 0.000923551) | 0.050679 ± 0.000376975 (W 0.000313799) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.053558 ± 0.000170392 (W 0.000182204) | 0.050548 ± 0.000406264 (W 0.000427461) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.72528 ± 0.0108744 (W 0.00405276) | 1.92942 ± 0.00241554 (W 0.00778164) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.7227 ± 0.00195003 (W 0.00665832) | 1.93176 ± 0.0659934 (W 0.00906669) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00694 ± 5.7735e-06 (W 2.72433e-05) | 0.00657 ± 2.08167e-05 (W 2.35627e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00849 ± 6.1101e-05 (W 5.91971e-05) | 0.00632 ± 2.3094e-05 (W 5.13245e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028159 ± 0.000264575 (W 0.000742122) | 0.030259 ± 0.000117898 (W 0.000244397) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028699 ± 0.000353695 (W 0.000218815) | 0.024799 ± 0.000324048 (W 0.000642863) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059728 ± 0.00052653 (W 0.000542098) | 0.073337 ± 0.00051844 (W 0.000639856) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067108 ± 0.000716682 (W 0.00140286) | 0.059938 ± 0.000217025 (W 0.00152875) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.098717 ± 0.00147768 (W 0.000783543) | 0.201883 ± 0.00260415 (W 0.00285886) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100927 ± 0.000970069 (W 0.000429767) | 0.121136 ± 0.00094671 (W 0.0016179) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.348099 ± 0.00155346 (W 0.00218653) | 1.5765 ± 0.0130375 (W 0.0232705) | - | 🔵 colmat 4.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.556143 ± 0.00207977 (W 0.00254876) | 0.554673 ± 0.00207274 (W 0.00560983) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.51857 ± 0.00422718 (W 0.00279298) | 9.85064 ± 0.198011 (W 0.137684) | - | 🔵 colmat 6.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.45815 ± 0.0134842 (W 0.00401965) | 4.01876 ± 0.0224506 (W 0.0288415) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.289001 ± 0.00110286 (W 0.00121726) | 0.599831 ± 0.00124573 (W 0.00325693) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31325 ± 0.00146729 (W 0.00124616) | 0.3148 ± 0.00437308 (W 0.00162323) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.0335 ± 0.0210588 (W 0.0126774) | 22.1065 ± 0.0937117 (W 0.0781389) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.12071 ± 0.0477458 (W 0.0349008) | 8.95929 ± 0.0145569 (W 0.0245845) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68051 ± 0.0104026 (W 0.00934156) | 28.1951 ± 6.35755 (W 6.14478) | - | 🔵 colmat 10.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.54298 ± 0.00429472 (W 0.0573606) | 9.43576 ± 0.191482 (W 0.391025) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.116836 ± 0.0012534 (W 0.00181452) | 1.23242 ± 0.282759 (W 0.220848) | - | 🔵 colmat 10.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.190084 ± 0.00224282 (W 0.00127327) | 0.269302 ± 0.00213302 (W 0.0155417) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00823 ± 8.68159e-05 (W 2.59673e-05) | 0.007109 ± 1.48436e-05 (W 4.07578e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01103 ± 0.000235797 (W 5.05401e-05) | 0.0082 ± 3.05505e-05 (W 3.63346e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037398 ± 3.23574e-05 (W 3.3663e-05) | 0.034759 ± 0.000119304 (W 6.03092e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045578 ± 0.000115659 (W 0.000102505) | 0.037699 ± 5.61278e-05 (W 6.8163e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.113496 ± 0.000804632 (W 0.000487942) | 0.099727 ± 0.000168028 (W 6.30079e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.138106 ± 0.000300617 (W 0.00181989) | 0.108837 ± 0.000327414 (W 0.00146794) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.199844 ± 0.00134389 (W 0.0013067) | 0.238582 ± 0.0006502 (W 0.00102018) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.229673 ± 0.00190088 (W 0.00134717) | 0.252632 ± 0.000863655 (W 0.00157553) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.805625 ± 0.00218578 (W 0.00166503) | 2.28462 ± 0.00283542 (W 0.00722706) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01764 ± 0.00545795 (W 0.00216335) | 2.15823 ± 0.00825703 (W 0.00477026) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.86315 ± 0.00106769 (W 0.00725975) | 12.9425 ± 0.0662564 (W 0.0160482) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.82585 ± 0.0140005 (W 0.010719) | 13.0223 ± 0.0307019 (W 0.0102373) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.392658 ± 0.00235544 (W 0.00203906) | 0.895361 ± 0.00200597 (W 0.00227992) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.421157 ± 0.00102053 (W 0.00207934) | 0.664999 ± 0.00286655 (W 0.00375717) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.1521 ± 0.0153203 (W 0.0266965) | 33.0814 ± 0.0223908 (W 0.0789372) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 11.9434 ± 0.0288453 (W 0.0404489) | 17.7967 ± 0.0574916 (W 0.0215954) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.25716 ± 0.00278053 (W 0.00833895) | 11.4476 ± 0.0171559 (W 0.00947254) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.535 ± 0.085719 (W 0.0400219) | 29.8636 ± 0.959806 (W 0.739227) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.258922 ± 0.000607975 (W 0.00192859) | 0.573052 ± 0.00174096 (W 0.00254769) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.414057 ± 0.0032298 (W 0.00172445) | 0.95479 ± 0.00925795 (W 0.00204043) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00856 ± 2.91605e-05 (W 3.82126e-05) | 0.006 ± 1.09697e-05 (W 1.52381e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00813 ± 2.60832e-05 (W 4.14162e-05) | 0.008039 ± 2.28108e-05 (W 4.58279e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046978 ± 3.4641e-05 (W 0.000121776) | 0.046109 ± 3.9879e-05 (W 1.58209e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044649 ± 2.08167e-05 (W 9.50326e-05) | 0.044569 ± 4.04145e-05 (W 0.000156564) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070277 ± 0.000104245 (W 0.000196833) | 0.071458 ± 0.014503 (W 0.0876626) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067858 ± 4.93288e-05 (W 0.000157861) | 0.071398 ± 0.000146277 (W 0.000275743) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121667 ± 0.000282206 (W 0.000169877) | 0.331539 ± 0.000947966 (W 0.16666) | - | 🔵 colmat 2.72× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120607 ± 0.000196826 (W 0.000862608) | 0.134335 ± 0.00145418 (W 0.00194961) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.367328 ± 0.000995746 (W 0.00149588) | 0.788395 ± 0.19043 (W 0.105908) | - | 🔵 colmat 2.15× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.351229 ± 0.000668431 (W 0.00165636) | 0.437516 ± 0.00467126 (W 0.0102554) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11654 ± 0.000990707 (W 0.00403998) | 2.24658 ± 0.16211 (W 0.24) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.10852 ± 0.00715651 (W 0.00284247) | 1.96326 ± 0.0287605 (W 0.0393822) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00077 ± 1.52753e-05 (W 1.78885e-05) | 0.00063 ± 1e-05 (W 2.07364e-05) | 0.00068 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00169 ± 1.73205e-05 (W 2.19089e-05) | 0.00145 ± 2e-05 (W 2.32852e-05) | 0.0015 ± 1.1547e-05 (W 1.58114e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00295 ± 1.48436e-05 (W 2.73861e-05) | 0.00258 ± 1.52753e-05 (W 2.16795e-05) | 0.00256 ± 5.7735e-07 (W 2.23875e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 5.7735e-06 (W 2.34563e-05) | 0.00371 ± 2.08167e-05 (W 1.51658e-05) | 0.00382 ± 9.50438e-06 (W 2.15453e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010739 ± 1.51767e-05 (W 6.46931e-05) | 0.010069 ± 9.17987e-05 (W 2.955e-05) | 0.01122 ± 3.80832e-05 (W 5.17136e-05) | 🔴 colmat 1.07× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.0259 ± 0.00022354 (W 0.000211599) | 0.02491 ± 0.000230167 (W 0.000125639) | 0.037389 ± 0.000110937 (W 0.000124073) | · | 🔵 colmat 1.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00769 ± 7.59408e-05 (W 5.94407e-05) | 0.00721 ± 3.05505e-05 (W 5.18768e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00963 ± 1e-05 (W 6.91535e-05) | 0.007159 ± 7.5831e-05 (W 4.95096e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026669 ± 3.98372e-05 (W 0.000245092) | 0.030739 ± 0.000170098 (W 0.000386355) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030609 ± 8.544e-05 (W 0.000156205) | 0.025749 ± 0.000122882 (W 0.000752085) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052288 ± 0.000150444 (W 0.000269907) | 0.071027 ± 0.000439807 (W 0.000321481) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068547 ± 0.00020576 (W 0.00170179) | 0.060589 ± 0.000202724 (W 0.00167463) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.083937 ± 0.000415592 (W 0.000532409) | 0.161525 ± 0.000701712 (W 0.00125057) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.102027 ± 0.000465951 (W 0.000703447) | 0.119436 ± 0.000240639 (W 0.00139813) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.336329 ± 0.00047297 (W 0.00141652) | 1.1729 ± 0.0126914 (W 0.0217551) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.384498 ± 0.00119559 (W 0.00209557) | 0.528153 ± 0.000278981 (W 0.00429332) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.41362 ± 0.00321712 (W 0.00325287) | 7.62217 ± 0.256237 (W 0.142573) | - | 🔵 colmat 5.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.68401 ± 0.00241011 (W 0.00686017) | 3.81041 ± 0.0346348 (W 0.0448251) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02016 ± 0.000170119 (W 5.62165e-05) | 0.032649 ± 0.000222785 (W 0.000348741) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.046639 ± 0.000496622 (W 0.000108029) | 0.161505 ± 0.000934455 (W 0.00141979) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.137616 ± 0.00044459 (W 0.000888341) | 0.323108 ± 0.00216332 (W 0.00195217) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.212433 ± 0.000445571 (W 0.000960407) | 0.529013 ± 0.00183505 (W 0.0019037) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.630481 ± 0.0033148 (W 0.00303395) | 2.0766 ± 0.0136017 (W 0.0128484) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.73491 ± 0.0124036 (W 0.00987072) | 11.6877 ± 0.10603 (W 0.0397945) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.500235 ± 0.00051485 (W 0.00171238) | 2.06152 ± 0.0558564 (W 0.052082) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 8.86485 ± 0.032196 (W 0.0197897) | 47.0366 ± 0.109113 (W 0.232349) | - | 🔵 colmat 5.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.47356 ± 0.0324852 (W 0.0179967) | 7.76852 ± 0.027717 (W 0.0121291) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.432756 ± 0.000441852 (W 0.00275836) | 0.450036 ± 0.00359223 (W 0.00377895) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034899 ± 0.000197315 (W 6.83901e-05) | 0.046478 ± 7.01926e-05 (W 0.000401116) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024349 ± 2.58908e-05 (W 5.84654e-05) | 0.041969 ± 0.000420544 (W 0.000782511) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.081138 ± 0.000183785 (W 0.000366838) | 0.204284 ± 0.00161835 (W 0.00133284) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.081897 ± 0.000455741 (W 0.000157985) | 0.151616 ± 0.000858928 (W 0.000914212) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.195693 ± 0.00100971 (W 0.00144778) | 0.393118 ± 0.00278299 (W 0.00223246) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.222732 ± 0.00113958 (W 0.0014643) | 0.31627 ± 0.0051796 (W 0.00170385) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.32461 ± 0.000731476 (W 0.00133313) | 0.657089 ± 0.00444866 (W 0.00252434) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.384758 ± 0.00073867 (W 0.0015576) | 0.520234 ± 0.00300117 (W 0.00243221) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.9623 ± 0.00528197 (W 0.00262914) | 2.42468 ± 0.0079564 (W 0.00765844) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.31073 ± 0.00200395 (W 0.00427431) | 1.82333 ± 0.0626172 (W 0.00385787) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.07485 ± 0.0210627 (W 0.0147177) | 14.0936 ± 0.0445436 (W 0.0283985) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 6.10863 ± 0.0109429 (W 0.0094438) | 8.96269 ± 0.213604 (W 0.0144142) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.66041 ± 0.00304131 (W 0.00300007) | 2.15135 ± 0.018111 (W 0.0490544) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.861632 ± 0.00712927 (W 0.00203537) | 1.18369 ± 0.029675 (W 0.0257444) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 18.2263 ± 0.105696 (W 0.0682602) | 53.8658 ± 0.25583 (W 0.339595) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 20.4994 ± 0.089864 (W 0.0177643) | 26.8604 ± 0.961748 (W 1.7462) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.77428 ± 0.032294 (W 0.00990377) | 8.15051 ± 0.00706442 (W 0.0102207) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.73977 ± 0.0758654 (W 0.0358297) | 11.8863 ± 0.0877783 (W 0.0326912) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.457366 ± 0.00190384 (W 0.00323636) | 0.481015 ± 0.00280656 (W 0.00375419) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.336959 ± 0.00030271 (W 0.00165707) | 0.449096 ± 0.026919 (W 0.00229176) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039619 ± 5.50757e-05 (W 0.000113847) | 0.078148 ± 0.000114136 (W 9.53693e-05) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039898 ± 0.000294228 (W 4.9933e-05) | 0.078438 ± 0.000190474 (W 0.00198055) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150215 ± 0.000275155 (W 0.000858194) | 0.29749 ± 0.000191364 (W 0.000952182) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.153465 ± 0.000378197 (W 0.000228618) | 0.29772 ± 0.000147751 (W 0.00122496) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360169 ± 0.00174374 (W 0.00130712) | 0.686039 ± 0.000932863 (W 0.00129723) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.361119 ± 0.00132744 (W 0.000775219) | 0.679689 ± 0.00600238 (W 0.00132393) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.686488 ± 0.00289958 (W 0.00256228) | 1.20224 ± 0.000915236 (W 0.00102171) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.690758 ± 0.00399688 (W 0.00233662) | 1.20293 ± 0.00131223 (W 0.00356821) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.87829 ± 0.035976 (W 0.0715492) | 6.33789 ± 0.017153 (W 0.00571302) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.93198 ± 0.0516365 (W 0.0730816) | 6.36194 ± 0.00434914 (W 0.0088543) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.9348 ± 0.0890347 (W 0.269472) | 29.16 ± 0.0479065 (W 0.0375249) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 15.8126 ± 0.892499 (W 0.507735) | 29.0979 ± 0.794614 (W 0.0324446) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.696808 ± 0.00382896 (W 0.00236257) | 1.14463 ± 0.00137432 (W 0.0104764) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.701038 ± 0.00189727 (W 0.00380663) | 1.14978 ± 0.0077959 (W 0.00385013) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.9542 ± 0.051558 (W 0.0515892) | 23.9206 ± 0.0597997 (W 0.0293985) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.9547 ± 0.051949 (W 0.0742307) | 23.8632 ± 0.121513 (W 0.0456032) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.0679 ± 0.0841519 (W 0.0567288) | 19.9382 ± 0.0322599 (W 0.0312282) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.0166 ± 0.0287941 (W 0.0624549) | 19.9843 ± 0.101708 (W 0.0161462) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.657879 ± 0.000560357 (W 0.00205257) | 1.09119 ± 0.00092145 (W 0.00489521) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.65803 ± 0.000757258 (W 0.00192492) | 1.08911 ± 0.00320087 (W 0.00620358) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100367 ± 0.000940018 (W 6.79426e-05) | 0.112276 ± 0.000195398 (W 0.00100097) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.102417 ± 0.00147706 (W 0.000231009) | 0.114027 ± 0.000481906 (W 0.000972008) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.300421 ± 0.00087276 (W 0.00106622) | 0.416537 ± 0.00127304 (W 0.00111476) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.30232 ± 0.000739561 (W 0.00114041) | 0.415237 ± 0.00067011 (W 0.00101513) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.61821 ± 0.00270729 (W 0.00216414) | 1.18581 ± 0.00116966 (W 0.00257651) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.617981 ± 0.00102144 (W 0.00365373) | 1.18616 ± 0.00073328 (W 0.00149643) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.10404 ± 0.00397499 (W 0.00278888) | 1.58397 ± 0.00174748 (W 0.00394052) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.10983 ± 0.00344793 (W 0.00324799) | 1.59918 ± 0.02125 (W 0.00521022) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.37928 ± 0.0663975 (W 0.094858) | 7.98563 ± 0.00653947 (W 0.0153319) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.32036 ± 0.0313343 (W 0.0567879) | 7.96305 ± 0.0360693 (W 0.0452342) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.4823 ± 0.164931 (W 0.307674) | 36.4374 ± 0.0800388 (W 0.0317977) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.3172 ± 0.129486 (W 0.227385) | 36.6082 ± 0.0735689 (W 0.134224) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.9677 ± 0.00658076 (W 0.00522719) | 1.40774 ± 0.00483585 (W 0.00610866) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.977339 ± 0.00252093 (W 0.00510518) | 1.41797 ± 0.00773988 (W 0.00547119) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 24.214 ± 0.0667033 (W 0.0622342) | 32.554 ± 0.0386552 (W 0.0479332) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 24.4339 ± 0.0669234 (W 0.0684216) | 32.6907 ± 0.0332213 (W 0.0637543) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.5423 ± 0.0660558 (W 0.0574336) | 28.7303 ± 0.00393783 (W 0.0380956) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.603 ± 0.0806777 (W 0.110982) | 29.0017 ± 0.0623467 (W 0.0639062) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.937221 ± 0.0032488 (W 0.00316371) | 1.40955 ± 0.00586376 (W 0.00501587) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.940391 ± 0.00227404 (W 0.00154749) | 1.42261 ± 0.0141718 (W 0.00596891) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047528 ± 0.000154522 (W 0.000115539) | 0.068847 ± 0.000216472 (W 0.000112144) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048068 ± 0.00026704 (W 0.000147808) | 0.069127 ± 0.000117772 (W 0.000702477) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134226 ± 0.000899767 (W 0.000239053) | 0.255562 ± 0.000510979 (W 0.000840964) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135386 ± 0.000604266 (W 0.000287025) | 0.255782 ± 0.000877857 (W 0.000856017) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.290981 ± 0.000903493 (W 0.00092503) | 0.574822 ± 0.00180001 (W 0.00140491) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291451 ± 0.00112434 (W 0.00157333) | 0.574922 ± 0.000972471 (W 0.00179168) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.501154 ± 0.000509772 (W 0.00205403) | 1.15985 ± 0.00101259 (W 0.00146785) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.502305 ± 0.00182133 (W 0.00128614) | 1.1635 ± 0.000884624 (W 0.000784577) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.77138 ± 0.00431357 (W 0.00386127) | 4.09835 ± 0.0822895 (W 0.083504) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.77606 ± 0.00170154 (W 0.00434211) | 4.16252 ± 0.0703329 (W 0.0794638) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.35576 ± 0.0189915 (W 0.00923966) | 16.4943 ± 0.0456344 (W 0.015674) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.35515 ± 0.0305824 (W 0.0115865) | 15.9812 ± 0.0435905 (W 0.0122956) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.006539 ± 0.00012644 (W 0.000133638) | 0.009189 ± 5.48361e-05 (W 8.29892e-05) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00646 ± 6.55744e-05 (W 0.000102236) | 0.00916 ± 3.49333e-05 (W 5.41128e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022069 ± 0.000265249 (W 0.000185645) | 0.02169 ± 0.000175728 (W 0.000222302) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021899 ± 0.000166494 (W 0.000124456) | 0.02153 ± 0.000130347 (W 0.000276082) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.044909 ± 0.000177858 (W 0.000246871) | 0.045488 ± 5.7735e-06 (W 0.000575403) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045498 ± 0.000292632 (W 0.000460398) | 0.045339 ± 7.57188e-05 (W 0.000255437) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072938 ± 0.000225227 (W 0.000531732) | 0.072708 ± 0.000295014 (W 0.000844231) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072428 ± 0.000650026 (W 0.000827992) | 0.072448 ± 0.000405134 (W 0.000468636) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.419107 ± 0.00176421 (W 0.00192383) | 0.417677 ± 0.000446766 (W 0.00201105) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.419987 ± 0.00391167 (W 0.00196526) | 0.418237 ± 0.00138152 (W 0.00291681) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.80552 ± 0.00129387 (W 0.00338403) | 2.88931 ± 0.00911824 (W 0.00451367) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.80415 ± 0.00113562 (W 0.00365322) | 2.89163 ± 0.0757503 (W 0.0078974) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.135436 ± 0.00254591 (W 0.00148821) | 0.126466 ± 0.000975592 (W 0.000767322) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.135846 ± 0.00147802 (W 0.000796394) | 0.127356 ± 0.00192382 (W 0.00105552) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.40729 ± 0.00817015 (W 0.0149541) | 6.1753 ± 0.0113788 (W 0.0117334) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.40332 ± 0.00583237 (W 0.0131332) | 6.16971 ± 0.0179077 (W 0.00504096) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00603 ± 7.50555e-05 (W 3.21279e-05) | 0.0052 ± 5.7735e-06 (W 3.58636e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00711 ± 7.02377e-05 (W 5.66586e-05) | 0.00611 ± 6.35085e-05 (W 3.57939e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021449 ± 0.000121244 (W 0.000225671) | 0.021609 ± 2.5632e-05 (W 0.00019269) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02365 ± 0.000226562 (W 0.000152821) | 0.024169 ± 0.000245269 (W 0.000746773) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044628 ± 0.000473737 (W 0.000272502) | 0.048428 ± 0.000135832 (W 0.000315238) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054818 ± 0.00108641 (W 0.000369757) | 0.057739 ± 0.000754599 (W 0.00148171) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074178 ± 0.000221473 (W 0.000517642) | 0.095727 ± 0.000348186 (W 0.00172309) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082197 ± 0.000300389 (W 0.000667035) | 0.105747 ± 0.000753293 (W 0.0017018) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.287181 ± 0.00128992 (W 0.00116487) | 0.423437 ± 0.000889753 (W 0.00673449) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.477835 ± 0.000337095 (W 0.00189576) | 0.460775 ± 0.00237073 (W 0.00360554) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.3152 ± 0.00246155 (W 0.00267982) | 1.93435 ± 0.0253631 (W 0.0486872) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.11528 ± 0.00394822 (W 0.00450404) | 1.98782 ± 0.0115999 (W 0.0382058) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.223013 ± 0.000636736 (W 0.00121494) | 0.241322 ± 0.000733233 (W 0.00122904) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.241963 ± 0.00120583 (W 0.00150242) | 0.259842 ± 0.00144507 (W 0.0016898) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.12586 ± 0.0163175 (W 0.00369976) | 4.64811 ± 0.00755261 (W 0.00759364) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.39013 ± 0.0229174 (W 0.00583271) | 4.85143 ± 0.00767513 (W 0.00911081) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.66231 ± 0.00487189 (W 0.00735448) | 3.42103 ± 0.0432177 (W 0.264324) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.88564 ± 0.00270117 (W 0.00906614) | 3.61743 ± 0.103601 (W 0.256034) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.095217 ± 0.000670895 (W 0.0003045) | 0.150355 ± 0.000371663 (W 0.0180531) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.109587 ± 0.000252389 (W 0.000340268) | 0.133106 ± 0.0177817 (W 0.0208833) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00825 ± 6.87047e-05 (W 2.38998e-05) | 0.00704 ± 3.10966e-05 (W 3.35887e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00942 ± 0.000172143 (W 6.36255e-05) | 0.00796 ± 7.23418e-05 (W 4.71932e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037769 ± 8.3865e-05 (W 5.23374e-05) | 0.034629 ± 1.52753e-05 (W 3.20936e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040159 ± 5.50757e-05 (W 9.74895e-05) | 0.036779 ± 0.000219044 (W 5.23374e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116806 ± 0.00100083 (W 0.000559453) | 0.099677 ± 0.000159478 (W 0.000785207) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127266 ± 0.000843639 (W 0.000543434) | 0.107566 ± 0.000104548 (W 0.00137393) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.207773 ± 0.0126971 (W 0.00112061) | 0.237382 ± 0.000323636 (W 0.00126148) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.209603 ± 0.000506932 (W 0.00193948) | 0.235943 ± 0.000612726 (W 0.00147569) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.770526 ± 0.00175853 (W 0.0027482) | 2.10329 ± 0.00417047 (W 0.00723799) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.931521 ± 0.00392379 (W 0.00249722) | 2.05801 ± 0.00576529 (W 0.00666381) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.80823 ± 0.00869438 (W 0.00526405) | 11.3398 ± 0.0503896 (W 0.0209322) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.49705 ± 0.0145759 (W 0.010045) | 11.0256 ± 0.0156297 (W 0.0197792) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.321589 ± 0.00112104 (W 0.00177232) | 0.608201 ± 0.00253638 (W 0.00195305) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.344629 ± 0.00373553 (W 0.00180368) | 0.611211 ± 0.00231483 (W 0.00212378) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.3071 ± 0.00843417 (W 0.0116469) | 11.6678 ± 0.0155697 (W 0.0112778) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.2262 ± 0.0105593 (W 0.00990182) | 11.5325 ± 0.00715487 (W 0.0241276) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 11.0469 ± 0.015496 (W 0.0120236) | 23.9848 ± 0.176568 (W 0.0575867) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.95177 ± 0.0247949 (W 0.0113799) | 22.5821 ± 0.0272214 (W 0.0324992) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.33789 ± 0.00223553 (W 0.0021129) | 0.825424 ± 0.00337263 (W 0.00257987) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.33815 ± 0.00242574 (W 0.00181875) | 0.802155 ± 0.00428526 (W 0.00227971) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007639 ± 5.50757e-06 (W 3.10032e-05) | 0.00761 ± 6.08276e-06 (W 2.0693e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008109 ± 2.60832e-05 (W 4.49466e-05) | 0.00802 ± 1e-05 (W 2.74281e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043339 ± 6.00028e-05 (W 0.000126152) | 0.043349 ± 6.75056e-05 (W 0.000123456) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044619 ± 1.18462e-05 (W 5.43994e-05) | 0.044548 ± 5.03322e-05 (W 0.000778512) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064448 ± 7.2111e-05 (W 0.000128763) | 0.067778 ± 0.000168622 (W 0.000273624) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068158 ± 6.65833e-05 (W 0.000117686) | 0.071408 ± 0.00037072 (W 0.000301176) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.112487 ± 8.02081e-05 (W 0.000176347) | 0.122526 ± 0.00156099 (W 0.00204038) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.117497 ± 5.16753e-05 (W 0.000407698) | 0.128476 ± 0.000310698 (W 0.00186313) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.299391 ± 7.62911e-05 (W 0.00151028) | 0.366629 ± 0.00266631 (W 0.00860792) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.32055 ± 0.00015308 (W 0.00150589) | 0.388267 ± 0.00155714 (W 0.00943631) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.890042 ± 0.00296987 (W 0.0020229) | 1.05727 ± 0.028107 (W 0.0452578) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.978999 ± 0.0172551 (W 0.00292967) | 1.15224 ± 0.0126753 (W 0.0534208) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 2.5632e-05 (W 2.16795e-05) | 0.00076 ± 5.7735e-06 (W 1.22474e-05) | 0.00064 ± 5.7735e-06 (W 2.07364e-05) | · | 🔴 colmat 1.27× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00174 ± 5.7735e-06 (W 2e-05) | 0.00165 ± 5.19615e-06 (W 1.30384e-05) | 0.00141 ± 0 (W 2.16795e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00282 ± 6.08276e-06 (W 2.65744e-05) | 0.00267 ± 5.7735e-06 (W 1.87083e-05) | 0.00242 ± 1e-05 (W 8.04984e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00445 ± 3.78594e-05 (W 2.80393e-05) | 0.00435 ± 2.3094e-05 (W 2.41702e-05) | 0.00366 ± 1e-05 (W 1.30077e-05) | · | 🔴 colmat 1.22× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01106 ± 8.14453e-05 (W 0.000166896) | 0.01059 ± 1.52753e-05 (W 2.87976e-05) | 0.010959 ± 2.08167e-05 (W 0.000761707) | · | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033619 ± 0.00234645 (W 0.00144446) | 0.028019 ± 0.000217332 (W 0.000221152) | 0.037529 ± 6.80686e-05 (W 0.000121623) | 🔴 colmat 1.20× slower than `faer` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00684 ± 2e-05 (W 2.63287e-05) | 0.00593 ± 4.50925e-05 (W 3.96257e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00808 ± 3.4641e-05 (W 6.16458e-05) | 0.006839 ± 2e-05 (W 2.272e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022559 ± 0.000263881 (W 8.12908e-05) | 0.022659 ± 0.000409512 (W 0.000488483) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025009 ± 9.53939e-05 (W 9.70062e-05) | 0.02488 ± 5.31068e-05 (W 0.000544024) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044818 ± 0.000324608 (W 0.000206081) | 0.049369 ± 0.000177962 (W 0.000269543) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057458 ± 0.00097079 (W 0.00164198) | 0.059148 ± 0.00029 (W 0.0010893) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075397 ± 0.000767353 (W 0.000286294) | 0.095437 ± 0.00127814 (W 0.0014904) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081777 ± 0.000175024 (W 0.000916169) | 0.104197 ± 0.000955613 (W 0.000878067) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.273702 ± 0.00022974 (W 0.00124184) | 0.391818 ± 0.00226331 (W 0.00813713) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30712 ± 0.000986053 (W 0.00119669) | 0.429076 ± 0.0021758 (W 0.00904018) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.21037 ± 0.00221315 (W 0.00202784) | 1.71781 ± 0.0750219 (W 0.0648172) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.04217 ± 0.00792929 (W 0.00230482) | 1.80699 ± 0.0524288 (W 0.0475426) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00927 ± 0.000134686 (W 2.5046e-05) | 0.026129 ± 0.000161649 (W 0.000315498) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039908 ± 0.000931454 (W 5.87137e-05) | 0.111856 ± 0.000951142 (W 0.000457198) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.124746 ± 0.000797011 (W 0.000480469) | 0.222202 ± 0.00180348 (W 0.00157274) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.194324 ± 0.000670149 (W 0.000974254) | 0.336049 ± 0.0011652 (W 0.00276955) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.569342 ± 0.00078475 (W 0.0017251) | 1.06189 ± 0.00652699 (W 0.00376679) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.53716 ± 0.00586762 (W 0.00402914) | 3.5994 ± 0.0155867 (W 0.00890975) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.434306 ± 0.00107058 (W 0.00134982) | 0.761386 ± 0.00660394 (W 0.00257912) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.94438 ± 0.00333104 (W 0.00419717) | 13.4735 ± 0.1264 (W 0.0130819) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.47188 ± 0.00425668 (W 0.00615979) | 5.65178 ± 0.0658401 (W 0.0089587) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.218563 ± 0.000590028 (W 0.00139305) | 0.251482 ± 0.00149514 (W 0.00101581) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021289 ± 6.4291e-05 (W 2.62907e-05) | 0.040119 ± 0.000210792 (W 0.000396738) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023019 ± 0.00062426 (W 4.97715e-05) | 0.041749 ± 0.000317286 (W 0.00026242) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.070648 ± 0.00069419 (W 0.000182746) | 0.147085 ± 0.000878085 (W 0.000732839) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075137 ± 0.000786079 (W 0.000154691) | 0.151265 ± 0.00124396 (W 0.000778006) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.180244 ± 0.000270247 (W 0.000286306) | 0.282761 ± 0.00306783 (W 0.00211012) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.211074 ± 0.000426939 (W 0.00197881) | 0.311979 ± 0.00223788 (W 0.00156727) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.2974 ± 0.000926984 (W 0.00105416) | 0.443736 ± 0.000580718 (W 0.00232684) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.364088 ± 0.00164514 (W 0.00242111) | 0.506395 ± 0.001475 (W 0.0040682) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.896072 ± 0.00133452 (W 0.000797979) | 1.39007 ± 0.00248548 (W 0.00444848) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.23028 ± 0.00528403 (W 0.00396485) | 1.70527 ± 0.0123547 (W 0.00556033) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.58656 ± 0.00703842 (W 0.00530317) | 5.66718 ± 0.0220005 (W 0.0108662) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.78952 ± 0.0186647 (W 0.0160854) | 6.91271 ± 0.191554 (W 0.00933672) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.579051 ± 0.00114239 (W 0.00148652) | 0.896732 ± 0.00401014 (W 0.00841991) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.787945 ± 0.00312237 (W 0.00380961) | 1.1381 ± 0.00543887 (W 0.0238354) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 15.3482 ± 0.110977 (W 0.0142726) | 20.2087 ± 0.041707 (W 0.0223021) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.6911 ± 0.0830016 (W 0.0159629) | 20.9717 ± 1.88146 (W 0.0185599) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.82501 ± 0.00872534 (W 0.00849) | 6.12197 ± 0.0150429 (W 0.0118234) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.04607 ± 0.0377391 (W 0.00952279) | 6.40928 ± 0.065563 (W 0.0260038) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.239153 ± 0.00081225 (W 0.00188733) | 0.281161 ± 0.00100172 (W 0.00141156) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.256112 ± 0.00120989 (W 0.000888099) | 0.30283 ± 0.00158658 (W 0.0014502) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040149 ± 0.000172018 (W 8.26269e-05) | 0.078297 ± 4.93288e-05 (W 0.000102173) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040639 ± 0.000173177 (W 9.40069e-05) | 0.078317 ± 3.27159e-05 (W 0.00101669) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.149356 ± 0.000881798 (W 0.000422572) | 0.293631 ± 0.000300888 (W 0.000990909) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.153175 ± 0.00238388 (W 0.000312138) | 0.293571 ± 0.000172143 (W 0.00112545) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.363719 ± 0.00146079 (W 0.00158158) | 0.685258 ± 0.000877405 (W 0.000969082) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.365869 ± 0.00253503 (W 0.000860721) | 0.678249 ± 0.000741912 (W 0.00111105) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.675359 ± 0.00245861 (W 0.00233368) | 1.19226 ± 0.000213854 (W 0.00125544) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.677289 ± 0.000687047 (W 0.00201029) | 1.19163 ± 0.00169654 (W 0.00181155) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.82733 ± 0.0828044 (W 0.106131) | 6.25687 ± 0.00863113 (W 0.00855813) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 2.81496 ± 0.0126977 (W 0.0538191) | 6.28573 ± 0.0322965 (W 0.00810963) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.4625 ± 0.106254 (W 0.0846107) | 27.6185 ± 0.0674059 (W 0.0431852) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.6476 ± 0.197816 (W 0.200226) | 27.1465 ± 0.164373 (W 0.0403779) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.659849 ± 0.00164962 (W 0.0015409) | 1.0877 ± 0.00284386 (W 0.00269487) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.661999 ± 0.000896047 (W 0.00204918) | 1.09367 ± 0.00133026 (W 0.00472915) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.9659 ± 0.0458461 (W 0.0682274) | 19.9294 ± 0.0353556 (W 0.0260502) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.9745 ± 0.0196147 (W 0.0396245) | 19.8842 ± 0.0382227 (W 0.0221305) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.9866 ± 0.0816693 (W 0.0888369) | 23.9509 ± 0.124471 (W 0.0272555) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.9542 ± 0.0361313 (W 0.0619379) | 24.1196 ± 0.453764 (W 0.110656) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.703829 ± 0.00266803 (W 0.00663826) | 1.13298 ± 0.00647244 (W 0.00483972) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.700198 ± 0.00212813 (W 0.00329296) | 1.13433 ± 0.00483523 (W 0.00975696) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101907 ± 0.00157208 (W 0.000782233) | 0.114077 ± 0.000219317 (W 0.00100615) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101127 ± 0.000149968 (W 0.000146544) | 0.115816 ± 0.000528593 (W 0.000254024) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.297911 ± 0.000547832 (W 0.00115037) | 0.421237 ± 0.000642599 (W 0.00131667) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.300041 ± 0.00105452 (W 0.00119189) | 0.422056 ± 0.000685493 (W 0.0019528) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.61835 ± 0.00301289 (W 0.00178601) | 1.19343 ± 0.000489439 (W 0.00127621) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.61784 ± 0.00256546 (W 0.00176786) | 1.19824 ± 0.00197535 (W 0.00114026) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08226 ± 0.00152487 (W 0.00393886) | 1.56922 ± 0.0085902 (W 0.00484693) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.09363 ± 0.00204625 (W 0.0030854) | 1.58622 ± 0.00787717 (W 0.00438724) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.17129 ± 0.00663786 (W 0.0559627) | 7.89862 ± 0.0126242 (W 0.0294668) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.25775 ± 0.0485543 (W 0.0873943) | 7.91916 ± 0.01626 (W 0.022314) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.0594 ± 0.166715 (W 0.255433) | 34.5386 ± 0.0382288 (W 0.0343661) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 19.1141 ± 0.282066 (W 0.137092) | 34.6332 ± 0.0317318 (W 0.106871) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.92378 ± 0.00371467 (W 0.00184799) | 1.3972 ± 0.00331018 (W 0.0073656) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.93293 ± 0.00238996 (W 0.00196379) | 1.39743 ± 0.00732223 (W 0.0118249) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 20.2105 ± 0.0579523 (W 0.072927) | 28.5827 ± 0.064068 (W 0.0354571) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 20.3208 ± 0.0750085 (W 0.0637082) | 28.7031 ± 0.0782139 (W 0.0381838) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 24.4293 ± 0.100852 (W 0.0460132) | 32.7791 ± 0.0760786 (W 0.0366723) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 24.6124 ± 0.025449 (W 0.0639367) | 32.9182 ± 0.0454194 (W 0.0374056) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.985949 ± 0.00056 (W 0.00417764) | 1.42881 ± 0.00628489 (W 0.00469006) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.994569 ± 0.0043752 (W 0.00518605) | 1.44527 ± 0.00891472 (W 0.0113858) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047368 ± 0.00021144 (W 9.49911e-05) | 0.068708 ± 0.000140475 (W 8.84828e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048449 ± 0.000615819 (W 0.000659525) | 0.069317 ± 0.000234926 (W 0.00097648) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134656 ± 0.000386264 (W 0.000195551) | 0.255732 ± 0.000403175 (W 0.00105065) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135115 ± 0.000614947 (W 0.00125244) | 0.255912 ± 0.00066053 (W 0.000809302) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.290151 ± 0.00104615 (W 0.00146486) | 0.573543 ± 0.00203382 (W 0.00211375) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291021 ± 0.000480867 (W 0.00166742) | 0.575062 ± 0.00195001 (W 0.00119339) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.496675 ± 0.00235945 (W 0.00175196) | 1.15766 ± 0.00114966 (W 0.00164596) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.499094 ± 0.000532009 (W 0.00191135) | 1.15981 ± 0.00186167 (W 0.00198287) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.73463 ± 0.00134448 (W 0.00363947) | 4.20943 ± 0.0033825 (W 0.0837849) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.74883 ± 0.00879288 (W 0.00284809) | 4.21278 ± 0.0870519 (W 0.0748407) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.21302 ± 0.012695 (W 0.0115196) | 15.1488 ± 0.0181903 (W 0.0177787) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.24736 ± 0.0846393 (W 0.0137504) | 15.2629 ± 0.0797043 (W 0.0121813) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00675 ± 0.000128415 (W 0.000105024) | 0.00932 ± 1e-05 (W 0.000290462) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00667 ± 0.000220953 (W 0.000164442) | 0.00933 ± 1.52753e-05 (W 5.4037e-05) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.02183 ± 0.000116148 (W 0.000150527) | 0.02127 ± 8.66025e-05 (W 0.000141451) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02158 ± 0.000126176 (W 0.000242504) | 0.021499 ± 5.68624e-05 (W 0.000190702) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045119 ± 0.0001968 (W 0.000346252) | 0.045488 ± 0.000151218 (W 0.000255063) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044829 ± 0.000570097 (W 0.000162973) | 0.045208 ± 7.10422e-05 (W 0.000233352) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072948 ± 0.000728171 (W 0.000869866) | 0.072888 ± 0.000328684 (W 0.000273624) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072907 ± 0.00055197 (W 0.000355077) | 0.073098 ± 0.00010116 (W 0.000291452) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.419996 ± 0.00312172 (W 0.0026282) | 0.414417 ± 0.000582866 (W 0.00122993) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.423047 ± 0.000458839 (W 0.00228183) | 0.415857 ± 0.000971253 (W 0.00182201) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.84315 ± 0.0016602 (W 0.0031756) | 2.8207 ± 0.0487998 (W 0.00526136) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.83947 ± 0.00267922 (W 0.00332429) | 2.81513 ± 0.00353452 (W 0.00412923) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.153255 ± 0.00411899 (W 0.00141163) | 0.148535 ± 0.00207652 (W 0.00129803) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.148945 ± 0.00231318 (W 0.00105392) | 0.147115 ± 0.00163531 (W 0.00102726) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.35656 ± 0.00156439 (W 0.00629282) | 7.22014 ± 0.017873 (W 0.0167022) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.36294 ± 0.0104438 (W 0.00212232) | 7.11305 ± 0.0482413 (W 0.0112118) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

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
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `f7dbd45eadc05dc09be24f07822ecbabe7c2cc40b28f87a52c5adda6ce350c5c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/upstream-faer --label evo2-small-mkl-j8570 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T022749Z-evo2-small-mkl-j8570/`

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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2951654.462 kHz, median 2969042.0 kHz; max 47.625 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13586 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (470 sample(s) across 18 cell(s); recorded; run kept).**
</details>

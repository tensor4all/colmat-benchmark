# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T16:53:36.741093Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.61%, worst 8.32% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 3 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.31%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00099 ± 2e-05 (W 3.36155e-05) | 0.00095 ± 2.51661e-05 (W 3.34664e-05) | 0.00299 ± 5.7735e-06 (W 3.96232e-05) | · | 🔵 colmat 3.02× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 1.52753e-05 (W 5.06675e-05) | 0.00623 ± 1e-05 (W 5.09333e-05) | 0.016049 ± 4.99032e-05 (W 4.67793e-05) | · | 🔵 colmat 2.58× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019729 ± 0.000176315 (W 5.60464e-05) | 0.019869 ± 0.000123005 (W 5.17136e-05) | 0.041878 ± 7.9689e-05 (W 5.21747e-05) | · | 🔵 colmat 2.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047859 ± 0.000138276 (W 7.99519e-05) | 0.047979 ± 2.88675e-05 (W 6.90674e-05) | 0.110696 ± 0.000200575 (W 0.000221829) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160135 ± 0.00025865 (W 0.00116614) | 0.159855 ± 0.000293309 (W 0.000812361) | 0.31991 ± 9.29157e-05 (W 0.00115202) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380148 ± 0.0013592 (W 0.00114049) | 0.381558 ± 0.00246334 (W 0.00113616) | 0.795804 ± 0.00060857 (W 0.00121703) | · | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25382 ± 0.00124306 (W 0.00850158) | 1.25275 ± 0.00331379 (W 0.00693614) | 2.47732 ± 0.00196321 (W 0.0021636) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94209 ± 0.0030675 (W 0.00143468) | 2.94484 ± 0.00576059 (W 0.00120005) | 6.91393 ± 0.125132 (W 0.00510225) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1816 ± 0.0647616 (W 0.0120499) | 10.1245 ± 0.0565319 (W 0.008798) | 20.0743 ± 0.240485 (W 0.150399) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534323 ± 0.00221378 (W 0.00183117) | 0.532253 ± 0.00178733 (W 0.00212716) | 0.897302 ± 0.00476744 (W 0.000578298) | · | 🔵 colmat 1.68× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.498105 ± 0.00259766 (W 0.00197187) | 0.499584 ± 0.000878996 (W 0.00207189) | 1.12252 ± 0.00261595 (W 0.0521851) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.383858 ± 0.000813751 (W 0.00174982) | 0.385228 ± 0.00574898 (W 0.00144876) | 1.01155 ± 0.000871434 (W 0.00138384) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413777 ± 0.00185371 (W 0.00112514) | 0.412717 ± 0.000994309 (W 0.00158515) | 0.839774 ± 0.00107844 (W 0.001169) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00101 ± 2.64575e-05 (W 3.57771e-05) | 0.00097 ± 1.52753e-05 (W 2.28035e-05) | 0.00299 ± 1.1547e-05 (W 4.98116e-05) | · | 🔵 colmat 2.96× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00629 ± 1.1547e-05 (W 4.56968e-05) | 0.00624 ± 5.7735e-06 (W 2.9533e-05) | 0.016049 ± 5.5109e-05 (W 4.27118e-05) | · | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019849 ± 0.000160365 (W 3.20656e-05) | 0.019899 ± 2.88675e-05 (W 6.80537e-05) | 0.041859 ± 6.51178e-05 (W 4.12589e-05) | · | 🔵 colmat 2.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.048038 ± 0.000166694 (W 9.72949e-05) | 0.048048 ± 0.000109119 (W 5.47019e-05) | 0.111277 ± 0.000640656 (W 0.000814668) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.159685 ± 0.000234592 (W 0.00076018) | 0.160704 ± 0.000279244 (W 0.00106739) | 0.320639 ± 0.000791935 (W 0.0010651) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.383958 ± 0.00398793 (W 0.00130641) | 0.377508 ± 0.00183257 (W 0.00131185) | 0.805274 ± 0.00242428 (W 0.000872895) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25229 ± 0.00264688 (W 0.00206237) | 1.25858 ± 0.00422056 (W 0.00144609) | 2.48064 ± 0.000240342 (W 0.00263026) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94046 ± 0.0032847 (W 0.00213945) | 2.93986 ± 0.00437503 (W 0.00256208) | 6.93282 ± 0.0299013 (W 0.00531085) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.082 ± 0.00789866 (W 0.00502346) | 10.1057 ± 0.186911 (W 0.0262531) | 19.9939 ± 0.0624888 (W 0.0766156) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.356088 ± 0.00014283 (W 0.00202246) | 0.355379 ± 0.00269692 (W 0.00133925) | 1.58722 ± 0.00347674 (W 0.00202016) | · | 🔵 colmat 4.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.516763 ± 0.00393322 (W 0.00591304) | 0.511564 ± 0.000414287 (W 0.00252534) | 1.12527 ± 0.0104728 (W 0.0147186) | · | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.414237 ± 0.00125742 (W 0.0010782) | 0.413517 ± 0.00141715 (W 0.00111044) | 0.840203 ± 0.000480771 (W 0.000720573) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385108 ± 0.00210571 (W 0.00110611) | 0.384367 ± 0.000518382 (W 0.00144628) | 1.0125 ± 0.0014328 (W 0.000838528) | · | 🔵 colmat 2.63× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 5.7735e-06 (W 3.96232e-05) | 0.003289 ± 5.31068e-05 (W 3.50714e-05) | 0.00744 ± 2.04206e-05 (W 0.000117903) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023539 ± 0.000135031 (W 4.28054e-05) | 0.02342 ± 2.0502e-05 (W 2.9416e-05) | 0.055148 ± 0.00106144 (W 0.000226646) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077698 ± 0.000155242 (W 0.000872213) | 0.077687 ± 0.000116234 (W 0.00107606) | 0.180775 ± 0.000978157 (W 0.00327985) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185854 ± 0.000906936 (W 0.0010111) | 0.184414 ± 0.00178724 (W 0.000977302) | 0.430996 ± 0.00210438 (W 0.00206255) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.614901 ± 0.0014951 (W 0.00134505) | 0.61429 ± 0.00226292 (W 0.00146403) | 1.42599 ± 0.00491075 (W 0.00539128) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47335 ± 0.00661676 (W 0.00220578) | 1.47031 ± 0.00599461 (W 0.00299765) | 3.38281 ± 0.00298846 (W 0.00932086) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.86231 ± 0.00651031 (W 0.00553264) | 4.86449 ± 0.00968892 (W 0.00289625) | 11.287 ± 0.0211022 (W 0.0166528) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5453 ± 0.0107475 (W 0.0120531) | 11.5969 ± 0.0379739 (W 0.021019) | 26.7413 ± 0.0310295 (W 0.0484826) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.9177 ± 0.0672517 (W 0.0172909) | 39.7588 ± 0.151605 (W 0.0322815) | 91.4436 ± 0.181247 (W 0.0742599) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.50798 ± 0.00873748 (W 0.0026681) | 1.49685 ± 0.00633993 (W 0.00288883) | 3.66201 ± 0.00146942 (W 0.0126694) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59933 ± 0.00494501 (W 0.00363955) | 1.60922 ± 0.00195579 (W 0.00183767) | 3.91874 ± 0.00219095 (W 0.0121405) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.49032 ± 0.00418631 (W 0.00116922) | 1.49364 ± 0.00278971 (W 0.00222703) | 3.43847 ± 0.00754879 (W 0.00483867) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51939 ± 0.003461 (W 0.00166288) | 1.52355 ± 0.00384768 (W 0.00169537) | 3.57954 ± 0.00435186 (W 0.00843179) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 3.60555e-05 (W 3.56371e-05) | 0.003289 ± 2.0664e-05 (W 2.78604e-05) | 0.00758 ± 9.45163e-05 (W 0.000110373) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023439 ± 7.95005e-05 (W 4.50255e-05) | 0.023539 ± 4.0501e-05 (W 4.67996e-05) | 0.055079 ± 0.000744184 (W 0.000871592) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077738 ± 0.000158547 (W 6.03672e-05) | 0.077608 ± 1.47309e-05 (W 0.00107796) | 0.179654 ± 0.0010733 (W 0.00295364) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187115 ± 0.00065093 (W 0.000706031) | 0.185475 ± 0.000513553 (W 0.00104224) | 0.432496 ± 0.00266421 (W 0.0024978) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.616071 ± 0.00697856 (W 0.00127491) | 0.614201 ± 0.00197889 (W 0.00117902) | 1.43659 ± 0.0051298 (W 0.00729784) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.4726 ± 0.00155625 (W 0.00222715) | 1.46857 ± 0.0026073 (W 0.00183021) | 3.44667 ± 0.0110713 (W 0.00862862) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.86618 ± 0.0188662 (W 0.00231653) | 4.86749 ± 0.00400756 (W 0.00333515) | 11.3079 ± 0.016452 (W 0.0498689) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5492 ± 0.0157544 (W 0.0140531) | 11.5506 ± 0.00859885 (W 0.00985101) | 27.1219 ± 0.0242432 (W 0.0528615) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.6683 ± 0.0597499 (W 0.0245843) | 39.7972 ± 0.0532365 (W 0.0311063) | 91.2993 ± 0.0764392 (W 0.0646078) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35405 ± 0.00147595 (W 0.00172072) | 1.35564 ± 0.00174855 (W 0.00129309) | 3.49866 ± 0.00248226 (W 0.0102031) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59916 ± 0.00578186 (W 0.00339337) | 1.62176 ± 0.0074026 (W 0.00330915) | 3.89266 ± 0.0109818 (W 0.0223912) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.51008 ± 0.00646451 (W 0.00161371) | 1.53157 ± 0.014609 (W 0.00188291) | 3.78049 ± 0.0105179 (W 0.00959606) | · | 🔵 colmat 2.50× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49521 ± 0.00576074 (W 0.00136459) | 1.49063 ± 0.00517417 (W 0.00208624) | 3.42828 ± 0.0035655 (W 0.00628149) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 1.1547e-05 (W 3.04959e-05) | 0.00054 ± 5.7735e-06 (W 2.30217e-05) | 0.00115 ± 1e-05 (W 3.00865e-05) | · | 🔵 colmat 2.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.1547e-05 (W 3.31662e-05) | 0.00305 ± 4.93288e-05 (W 3.56371e-05) | 0.00749 ± 6.46555e-05 (W 0.000128263) | · | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00983 ± 6.37992e-05 (W 2.49239e-05) | 0.009819 ± 4.00042e-05 (W 2.72268e-05) | 0.023599 ± 0.00035949 (W 0.000397653) | · | 🔵 colmat 2.40× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02428 ± 0.00037954 (W 0.000150397) | 0.024409 ± 9.07377e-05 (W 0.000178961) | 0.054528 ± 0.000617198 (W 0.00126834) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077628 ± 0.000210215 (W 8.44707e-05) | 0.077947 ± 7.29178e-05 (W 0.000789779) | 0.182664 ± 0.00187322 (W 0.00387085) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186874 ± 0.000813947 (W 0.00124414) | 0.186284 ± 0.000298161 (W 0.000718631) | 0.429647 ± 0.0035465 (W 0.00217084) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.6209 ± 0.00156742 (W 0.00137912) | 0.618601 ± 0.00349387 (W 0.00125521) | 1.42478 ± 0.00763892 (W 0.00729049) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46136 ± 0.00200013 (W 0.00219402) | 1.46031 ± 0.00368785 (W 0.000954699) | 3.36078 ± 0.00483685 (W 0.0135395) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.04038 ± 0.0288958 (W 0.00440815) | 4.98819 ± 0.0272988 (W 0.00364584) | 11.2572 ± 0.00124295 (W 0.017508) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234492 ± 0.00331666 (W 0.000990156) | 0.235193 ± 0.00436351 (W 0.00147842) | 0.487434 ± 0.00393619 (W 0.00184804) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.193424 ± 0.000197315 (W 0.00100334) | 0.195614 ± 0.00138937 (W 0.00128014) | 0.443086 ± 0.00112942 (W 0.00141378) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.185514 ± 0.0024598 (W 0.000985448) | 0.186224 ± 0.000321357 (W 0.00136757) | 0.453216 ± 0.000389342 (W 0.00201027) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205804 ± 0.000756655 (W 0.00120821) | 0.207204 ± 0.000901793 (W 0.00145228) | 0.537382 ± 0.00481217 (W 0.00274741) | · | 🔵 colmat 2.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00058 ± 2.51661e-05 (W 2.77489e-05) | 0.00054 ± 1.1547e-05 (W 2.68328e-05) | 0.00114 ± 6.08276e-06 (W 4.14729e-05) | · | 🔵 colmat 1.97× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.57162e-05 (W 2.45194e-05) | 0.00306 ± 2.08167e-05 (W 4.1833e-05) | 0.00743 ± 5.71577e-05 (W 0.000130749) | · | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00992 ± 6.50641e-05 (W 4.41509e-05) | 0.00984 ± 9.50438e-06 (W 4.16077e-05) | 0.02358 ± 5.55908e-05 (W 0.0001294) | · | 🔵 colmat 2.38× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024509 ± 0.000145029 (W 0.00014696) | 0.02453 ± 3.10966e-05 (W 0.000594329) | 0.054868 ± 0.00132848 (W 0.000606418) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077698 ± 0.000217525 (W 0.000766887) | 0.077508 ± 0.000254847 (W 0.000264267) | 0.181204 ± 0.00235636 (W 0.00352459) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186105 ± 0.000474634 (W 0.000646187) | 0.186005 ± 0.000546681 (W 0.000895865) | 0.430637 ± 0.00143814 (W 0.0029112) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.620691 ± 0.00201604 (W 0.00130122) | 0.623041 ± 0.00522318 (W 0.00115533) | 1.42964 ± 0.00523261 (W 0.00863059) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46048 ± 0.000597578 (W 0.00144245) | 1.46233 ± 0.0029148 (W 0.00234315) | 3.37713 ± 0.0042419 (W 0.0115387) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.062 ± 0.0505847 (W 0.00350847) | 5.00346 ± 0.0602514 (W 0.00832266) | 11.2718 ± 0.0132608 (W 0.0147909) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33547 ± 0.00038134 (W 0.00141222) | 0.335159 ± 0.00266358 (W 0.00117649) | 0.507894 ± 0.0117053 (W 0.00258629) | · | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.217234 ± 0.000874357 (W 0.00153261) | 0.218153 ± 0.00108503 (W 0.000841386) | 1.04907 ± 0.0168579 (W 0.00567901) | · | 🔵 colmat 4.83× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.209553 ± 0.00911844 (W 0.00129572) | 0.205894 ± 0.00261042 (W 0.00109981) | 0.539533 ± 0.00154269 (W 0.00368601) | · | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185104 ± 9.29157e-05 (W 0.000852449) | 0.186104 ± 0.000725006 (W 0.000432608) | 0.452235 ± 0.00046339 (W 0.00245956) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 1.95021e-05 (W 3.4716e-05) | 0.00161 ± 2.64575e-05 (W 2.91548e-05) | 0.00373 ± 5.7735e-05 (W 8.54763e-05) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01219 ± 8.32887e-05 (W 4.60359e-05) | 0.01221 ± 6.08276e-05 (W 2.98714e-05) | 0.02778 ± 4.32474e-05 (W 0.000492834) | · | 🔵 colmat 2.28× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038739 ± 8.18535e-05 (W 4.09878e-05) | 0.038699 ± 2e-05 (W 3.14674e-05) | 0.091388 ± 0.00103387 (W 0.00168591) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090937 ± 0.000180278 (W 7.50333e-05) | 0.091007 ± 0.000180278 (W 4.39318e-05) | 0.213154 ± 0.00196977 (W 0.00321464) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30639 ± 0.00058046 (W 0.000804321) | 0.30558 ± 0.000753373 (W 0.00125425) | 0.715408 ± 0.00794773 (W 0.00658119) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.731877 ± 0.00329556 (W 0.00111114) | 0.731247 ± 0.00135229 (W 0.0021036) | 1.67489 ± 0.00751205 (W 0.00832285) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.45748 ± 0.017384 (W 0.00367692) | 2.43127 ± 0.00318118 (W 0.00305981) | 5.62318 ± 0.0216111 (W 0.0276979) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74358 ± 0.00449907 (W 0.00663761) | 5.75005 ± 0.0158045 (W 0.00351814) | 13.3341 ± 0.00845195 (W 0.0180834) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6507 ± 0.0439068 (W 0.0195393) | 19.5745 ± 0.0470869 (W 0.0127522) | 45.0063 ± 0.0176918 (W 0.0374497) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.764256 ± 0.00240442 (W 0.00201026) | 0.767565 ± 0.00370561 (W 0.00219768) | 1.75186 ± 0.0102332 (W 0.0057583) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.799685 ± 0.00168908 (W 0.00202576) | 0.856423 ± 0.00188128 (W 0.00215036) | 1.94809 ± 0.00249733 (W 0.0135971) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.771256 ± 0.00822147 (W 0.000719006) | 0.780784 ± 0.00705836 (W 0.00104387) | 1.7292 ± 0.00307353 (W 0.00364536) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.761095 ± 0.00638424 (W 0.00130668) | 0.753706 ± 0.000428424 (W 0.00834188) | 1.88973 ± 0.00630849 (W 0.00966463) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00166 ± 2.51661e-05 (W 4.17277e-05) | 0.00162 ± 5.7735e-06 (W 2.70185e-05) | 0.0037 ± 3.60555e-05 (W 4.78456e-05) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01225 ± 5.80259e-05 (W 4.07836e-05) | 0.01223 ± 0.00011185 (W 3.25008e-05) | 0.027269 ± 0.000327124 (W 0.000323769) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038728 ± 6.26126e-05 (W 3.22831e-05) | 0.038818 ± 0.000106663 (W 4.29337e-05) | 0.089828 ± 0.00060815 (W 0.00107241) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090977 ± 0.000195533 (W 6.34823e-05) | 0.091077 ± 7.37111e-05 (W 9.20326e-05) | 0.212033 ± 0.00260293 (W 0.00504146) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30588 ± 0.000746481 (W 0.00108288) | 0.305901 ± 0.00101191 (W 0.00120555) | 0.713917 ± 0.00463746 (W 0.00424731) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.732737 ± 0.0014683 (W 0.00109417) | 0.730637 ± 0.0018176 (W 0.00106411) | 1.68546 ± 0.00100964 (W 0.0098665) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43851 ± 0.0415868 (W 0.0028426) | 2.43656 ± 0.00327768 (W 0.00235215) | 5.63382 ± 0.0048342 (W 0.0163525) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.75465 ± 0.0144725 (W 0.00709738) | 5.73591 ± 0.00700371 (W 0.00292663) | 13.5237 ± 0.0440618 (W 0.0242069) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6648 ± 0.0732469 (W 0.0133486) | 19.5766 ± 0.109511 (W 0.0103864) | 45.0875 ± 0.0318835 (W 0.0661717) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.798055 ± 0.00110811 (W 0.00153711) | 0.797984 ± 0.00105567 (W 0.00182774) | 1.75394 ± 0.00230079 (W 0.00270418) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.802404 ± 0.00343791 (W 0.00146167) | 0.814564 ± 0.00359509 (W 0.00188812) | 1.94834 ± 0.00975885 (W 0.010113) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.755445 ± 0.00572414 (W 0.00119771) | 0.762066 ± 0.00519769 (W 0.00189723) | 1.89256 ± 0.00200839 (W 0.00581547) | · | 🔵 colmat 2.51× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.784065 ± 0.00849583 (W 0.00100111) | 0.770275 ± 0.000987438 (W 0.00128294) | 1.72667 ± 0.00217657 (W 0.00281861) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `c63250478af66254768098ed1f59e7db8d89e7876a9c7165d5c71c902d72def7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-mkl-1t --job-id 4607 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T164602Z-p281.5-after-colmat-kernels-mkl-1t/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2959137 kHz, mean 2974753.559 kHz, median 2974632.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1395 sample(s))
</details>

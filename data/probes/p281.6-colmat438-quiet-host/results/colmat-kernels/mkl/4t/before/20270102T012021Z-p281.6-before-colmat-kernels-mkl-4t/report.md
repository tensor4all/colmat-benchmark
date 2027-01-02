# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T01:26:39.144840Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.95%, worst 44.19% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 41 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00093 ± 5.50757e-05 (W 4.66905e-05) | 0.0021 ± 0.000106927 (W 5.41959e-05) | 0.00357 ± 4.93288e-05 (W 0.000116315) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00233 ± 3.05505e-05 (W 4.20714e-05) | 0.01094 ± 0.0004993 (W 0.000584805) | 0.00933 ± 5.02693e-05 (W 8.32124e-05) | 🔵 colmat 4.70× faster than `faer` | 🔵 colmat 4.00× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005799 ± 2.82902e-05 (W 4.205e-05) | 0.038098 ± 0.000865598 (W 0.00820979) | 0.014519 ± 7.2111e-05 (W 7.25555e-05) | 🔵 colmat 6.57× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01366 ± 0.000109531 (W 8.9768e-05) | 0.050738 ± 0.00235702 (W 0.0112269) | 0.036989 ± 0.000226053 (W 0.00020334) | 🔵 colmat 3.71× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041949 ± 0.000200866 (W 9.98759e-05) | 0.076847 ± 0.000624556 (W 0.00264909) | 0.091597 ± 0.000197315 (W 0.00102008) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097617 ± 0.000530503 (W 0.000289793) | 0.125036 ± 0.00901351 (W 0.0115233) | 0.230912 ± 0.000729751 (W 0.00114119) | 🔵 colmat 1.28× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32673 ± 0.0056276 (W 0.00116888) | 0.32467 ± 0.00361597 (W 0.00481767) | 0.670578 ± 0.00148847 (W 0.00104732) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.780875 ± 0.000395045 (W 0.00223067) | 0.783155 ± 0.0015242 (W 0.00372871) | 2.43057 ± 0.180612 (W 0.00419612) | · | 🔵 colmat 3.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.59548 ± 0.00538109 (W 0.0072144) | 2.60846 ± 0.0056108 (W 0.00653223) | 5.15412 ± 0.0169283 (W 0.005379) | · | 🔵 colmat 1.99× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133705 ± 0.000398298 (W 0.000862715) | 0.187335 ± 0.000320511 (W 0.00134068) | 0.253043 ± 0.00188442 (W 0.0012416) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.146305 ± 0.000419953 (W 0.00865489) | 0.209504 ± 0.000489643 (W 0.00585123) | 0.33696 ± 0.00161751 (W 0.00211964) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.097277 ± 0.000313157 (W 0.000357373) | 0.122056 ± 0.000884873 (W 0.000926591) | 0.258932 ± 0.000176381 (W 0.00112656) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107417 ± 0.000796513 (W 0.000427048) | 0.119616 ± 0.000875043 (W 0.00109951) | 0.228213 ± 0.000778967 (W 0.00193083) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00091 ± 3.4641e-05 (W 3.60555e-05) | 0.00211 ± 3e-05 (W 9.50263e-05) | 0.00349 ± 1.95021e-05 (W 7.65323e-05) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002359 ± 2.85832e-05 (W 5.77062e-05) | 0.0111 ± 0.000361156 (W 0.00042265) | 0.00921 ± 7.63763e-05 (W 5.69324e-05) | 🔵 colmat 4.71× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00575 ± 5.85947e-05 (W 3.42958e-05) | 0.038649 ± 0.00984387 (W 0.00722992) | 0.014509 ± 7.0946e-05 (W 5.91718e-05) | 🔵 colmat 6.72× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013729 ± 7.54343e-05 (W 6.53628e-05) | 0.040249 ± 0.00677586 (W 0.0117248) | 0.036829 ± 7.63763e-05 (W 0.000110938) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041949 ± 0.000109302 (W 6.25636e-05) | 0.076588 ± 0.00142093 (W 0.00584869) | 0.090897 ± 0.000160728 (W 0.000197442) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.097757 ± 0.000570731 (W 0.000211902) | 0.119406 ± 0.00779626 (W 0.0116285) | 0.231013 ± 0.000800694 (W 0.00106565) | 🔵 colmat 1.22× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32443 ± 0.00327318 (W 0.00238073) | 0.326819 ± 0.0040501 (W 0.00396809) | 0.670049 ± 0.00176116 (W 0.0013092) | · | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.782655 ± 0.00330769 (W 0.00329819) | 0.782126 ± 0.000701791 (W 0.0032006) | 2.14968 ± 0.180438 (W 0.00304155) | · | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 2.60066 ± 0.00319533 (W 0.00762112) | 2.61495 ± 0.0071665 (W 0.0080867) | 5.1305 ± 0.00697569 (W 0.0164776) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.094907 ± 0.000108167 (W 0.000229172) | 0.406117 ± 0.00110956 (W 0.00519035) | 0.400437 ± 0.000975027 (W 0.0019242) | 🔵 colmat 4.28× faster than `faer` | 🔵 colmat 4.22× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.162645 ± 0.0101658 (W 0.00163937) | 0.183614 ± 0.00155067 (W 0.00210948) | 0.339639 ± 6.86319e-05 (W 0.00141067) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 2.09× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106797 ± 0.0015201 (W 0.000443501) | 0.119416 ± 0.000871569 (W 0.00105361) | 0.228293 ± 0.00224442 (W 0.00149907) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096867 ± 0.000151327 (W 0.000293479) | 0.121496 ± 0.000213042 (W 0.00118246) | 0.260311 ± 0.000468156 (W 0.00138262) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00147 ± 5.7735e-06 (W 2.07364e-05) | 0.00324 ± 6.35085e-06 (W 3.1356e-05) | 0.00926 ± 0.000140119 (W 0.000124106) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 6.30× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006939 ± 5.48361e-05 (W 2.86356e-05) | 0.01891 ± 0.000817617 (W 0.00247889) | 0.023719 ± 0.000255147 (W 0.000236185) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020479 ± 1.57162e-05 (W 6.63574e-05) | 0.037839 ± 0.00347325 (W 0.00497622) | 0.066728 ± 0.000350048 (W 0.00123011) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046768 ± 0.000428867 (W 5.62521e-05) | 0.065688 ± 0.000796074 (W 0.00205909) | 0.156285 ± 0.000762693 (W 0.00145834) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.156505 ± 0.000603683 (W 0.000934387) | 0.160335 ± 0.000948174 (W 0.00105005) | 0.498634 ± 0.000816387 (W 0.00467435) | · | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.372148 ± 0.00340615 (W 0.00112637) | 0.382048 ± 0.00155155 (W 0.00134307) | 1.22062 ± 0.00236824 (W 0.00794185) | · | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23391 ± 0.00480504 (W 0.00337318) | 1.2358 ± 0.00196015 (W 0.00269665) | 3.84671 ± 0.0111685 (W 0.0126948) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.92045 ± 0.00967408 (W 0.00894386) | 2.92486 ± 0.00608789 (W 0.00490847) | 9.20606 ± 0.0127783 (W 0.019066) | · | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.97618 ± 0.0176318 (W 0.0112067) | 9.96456 ± 0.0349987 (W 0.00741422) | 30.7061 ± 0.024684 (W 0.037481) | · | 🔵 colmat 3.08× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.384957 ± 0.00540905 (W 0.0021868) | 0.558913 ± 0.00212262 (W 0.00133932) | 1.23725 ± 0.0145127 (W 0.00225715) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.411897 ± 0.00288611 (W 0.00243318) | 0.492724 ± 0.00138541 (W 0.00324238) | 1.37124 ± 0.00791737 (W 0.00194558) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.375549 ± 0.00228496 (W 0.00139948) | 0.406039 ± 0.00194241 (W 0.00384058) | 1.36597 ± 0.00334645 (W 0.00256042) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.380798 ± 0.0032881 (W 0.00103602) | 0.397428 ± 0.00128461 (W 0.00102546) | 1.29845 ± 0.00708673 (W 0.00642185) | · | 🔵 colmat 3.41× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00143 ± 6.08276e-05 (W 3.76829e-05) | 0.00325 ± 3e-05 (W 3.43511e-05) | 0.00921 ± 2.51661e-05 (W 9.13471e-05) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 6.44× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006879 ± 5.1449e-05 (W 4.89203e-05) | 0.018589 ± 0.000640807 (W 0.00275283) | 0.02358 ± 0.000309246 (W 0.00034018) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020479 ± 0.000118731 (W 7.27276e-05) | 0.041689 ± 0.00156607 (W 0.00402606) | 0.065828 ± 0.000759759 (W 0.000988797) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047498 ± 0.000396594 (W 0.000207611) | 0.065348 ± 0.0022913 (W 0.00210716) | 0.156946 ± 0.000897952 (W 0.00145245) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.156425 ± 0.000443216 (W 0.000427259) | 0.160045 ± 0.000456216 (W 0.000867104) | 0.498954 ± 0.00386658 (W 0.00315458) | · | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.371329 ± 0.00731192 (W 0.00132053) | 0.382268 ± 0.00059 (W 0.00165826) | 1.19762 ± 0.00364682 (W 0.00730778) | · | 🔵 colmat 3.23× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.23477 ± 0.00158613 (W 0.00407633) | 1.23554 ± 0.00263591 (W 0.00212545) | 3.8443 ± 0.00283999 (W 0.0157633) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.91615 ± 0.00810442 (W 0.00442368) | 2.92092 ± 0.0057212 (W 0.00432216) | 9.11594 ± 0.0148708 (W 0.0205248) | · | 🔵 colmat 3.13× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 9.93529 ± 0.022324 (W 0.0059015) | 9.94443 ± 0.0399737 (W 0.0133813) | 30.6776 ± 0.0130205 (W 0.0238919) | · | 🔵 colmat 3.09× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345219 ± 0.000719653 (W 0.00170666) | 0.98093 ± 0.000661438 (W 0.00686824) | 6.77695 ± 0.0103051 (W 0.00925169) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 19.63× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.411147 ± 0.00217633 (W 0.00281654) | 0.464075 ± 0.00188691 (W 0.00355115) | 1.35991 ± 0.00428253 (W 0.0186034) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.31× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.382788 ± 0.00176423 (W 0.00134698) | 0.397489 ± 0.00115067 (W 0.00142116) | 1.23948 ± 0.00506508 (W 0.00467631) | · | 🔵 colmat 3.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376968 ± 0.000989409 (W 0.00176872) | 0.411267 ± 0.00612111 (W 0.0056947) | 1.36944 ± 0.000678102 (W 0.00280647) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 2.08167e-05 (W 3.39116e-05) | 0.00175 ± 5.1316e-05 (W 0.000149733) | 0.00238 ± 9.16515e-05 (W 0.000119791) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 3.90× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00162 ± 0.000147309 (W 0.000113446) | 0.00553 ± 0.000213854 (W 0.000713814) | 0.0057 ± 5e-05 (W 7.8436e-05) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00341 ± 0.000183576 (W 0.000112273) | 0.018899 ± 0.000841752 (W 0.000884751) | 0.010389 ± 7.23418e-05 (W 0.000124211) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00658 ± 2.3388e-05 (W 6.2954e-05) | 0.044948 ± 0.00186951 (W 0.00112825) | 0.023919 ± 3.00056e-05 (W 0.000387572) | 🔵 colmat 6.83× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020939 ± 0.000170098 (W 6.37981e-05) | 0.114397 ± 0.0247529 (W 0.0201616) | 0.066888 ± 0.000631057 (W 0.00112607) | 🔵 colmat 5.46× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050588 ± 0.00029023 (W 0.000130864) | 0.126416 ± 0.00718322 (W 0.0107408) | 0.171445 ± 0.000299054 (W 0.00143021) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.157925 ± 0.000530031 (W 0.000290172) | 0.231673 ± 0.00255781 (W 0.00435178) | 0.499765 ± 0.00425552 (W 0.00297898) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.16× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.373229 ± 0.00864643 (W 0.00130151) | 0.431766 ± 0.00508174 (W 0.0171953) | 1.22355 ± 0.0115388 (W 0.00577817) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29346 ± 0.0127955 (W 0.00678587) | 1.29159 ± 0.00245601 (W 0.00457886) | 3.84138 ± 0.00180872 (W 0.00298172) | · | 🔵 colmat 2.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064418 ± 0.00021 (W 0.00032775) | 0.178185 ± 0.000713947 (W 0.000666901) | 0.174414 ± 0.0024693 (W 0.00125722) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.049078 ± 0.000352501 (W 0.000147324) | 0.083727 ± 0.000977343 (W 0.000987887) | 0.156335 ± 0.00176162 (W 0.00086337) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.046868 ± 0.000832569 (W 6.16441e-05) | 0.060608 ± 0.000326037 (W 0.00136896) | 0.243132 ± 0.000372872 (W 0.0017614) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 5.19× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051849 ± 0.000133593 (W 5.88923e-05) | 0.065418 ± 0.00153424 (W 0.00129521) | 0.180274 ± 0.00296844 (W 0.00110269) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0006 ± 1.52753e-05 (W 3.64582e-05) | 0.00155 ± 7.23418e-05 (W 0.000132552) | 0.00236 ± 2e-05 (W 0.000114455) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.93× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0017 ± 0.000108167 (W 0.000102127) | 0.005499 ± 0.000154942 (W 0.00045254) | 0.00565 ± 1.1547e-05 (W 5.48015e-05) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00343 ± 6.245e-05 (W 7.56968e-05) | 0.018959 ± 0.000280957 (W 0.000572648) | 0.010369 ± 2.85832e-05 (W 0.00016557) | 🔵 colmat 5.53× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00655 ± 2.64575e-05 (W 2.97523e-05) | 0.044119 ± 0.000648496 (W 0.00442739) | 0.02401 ± 0.00032131 (W 0.000325114) | 🔵 colmat 6.74× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020899 ± 2.62742e-05 (W 5.17523e-05) | 0.114926 ± 0.0251354 (W 0.0232955) | 0.066868 ± 0.000708828 (W 0.00116378) | 🔵 colmat 5.50× faster than `faer` | 🔵 colmat 3.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050418 ± 4e-05 (W 0.000170732) | 0.130886 ± 0.019768 (W 0.011703) | 0.170975 ± 0.000265726 (W 0.00184782) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 3.39× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158035 ± 0.000675747 (W 0.000806722) | 0.231902 ± 0.000776595 (W 0.00739082) | 0.498314 ± 0.000999173 (W 0.00205276) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.371688 ± 0.0018592 (W 0.00118086) | 0.443956 ± 0.00484957 (W 0.0175869) | 1.21423 ± 0.00512646 (W 0.00427913) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.29562 ± 0.00422876 (W 0.00706109) | 1.29152 ± 0.0018545 (W 0.0072686) | 3.83539 ± 0.00435749 (W 0.00927022) | · | 🔵 colmat 2.96× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085267 ± 0.000759375 (W 0.000120595) | 0.240292 ± 0.00110902 (W 0.00212081) | 0.494324 ± 0.00121076 (W 0.00148476) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 5.80× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.056648 ± 0.000282194 (W 0.000142373) | 0.067548 ± 0.000433406 (W 0.000706402) | 0.202793 ± 0.0239741 (W 0.00840687) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052009 ± 0.000220863 (W 0.000178185) | 0.065388 ± 0.00101283 (W 0.00207206) | 0.179584 ± 0.00166051 (W 0.00101512) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.046778 ± 0.000680933 (W 0.00011312) | 0.061828 ± 6.35085e-05 (W 0.00169715) | 0.243982 ± 0.000634264 (W 0.00129556) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 5.22× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001099 ± 3.06649e-05 (W 1.81659e-05) | 0.00271 ± 4.04145e-05 (W 0.000115456) | 0.003579 ± 2.0664e-05 (W 6.33893e-05) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 3.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00369 ± 0.000130309 (W 0.00012857) | 0.01295 ± 0.000181475 (W 0.000948815) | 0.012739 ± 3.60555e-05 (W 0.000152234) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010489 ± 2.09841e-05 (W 2.47649e-05) | 0.043098 ± 0.000389923 (W 0.00062232) | 0.033799 ± 0.000312143 (W 0.000553986) | 🔵 colmat 4.11× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024729 ± 6.80686e-05 (W 2.85517e-05) | 0.053388 ± 0.00449478 (W 0.00486472) | 0.085497 ± 0.000817784 (W 0.00153469) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 3.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077788 ± 0.000215484 (W 9.10999e-05) | 0.109146 ± 0.000605071 (W 0.003474) | 0.250332 ± 0.00185538 (W 0.00199585) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.182555 ± 0.00099222 (W 0.000786646) | 0.210483 ± 0.0013168 (W 0.00496367) | 0.601323 ± 0.00050719 (W 0.00149608) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.617361 ± 0.00148123 (W 0.00126722) | 0.617572 ± 0.00168146 (W 0.00144544) | 1.92638 ± 0.00849645 (W 0.00731266) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47931 ± 0.00195772 (W 0.0045557) | 1.47879 ± 0.00305431 (W 0.00453991) | 4.76275 ± 0.0279432 (W 0.0049039) | · | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.95664 ± 0.00710049 (W 0.00557332) | 4.94888 ± 0.00632553 (W 0.00358869) | 15.2067 ± 0.0242412 (W 0.0191036) | · | 🔵 colmat 3.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208723 ± 0.000728922 (W 0.000996733) | 0.282441 ± 0.000376076 (W 0.00122659) | 0.595882 ± 0.0045618 (W 0.00209703) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.211803 ± 0.00104002 (W 0.00109904) | 0.261842 ± 0.000369892 (W 0.0087192) | 0.684219 ± 0.00106003 (W 0.0114539) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.193633 ± 0.00152373 (W 0.000841695) | 0.216803 ± 0.000275923 (W 0.00175441) | 0.682108 ± 0.000607953 (W 0.00131739) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197524 ± 0.000821462 (W 0.00107705) | 0.204824 ± 0.000550515 (W 0.000934971) | 0.615871 ± 0.0024727 (W 0.00551537) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00108 ± 2.51661e-05 (W 2.88097e-05) | 0.00275 ± 2.6839e-05 (W 0.000119875) | 0.003669 ± 0.000105263 (W 6.78985e-05) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00364 ± 3.60555e-05 (W 6.22109e-05) | 0.01333 ± 0.000233303 (W 0.000502603) | 0.01279 ± 8.02081e-05 (W 7.51552e-05) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01046 ± 4.17971e-05 (W 3.74593e-05) | 0.043339 ± 0.000527162 (W 0.000930673) | 0.033789 ± 0.000130767 (W 0.000516796) | 🔵 colmat 4.14× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024789 ± 3.09892e-05 (W 7.65258e-05) | 0.052058 ± 0.00219585 (W 0.00580761) | 0.086058 ± 3.10966e-05 (W 0.00124732) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.077587 ± 2.28108e-05 (W 0.00033307) | 0.110007 ± 0.00152975 (W 0.00279664) | 0.249132 ± 0.00371767 (W 0.00249804) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.183394 ± 0.00037272 (W 0.000734724) | 0.210833 ± 0.000996228 (W 0.00473798) | 0.599701 ± 0.00131092 (W 0.00168148) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.618193 ± 0.00131157 (W 0.00127805) | 0.618131 ± 0.000332927 (W 0.003075) | 1.92768 ± 0.00432241 (W 0.00907213) | · | 🔵 colmat 3.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.47888 ± 0.00184069 (W 0.00190684) | 1.48127 ± 0.00256852 (W 0.00216125) | 4.68083 ± 0.0134745 (W 0.013186) | · | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 4.9577 ± 0.00284955 (W 0.0098187) | 4.94886 ± 0.0110732 (W 0.00315689) | 15.1762 ± 0.0187949 (W 0.0243653) | · | 🔵 colmat 3.06× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202474 ± 0.00010055 (W 0.00137879) | 0.509694 ± 0.00598082 (W 0.00894525) | 0.979418 ± 0.00428426 (W 0.00327425) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 4.84× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.209813 ± 0.00212389 (W 0.00201194) | 0.233013 ± 0.000998885 (W 0.00146796) | 0.674658 ± 0.00102929 (W 0.00135473) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.198413 ± 0.00282382 (W 0.000713583) | 0.204513 ± 0.000557208 (W 0.00110281) | 0.616101 ± 0.00183826 (W 0.00548734) | · | 🔵 colmat 3.11× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.194114 ± 0.000738018 (W 0.000982607) | 0.217594 ± 0.00109446 (W 0.00186932) | 0.682009 ± 0.00120418 (W 0.00243279) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `75a502ed5241bf88aaaf98575949fae957512fdc877ba2b901b2d7cdbe86220b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 4 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-mkl-4t --job-id 10947 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T012021Z-p281.6-before-colmat-kernels-mkl-4t/`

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
  - 4T: min 2000000 kHz, mean 2957892.417 kHz, median 2966486.5 kHz; max 42.625 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1199 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (16 sample(s) across 5 cell(s); recorded; run kept).**
</details>

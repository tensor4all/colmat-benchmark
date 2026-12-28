# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:56:49.288048Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.54%, worst 9.89% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 7 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 1.87083e-05) | 0.00095 ± 5.7735e-06 (W 2.60768e-05) | 0.00077 ± 1.1547e-05 (W 3.4641e-05) | · | 🔴 colmat 1.26× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 4.04145e-05 (W 6.23394e-05) | 0.0062 ± 1.95021e-05 (W 2.71348e-05) | 0.0058 ± 2.51661e-05 (W 3.22056e-05) | · | 🔴 colmat 1.07× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0198 ± 6.40859e-05 (W 5.86617e-05) | 0.01992 ± 5.55608e-05 (W 8.04755e-05) | 0.0193 ± 4.10731e-05 (W 5.57342e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.048169 ± 0.000471042 (W 0.000115236) | 0.047928 ± 0.000234521 (W 7.93303e-05) | 0.060088 ± 0.000225019 (W 0.000136931) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160075 ± 0.000385876 (W 0.000742341) | 0.159635 ± 0.000675154 (W 0.000927901) | 0.193084 ± 0.000281129 (W 0.000783818) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.378668 ± 0.0027587 (W 0.0013687) | 0.379308 ± 0.00731385 (W 0.00140719) | 0.451906 ± 0.00159423 (W 0.00131131) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25359 ± 0.00143683 (W 0.000992522) | 1.26526 ± 0.0103446 (W 0.00121459) | 1.48284 ± 0.00142084 (W 0.00233011) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95253 ± 0.00911976 (W 0.00118354) | 2.93791 ± 0.00425265 (W 0.00537808) | 3.48845 ± 0.00110704 (W 0.00155386) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1138 ± 0.095527 (W 0.00673967) | 10.0631 ± 0.0188033 (W 0.00543793) | 11.594 ± 0.0029595 (W 0.00748406) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.537053 ± 0.00185008 (W 0.00234674) | 0.531024 ± 0.00301606 (W 0.00198462) | 0.624251 ± 0.00329437 (W 0.00467335) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.494534 ± 0.0013933 (W 0.00182173) | 0.526384 ± 0.0163089 (W 0.0167049) | 0.776815 ± 0.00702388 (W 0.0151482) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.383878 ± 0.00258543 (W 0.00151205) | 0.385677 ± 0.0020294 (W 0.00151757) | 0.511794 ± 0.00093535 (W 0.00287331) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413747 ± 0.00169759 (W 0.00161573) | 0.415187 ± 0.00141297 (W 0.00437456) | 0.516104 ± 0.000235018 (W 0.00149702) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 5.7735e-06 (W 2.28035e-05) | 0.00094 ± 2e-05 (W 2.50998e-05) | 0.00079 ± 1.1547e-05 (W 2.16795e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006199 ± 1.51767e-05 (W 6.0895e-05) | 0.00621 ± 1.52753e-05 (W 3.2912e-05) | 0.00573 ± 1e-05 (W 3.04828e-05) | · | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019789 ± 3.05014e-05 (W 3.93103e-05) | 0.019919 ± 5.50757e-05 (W 4.7119e-05) | 0.01925 ± 2.09841e-05 (W 4.52802e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047779 ± 0.000130512 (W 0.000185694) | 0.047979 ± 0.000137369 (W 9.39537e-05) | 0.059958 ± 0.000147309 (W 4.5926e-05) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160405 ± 0.000375899 (W 0.00122149) | 0.159285 ± 0.00103905 (W 0.00114786) | 0.193144 ± 0.000105987 (W 0.000908608) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.382208 ± 0.00365318 (W 0.0015035) | 0.377868 ± 0.000735711 (W 0.00126725) | 0.451905 ± 0.00148929 (W 0.00143174) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25148 ± 0.00627023 (W 0.00127918) | 1.25212 ± 0.00398865 (W 0.000943743) | 1.48456 ± 0.0057838 (W 0.00153531) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94759 ± 0.00733651 (W 0.00137499) | 2.95028 ± 0.003791 (W 0.00743061) | 3.49172 ± 0.000892741 (W 0.00422324) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1194 ± 0.014815 (W 0.0047812) | 10.0797 ± 0.0152581 (W 0.00856947) | 11.6558 ± 0.0554893 (W 0.0227724) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.354349 ± 0.00381629 (W 0.00143449) | 0.354059 ± 0.000807372 (W 0.00160874) | 0.62558 ± 0.00131011 (W 0.00166533) | · | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.509534 ± 0.00198586 (W 0.00390558) | 0.518113 ± 0.00945333 (W 0.0040945) | 0.656639 ± 0.0132645 (W 0.00374188) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.416227 ± 0.0234107 (W 0.00139065) | 0.411948 ± 0.00117186 (W 0.00152131) | 0.514774 ± 0.00111733 (W 0.00126729) | · | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.387488 ± 0.0026501 (W 0.00106097) | 0.384838 ± 0.00130757 (W 0.00132483) | 0.509304 ± 0.000666694 (W 0.00116559) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00326 ± 5.19615e-06 (W 3.78153e-05) | 0.00324 ± 5.7735e-06 (W 2.49439e-05) | 0.00449 ± 1e-05 (W 3.49285e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023269 ± 3.78594e-05 (W 4.92971e-05) | 0.02332 ± 3.19427e-05 (W 0.00066732) | 0.032289 ± 7.76745e-05 (W 0.000160842) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077647 ± 0.000142397 (W 0.00070033) | 0.077517 ± 6.56531e-05 (W 0.00205034) | 0.101457 ± 0.000511566 (W 0.000342865) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185664 ± 0.000597523 (W 0.00108105) | 0.185615 ± 0.000568771 (W 0.000906184) | 0.240813 ± 0.000433128 (W 0.00117019) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.614641 ± 0.00253016 (W 0.00119215) | 0.61283 ± 0.00282665 (W 0.00160007) | 0.783366 ± 0.00205081 (W 0.00135978) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46239 ± 0.00191656 (W 0.0017641) | 1.46718 ± 0.00165784 (W 0.00121928) | 1.87516 ± 0.00726495 (W 0.00247376) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.85662 ± 0.00413005 (W 0.00179541) | 4.85217 ± 0.0145832 (W 0.00492639) | 6.16151 ± 0.0299888 (W 0.00391064) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5221 ± 0.0254445 (W 0.0078593) | 11.5142 ± 0.00979035 (W 0.00311045) | 14.5242 ± 0.0231803 (W 0.0219722) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.5932 ± 0.0479187 (W 0.0472474) | 39.6479 ± 0.150784 (W 0.0311411) | 49.2283 ± 0.138434 (W 0.0351566) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.51427 ± 0.00411857 (W 0.0014108) | 1.51069 ± 0.00555447 (W 0.00183504) | 2.55937 ± 0.00549173 (W 0.00431636) | · | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.594 ± 0.00449813 (W 0.00529574) | 1.64443 ± 0.0279955 (W 0.00426877) | 2.31031 ± 0.00231664 (W 0.00327522) | · | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.48213 ± 0.00132616 (W 0.0015828) | 1.48667 ± 0.00826097 (W 0.00233332) | 1.94467 ± 0.00271417 (W 0.00148554) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51315 ± 0.00674563 (W 0.00200679) | 1.51338 ± 0.00390392 (W 0.00244616) | 2.10166 ± 0.00252582 (W 0.00239765) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 1.1547e-05 (W 5.35724e-05) | 0.00325 ± 1.1547e-05 (W 3.92836e-05) | 0.00449 ± 1.52753e-05 (W 4.23462e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023319 ± 1e-05 (W 4.92463e-05) | 0.023399 ± 2.47049e-05 (W 6.23562e-05) | 0.032229 ± 8.544e-05 (W 0.000209452) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077507 ± 0.000109134 (W 7.77702e-05) | 0.077358 ± 0.000124808 (W 0.00215116) | 0.101326 ± 0.000346237 (W 0.000840771) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186345 ± 3.19427e-05 (W 0.00108787) | 0.186304 ± 0.00146919 (W 0.000850194) | 0.241103 ± 0.0001795 (W 0.00133176) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.611931 ± 0.000988753 (W 0.00117745) | 0.614901 ± 0.00246672 (W 0.00117455) | 0.783716 ± 0.000523466 (W 0.00942992) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47179 ± 0.00765667 (W 0.0014042) | 1.46396 ± 0.00286936 (W 0.00136826) | 1.86564 ± 0.0020195 (W 0.00271632) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.85559 ± 0.00578425 (W 0.00590917) | 4.85524 ± 0.0292348 (W 0.0100929) | 6.16762 ± 0.00388228 (W 0.0112628) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5123 ± 0.0138723 (W 0.010814) | 11.5093 ± 0.0108373 (W 0.00815658) | 14.5508 ± 0.0301042 (W 0.00743585) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.5809 ± 0.0269403 (W 0.0286119) | 39.6404 ± 0.0368182 (W 0.0220437) | 49.1486 ± 0.199555 (W 0.0369145) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35363 ± 0.00094328 (W 0.00144755) | 1.3511 ± 0.00256894 (W 0.00173485) | 2.02272 ± 0.00118981 (W 0.0025748) | · | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.5886 ± 0.0031154 (W 0.00200418) | 1.61084 ± 0.0117912 (W 0.00408803) | 2.32478 ± 0.00568694 (W 0.00251513) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51074 ± 0.000981495 (W 0.0027576) | 1.51306 ± 0.00279659 (W 0.00124502) | 2.10592 ± 0.00601142 (W 0.00184692) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.4899 ± 0.00802162 (W 0.00151494) | 1.49209 ± 0.00865558 (W 0.00181597) | 1.94237 ± 0.00297781 (W 0.0016159) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 1e-05 (W 2.44949e-05) | 0.00054 ± 1.1547e-05 (W 1.92354e-05) | 0.00045 ± 1e-05 (W 2.07364e-05) | · | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003039 ± 5.50757e-06 (W 2.77489e-05) | 0.00303 ± 1.73205e-05 (W 2.48998e-05) | 0.00288 ± 5.7735e-06 (W 2.34563e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00977 ± 1.57162e-05 (W 3.82792e-05) | 0.00976 ± 2.51661e-05 (W 3.22986e-05) | 0.00953 ± 5.7735e-06 (W 3.11336e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02422 ± 9.66454e-05 (W 5.32278e-05) | 0.02431 ± 0.000181403 (W 0.000164357) | 0.026979 ± 0.000329596 (W 0.00011929) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077478 ± 7.0406e-05 (W 6.57442e-05) | 0.077627 ± 0.000368646 (W 0.000116505) | 0.083797 ± 0.000770779 (W 0.000251903) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185814 ± 0.000697116 (W 0.00142543) | 0.185194 ± 0.000932877 (W 0.00141987) | 0.197014 ± 0.000560476 (W 0.00115658) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.619191 ± 0.000299967 (W 0.0014849) | 0.61951 ± 0.000465618 (W 0.00133296) | 0.653349 ± 0.00158387 (W 0.00198325) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.45964 ± 0.0114782 (W 0.00131018) | 1.46426 ± 0.0053222 (W 0.00177586) | 1.52867 ± 0.00601678 (W 0.00155751) | · | · |  |
| `gemm/768x768x768/b1` | 5.05547 ± 0.0427989 (W 0.00309371) | 4.99358 ± 0.0140305 (W 0.00219343) | 5.05316 ± 0.0193239 (W 0.00854738) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234032 ± 0.00406593 (W 0.000995578) | 0.233702 ± 0.00540341 (W 0.0013572) | 0.297931 ± 0.000715006 (W 0.00190458) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.196204 ± 0.00850143 (W 0.00126325) | 0.195524 ± 0.00075387 (W 0.00125842) | 0.257472 ± 0.00855149 (W 0.00116427) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.185105 ± 0.00211178 (W 0.000910895) | 0.186344 ± 0.00141454 (W 0.00114898) | 0.220683 ± 0.000456216 (W 0.00117595) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205913 ± 0.000874437 (W 0.00113107) | 0.205094 ± 4.50925e-05 (W 0.00130802) | 0.293681 ± 0.00160908 (W 0.0013654) | · | 🔵 colmat 1.43× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 4.93288e-05 (W 2.16795e-05) | 0.00052 ± 0 (W 2.8376e-05) | 0.00044 ± 1.52753e-05 (W 1.78885e-05) | · | 🔴 colmat 1.27× slower than `lapack-openblas` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 1.52753e-05 (W 2.77705e-05) | 0.00303 ± 1e-05 (W 2.07171e-05) | 0.00288 ± 5.7735e-06 (W 2.78604e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00978 ± 1.51767e-05 (W 2.88149e-05) | 0.00978 ± 6.08276e-06 (W 3.2912e-05) | 0.00953 ± 4.04145e-05 (W 3.36779e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024269 ± 9.53939e-05 (W 0.000618852) | 0.024339 ± 0.000133979 (W 0.000121738) | 0.02674 ± 9.49052e-05 (W 4.72038e-05) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077588 ± 0.000122312 (W 7.53744e-05) | 0.077528 ± 0.000116762 (W 6.31292e-05) | 0.084297 ± 0.000151318 (W 0.000462155) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.185424 ± 0.000299388 (W 0.00103866) | 0.186624 ± 0.000511175 (W 0.000876641) | 0.197384 ± 0.000520481 (W 0.000840028) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.62146 ± 0.00275023 (W 0.00121223) | 0.62051 ± 0.00237327 (W 0.00128433) | 0.65267 ± 0.00707003 (W 0.00114557) | · | · |  |
| `gemm/512x512x512/b1` | 1.45999 ± 0.00214826 (W 0.00133736) | 1.45732 ± 0.0015187 (W 0.00119477) | 1.52667 ± 0.0111805 (W 0.00222543) | · | · |  |
| `gemm/768x768x768/b1` | 4.98317 ± 0.0146014 (W 0.00205783) | 4.99515 ± 0.0332699 (W 0.00250537) | 5.04525 ± 0.00762152 (W 0.00175596) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33563 ± 0.000531072 (W 0.00114045) | 0.33505 ± 0.000406325 (W 0.000996422) | 0.276741 ± 0.00096435 (W 0.00122987) | · | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.216423 ± 0.000107858 (W 0.00125289) | 0.218653 ± 0.0026189 (W 0.00140532) | 0.433996 ± 0.00814506 (W 0.00174655) | · | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.205143 ± 0.000452438 (W 0.00125344) | 0.206544 ± 0.00111556 (W 0.00137125) | 0.31343 ± 0.0132159 (W 0.00158317) | · | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189464 ± 0.00381011 (W 0.00111349) | 0.185864 ± 0.000699738 (W 0.000966375) | 0.223713 ± 0.00402324 (W 0.0011454) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 2.50998e-05) | 0.00159 ± 1.52753e-05 (W 2.91548e-05) | 0.00222 ± 0 (W 2.56554e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01219 ± 4.68722e-05 (W 3.95891e-05) | 0.01213 ± 1.52753e-05 (W 3.44427e-05) | 0.0147 ± 5.16753e-05 (W 4.25476e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038609 ± 3.51188e-05 (W 5.37234e-05) | 0.038558 ± 2.62742e-05 (W 3.66224e-05) | 0.044578 ± 0.000237978 (W 0.000115561) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090987 ± 0.000429108 (W 0.000679507) | 0.090937 ± 0.000149701 (W 9.05831e-05) | 0.102756 ± 0.000172357 (W 0.000278622) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.3059 ± 0.000604508 (W 0.00162872) | 0.30484 ± 0.000237978 (W 0.00116407) | 0.333249 ± 0.000821566 (W 0.00247898) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.731407 ± 0.00129651 (W 0.00166994) | 0.729968 ± 0.0020268 (W 0.00125394) | 0.792616 ± 0.00547888 (W 0.00137679) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43012 ± 0.00074 (W 0.00163995) | 2.43461 ± 0.016516 (W 0.00260572) | 2.55667 ± 0.00673539 (W 0.00696289) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.73914 ± 0.0225316 (W 0.00154814) | 5.74337 ± 0.00585155 (W 0.00252212) | 6.03732 ± 0.0167797 (W 0.00555732) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.5635 ± 0.0477248 (W 0.00638136) | 19.6923 ± 0.100819 (W 0.01291) | 20.1805 ± 0.115521 (W 0.0121921) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.766426 ± 0.00297168 (W 0.00206586) | 0.763836 ± 0.00131651 (W 0.00143806) | 0.914892 ± 0.000480538 (W 0.00192324) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.799995 ± 0.0100117 (W 0.00647421) | 0.800425 ± 0.0137314 (W 0.00319409) | 1.10608 ± 0.000676011 (W 0.00367849) | · | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.768435 ± 0.000538034 (W 0.00139483) | 0.769206 ± 0.00060531 (W 0.00121531) | 0.894802 ± 0.000425594 (W 0.00191946) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.767026 ± 0.00732894 (W 0.0068927) | 0.755266 ± 0.0156993 (W 0.00137538) | 1.02087 ± 0.00211297 (W 0.00298332) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 3.64692e-05) | 0.0016 ± 0 (W 2.28035e-05) | 0.00222 ± 2.51661e-05 (W 2.99366e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01214 ± 3.04467e-05 (W 3.15801e-05) | 0.01213 ± 3.51188e-05 (W 3.59207e-05) | 0.014679 ± 4.0501e-05 (W 6.52863e-05) | · | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038619 ± 1.18462e-05 (W 6.64093e-05) | 0.038619 ± 5.32948e-05 (W 3.58078e-05) | 0.044319 ± 2.13776e-05 (W 8.84494e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091007 ± 0.000289194 (W 0.000117473) | 0.090837 ± 0.000216333 (W 0.000680977) | 0.102897 ± 0.000501199 (W 0.00021631) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30555 ± 0.000342394 (W 0.00108621) | 0.30571 ± 0.000555419 (W 0.00136287) | 0.33276 ± 0.000516721 (W 0.00123242) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.728867 ± 0.0110163 (W 0.000984038) | 0.731497 ± 0.0011582 (W 0.00111563) | 0.785435 ± 0.00626179 (W 0.00128042) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.42606 ± 0.0033545 (W 0.00162508) | 2.43716 ± 0.00486409 (W 0.00242023) | 2.55048 ± 0.00533772 (W 0.00531205) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.72622 ± 0.00252395 (W 0.00316829) | 5.74678 ± 0.00907879 (W 0.00126276) | 6.10487 ± 0.011661 (W 0.0118136) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.5752 ± 0.0292715 (W 0.00451837) | 19.5596 ± 0.0613955 (W 0.0190533) | 20.0313 ± 0.0450102 (W 0.0186613) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.796435 ± 0.000313209 (W 0.001342) | 0.795185 ± 0.00227359 (W 0.00112954) | 0.93681 ± 0.00400853 (W 0.00108806) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.806215 ± 0.00603961 (W 0.00399669) | 0.814105 ± 0.00711215 (W 0.00355134) | 1.13952 ± 0.00116013 (W 0.00326792) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.768736 ± 0.00817543 (W 0.00124463) | 0.755386 ± 0.00743374 (W 0.00346079) | 1.01845 ± 0.00246681 (W 0.00399579) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.778625 ± 0.00539073 (W 0.00128448) | 0.768866 ± 0.000325935 (W 0.00100074) | 0.894292 ± 0.000645523 (W 0.00126691) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `5702a169472b545ca4ab202734717b1bf207879a45dfaec6f9d216445a281cdd`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-openblas-1t --job-id 4615 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T174937Z-p281.5-after-colmat-kernels-openblas-1t/`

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
  - 1T: min 2960419 kHz, mean 2978873.33 kHz, median 2978737.0 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1325 sample(s))
</details>

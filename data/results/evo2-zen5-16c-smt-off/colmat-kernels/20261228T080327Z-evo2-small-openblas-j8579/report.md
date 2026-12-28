# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T08:23:24.038959Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.65%, worst 271.13% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.34%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 1.52753e-05 (W 2.70185e-05) | 0.00096 ± 1.52753e-05 (W 2.16795e-05) | 0.00079 ± 1e-05 (W 2.38747e-05) | · | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006219 ± 1.51767e-05 (W 3.77518e-05) | 0.00621 ± 1.52753e-05 (W 3.59333e-05) | 0.00585 ± 2.64575e-05 (W 2.56944e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019849 ± 2.70247e-05 (W 5.47385e-05) | 0.02008 ± 8.94446e-05 (W 4.86652e-05) | 0.01913 ± 2.00083e-05 (W 1.64104e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047859 ± 0.000373698 (W 0.000525564) | 0.047838 ± 0.000341058 (W 7.76679e-05) | 0.060458 ± 0.000165227 (W 0.000131719) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160335 ± 0.000520416 (W 0.000708823) | 0.160115 ± 0.000238956 (W 0.000971571) | 0.194504 ± 0.000155027 (W 0.0011583) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.380488 ± 0.0029829 (W 0.00107442) | 0.377718 ± 0.0016632 (W 0.00107263) | 0.454096 ± 0.000390474 (W 0.00166371) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25419 ± 0.00257287 (W 0.000996135) | 1.25697 ± 0.00471464 (W 0.00274781) | 1.48938 ± 0.00152992 (W 0.0018172) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.95134 ± 0.0192246 (W 0.00326712) | 2.9418 ± 0.0116586 (W 0.00129908) | 3.52304 ± 0.00591157 (W 0.00282129) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1396 ± 0.022084 (W 0.00767574) | 10.1036 ± 0.0215481 (W 0.00679493) | 11.7113 ± 0.0423586 (W 0.0160517) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534182 ± 0.0001948 (W 0.00193875) | 0.536022 ± 0.00466974 (W 0.0025461) | 0.61742 ± 0.000941533 (W 0.0016813) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.497274 ± 0.00269371 (W 0.00417099) | 0.499084 ± 0.001638 (W 0.00222593) | 0.750055 ± 0.0285143 (W 0.0208986) | · | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.386057 ± 0.0007638 (W 0.00233325) | 0.383737 ± 0.00377097 (W 0.00165568) | 0.514663 ± 0.00263552 (W 0.00149664) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.412477 ± 0.00272342 (W 0.00125846) | 0.412627 ± 0.00233582 (W 0.00190128) | 0.515744 ± 0.00230918 (W 0.00146441) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1.1547e-05 (W 2.07364e-05) | 0.00095 ± 5.7735e-06 (W 2.30217e-05) | 0.00079 ± 1.1547e-05 (W 2.88097e-05) | · | 🔴 colmat 1.20× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00622 ± 3.78594e-05 (W 5.03806e-05) | 0.00622 ± 3.60555e-05 (W 4.6885e-05) | 0.00576 ± 5.7735e-06 (W 3.28816e-05) | · | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019899 ± 1.95021e-05 (W 3.84344e-05) | 0.019959 ± 3.60555e-05 (W 3.99162e-05) | 0.019539 ± 5.0797e-05 (W 4.97926e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047679 ± 2.52389e-05 (W 0.000210391) | 0.047729 ± 4.7648e-05 (W 0.000150234) | 0.060508 ± 7.76745e-05 (W 5.93734e-05) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.160395 ± 0.000373631 (W 0.000925403) | 0.160195 ± 0.000427122 (W 0.000372116) | 0.194304 ± 9.57096e-05 (W 0.000911087) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.379509 ± 0.00150038 (W 0.00142888) | 0.378548 ± 0.00142091 (W 0.00153545) | 0.454335 ± 0.0007975 (W 0.0014636) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.25449 ± 0.00854688 (W 0.00136566) | 1.25289 ± 0.00090062 (W 0.00143313) | 1.49014 ± 0.0102783 (W 0.0016019) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.94899 ± 0.00361007 (W 0.0122438) | 2.94477 ± 0.00306778 (W 0.00260921) | 3.52214 ± 0.00330636 (W 0.00158904) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 10.1243 ± 0.0161307 (W 0.00665266) | 10.0869 ± 0.016441 (W 0.00549428) | 11.6758 ± 0.0679404 (W 0.0105978) | · | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.358888 ± 0.0014441 (W 0.0016977) | 0.356749 ± 0.000911323 (W 0.00148639) | 0.627259 ± 0.0023778 (W 0.00150612) | · | 🔵 colmat 1.75× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.510693 ± 0.00329051 (W 0.00320284) | 0.500473 ± 0.00108839 (W 0.00321323) | 0.658578 ± 0.0044924 (W 0.0173417) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.414496 ± 0.00194661 (W 0.0013211) | 0.413626 ± 0.00148113 (W 0.00159969) | 0.516694 ± 0.000654836 (W 0.00119378) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385608 ± 0.00127931 (W 0.00129111) | 0.386678 ± 0.0037892 (W 0.000875414) | 0.512864 ± 0.00123077 (W 0.00157528) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003269 ± 2.66521e-05 (W 2.70592e-05) | 0.00325 ± 1e-05 (W 2.42528e-05) | 0.0045 ± 3.50761e-05 (W 2.30695e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023379 ± 6.80686e-05 (W 3.24037e-05) | 0.023409 ± 7.62693e-05 (W 2.5499e-05) | 0.032539 ± 0.000110151 (W 0.000128957) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077628 ± 0.000100135 (W 6.0368e-05) | 0.077668 ± 0.000171105 (W 0.000730264) | 0.101477 ± 0.000502143 (W 0.00086247) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186664 ± 0.00117547 (W 0.000940144) | 0.186374 ± 0.000245561 (W 0.00105829) | 0.242062 ± 0.00084198 (W 0.00114658) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.61582 ± 0.000720007 (W 0.00131016) | 0.61585 ± 0.00288465 (W 0.0015577) | 0.788446 ± 0.000552513 (W 0.0021525) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.46863 ± 0.00161707 (W 0.00207822) | 1.47213 ± 0.00253475 (W 0.00128859) | 1.87914 ± 0.000462267 (W 0.00556645) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.87589 ± 0.00999158 (W 0.0049476) | 4.86625 ± 0.0057961 (W 0.0079244) | 6.20744 ± 0.00559489 (W 0.00676687) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5403 ± 0.015327 (W 0.00264631) | 11.5569 ± 0.0129951 (W 0.00335634) | 14.6651 ± 0.0248121 (W 0.0171151) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7133 ± 0.0561971 (W 0.0207437) | 39.733 ± 0.0261267 (W 0.043238) | 49.2257 ± 0.0399117 (W 0.0167768) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.52169 ± 0.018982 (W 0.00242351) | 1.51311 ± 0.0167609 (W 0.00211251) | 2.56729 ± 0.00347052 (W 0.00911443) | · | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.6012 ± 0.00211091 (W 0.00310516) | 1.60372 ± 0.00711129 (W 0.00425726) | 2.29703 ± 0.00490743 (W 0.00982234) | · | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.49012 ± 0.00883127 (W 0.000903209) | 1.49301 ± 0.00699156 (W 0.0014739) | 1.96455 ± 0.00186182 (W 0.00159536) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51624 ± 0.00215792 (W 0.00155357) | 1.51915 ± 0.00670861 (W 0.00186816) | 2.12469 ± 0.00267025 (W 0.00338003) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00328 ± 5.7735e-06 (W 2.03027e-05) | 0.00325 ± 5.7735e-06 (W 2.795e-05) | 0.004509 ± 1.76163e-05 (W 2.19591e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023329 ± 9.02792e-05 (W 4.24264e-05) | 0.023389 ± 4.16333e-05 (W 2.70037e-05) | 0.032579 ± 0.00012079 (W 0.000129306) | · | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `gemm/96x96x96/b1` | 0.077717 ± 6.03352e-05 (W 9.38312e-05) | 0.077798 ± 0.000110761 (W 8.05314e-05) | 0.102037 ± 0.000429567 (W 0.000405117) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187225 ± 0.00164144 (W 0.000751248) | 0.186394 ± 0.00118992 (W 0.00103418) | 0.242562 ± 0.000682606 (W 0.00171741) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.6153 ± 0.00173606 (W 0.00143444) | 0.615401 ± 0.00300029 (W 0.00111309) | 0.788125 ± 0.000776724 (W 0.00196027) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 1.47454 ± 0.0128247 (W 0.00272399) | 1.47109 ± 0.0202642 (W 0.00147572) | 1.87952 ± 0.00243278 (W 0.00232502) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 4.87294 ± 0.00625544 (W 0.00242636) | 4.88735 ± 0.0262899 (W 0.00394358) | 6.23306 ± 0.0264948 (W 0.00829359) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 11.5262 ± 0.018579 (W 0.00701001) | 11.5595 ± 0.0163644 (W 0.00597702) | 14.7276 ± 0.0730463 (W 0.00788268) | · | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 39.7205 ± 0.0355793 (W 0.0377308) | 39.6907 ± 0.0276517 (W 0.025236) | 49.3413 ± 0.1146 (W 0.026487) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.36004 ± 0.000466863 (W 0.00136693) | 1.35425 ± 0.00588131 (W 0.00121048) | 2.02333 ± 0.0103911 (W 0.00488127) | · | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 1.61408 ± 0.0112985 (W 0.00225325) | 1.60366 ± 0.0060527 (W 0.00299225) | 2.32878 ± 0.00252556 (W 0.00215807) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 1.51562 ± 0.000222714 (W 0.00198161) | 1.51606 ± 0.0135483 (W 0.00260319) | 2.13345 ± 0.00299997 (W 0.0022112) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48922 ± 0.00536153 (W 0.00181014) | 1.48837 ± 0.00840409 (W 0.00242797) | 1.96447 ± 0.0015805 (W 0.00126238) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 5.7735e-06 (W 3.16228e-05) | 0.00053 ± 6.08276e-06 (W 2.50998e-05) | 0.00045 ± 5.7735e-06 (W 1.67332e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 1.1547e-05 (W 2.30217e-05) | 0.00303 ± 4.6188e-05 (W 2.58844e-05) | 0.00288 ± 5.7735e-06 (W 2.71514e-05) | · | 🔴 colmat 1.06× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0098 ± 1.09697e-05 (W 2.83072e-05) | 0.009789 ± 1.53948e-05 (W 2.78783e-05) | 0.00952 ± 1.52753e-05 (W 2.77705e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024339 ± 2.95014e-05 (W 0.0001235) | 0.024419 ± 0.000128582 (W 0.000626288) | 0.026359 ± 8.88819e-05 (W 0.00015949) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077678 ± 5.00033e-05 (W 0.000141044) | 0.077878 ± 0.000248396 (W 0.000662667) | 0.083147 ± 0.000259558 (W 0.000353626) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186825 ± 0.000721249 (W 0.000921043) | 0.185964 ± 0.000421031 (W 0.0012649) | 0.195884 ± 0.000831885 (W 0.0010151) | · | · |  |
| `gemm/384x384x384/b1` | 0.61978 ± 0.00129632 (W 0.00121125) | 0.61924 ± 0.00163465 (W 0.00104847) | 0.654549 ± 0.000675419 (W 0.000807144) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46342 ± 0.00628341 (W 0.00104637) | 1.46025 ± 0.00138392 (W 0.00123589) | 1.54663 ± 0.0278793 (W 0.00222467) | · | 🔵 colmat 1.06× faster than `lapack-openblas` (marginal: spread 0.66 of the difference) |  |
| `gemm/768x768x768/b1` | 5.01547 ± 0.0155218 (W 0.00174668) | 5.033 ± 0.0405536 (W 0.00932568) | 5.08853 ± 0.0113585 (W 0.0020584) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.233742 ± 0.00482876 (W 0.00125468) | 0.228512 ± 0.00537504 (W 0.00130161) | 0.263632 ± 0.00213682 (W 0.00119131) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.197353 ± 0.00444708 (W 0.00117567) | 0.195383 ± 0.00174782 (W 0.00118233) | 0.256851 ± 0.000480382 (W 0.00195171) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.185134 ± 0.000881892 (W 0.00137309) | 0.185154 ± 0.00060668 (W 0.00101062) | 0.222883 ± 0.00102487 (W 0.00124176) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.207433 ± 0.000850341 (W 0.000745401) | 0.205754 ± 0.00165472 (W 0.00124464) | 0.30732 ± 0.00032532 (W 0.00260568) | · | 🔵 colmat 1.48× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 5.7735e-06 (W 2.35627e-05) | 0.00054 ± 1e-05 (W 2.58844e-05) | 0.00045 ± 5.7735e-06 (W 1.48324e-05) | · | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00303 ± 5.7735e-06 (W 3.11448e-05) | 0.00303 ± 1e-05 (W 3.49285e-05) | 0.002879 ± 6.35085e-06 (W 2.51635e-05) | · | 🔴 colmat 1.05× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009799 ± 5.50757e-06 (W 2.73002e-05) | 0.0098 ± 1.52753e-05 (W 2.75735e-05) | 0.00956 ± 1e-05 (W 2.86234e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02457 ± 0.000312549 (W 0.000231195) | 0.024329 ± 0.000177764 (W 0.000159594) | 0.027159 ± 0.00012446 (W 0.000156404) | · | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.077818 ± 0.000137588 (W 7.49953e-05) | 0.077618 ± 0.000145717 (W 6.79139e-05) | 0.084687 ± 3.51188e-05 (W 0.000143308) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.186635 ± 0.000586063 (W 0.000926377) | 0.186504 ± 0.000641561 (W 0.000901759) | 0.198223 ± 0.000354594 (W 0.00132066) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61982 ± 0.00166683 (W 0.00142309) | 0.621641 ± 0.00167963 (W 0.00156198) | 0.657499 ± 0.00741322 (W 0.00111327) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.46169 ± 0.00286802 (W 0.00159992) | 1.46496 ± 0.00485984 (W 0.001697) | 1.55617 ± 0.0157467 (W 0.00212508) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.99139 ± 0.0111018 (W 0.00767593) | 4.99923 ± 0.0294573 (W 0.00111945) | 5.0889 ± 0.0228409 (W 0.00125172) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.336499 ± 0.00096566 (W 0.00149689) | 0.336729 ± 0.000765827 (W 0.00131829) | 0.277531 ± 0.00701385 (W 0.00156768) | · | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.218113 ± 0.000392088 (W 0.00136406) | 0.216934 ± 0.000702425 (W 0.00126815) | 0.445515 ± 0.000422067 (W 0.00258376) | · | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.206373 ± 0.00120832 (W 0.000810175) | 0.205643 ± 0.0008505 (W 0.000934007) | 0.30857 ± 0.0011102 (W 0.00150504) | · | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185545 ± 0.00349723 (W 0.000968454) | 0.186464 ± 0.00106566 (W 0.00115077) | 0.224003 ± 0.00052 (W 0.00113285) | · | 🔵 colmat 1.21× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 1.12694e-05 (W 3.08221e-05) | 0.0016 ± 1.52753e-05 (W 2.48998e-05) | 0.00224 ± 6.35085e-06 (W 2.28298e-05) | · | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012199 ± 2.28108e-05 (W 3.9323e-05) | 0.01213 ± 3.49333e-05 (W 3.43991e-05) | 0.01483 ± 5.1316e-05 (W 5.88583e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038749 ± 3.60555e-05 (W 3.51468e-05) | 0.038658 ± 0.000100732 (W 9.14877e-05) | 0.045008 ± 5.08626e-05 (W 7.01306e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091137 ± 0.000737857 (W 0.000655225) | 0.091317 ± 0.000286764 (W 0.000790778) | 0.102356 ± 1.12694e-05 (W 0.000595719) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.306841 ± 0.000706265 (W 0.000889248) | 0.3055 ± 0.000516408 (W 0.00136229) | 0.33197 ± 0.000408163 (W 0.00122838) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.731667 ± 0.00064355 (W 0.000904011) | 0.730897 ± 0.001205 (W 0.00161819) | 0.792955 ± 0.00707912 (W 0.00107101) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43331 ± 0.000998789 (W 0.00185808) | 2.4348 ± 0.00276277 (W 0.0011392) | 2.56052 ± 0.00922244 (W 0.00473697) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.74299 ± 0.00996836 (W 0.00926955) | 5.74403 ± 0.00451677 (W 0.00909332) | 6.02221 ± 0.0097174 (W 0.00234425) | · | · |  |
| `gemm/768x768x768/b1` | 19.5961 ± 0.0285409 (W 0.0204563) | 19.5985 ± 0.035603 (W 0.00868976) | 20.0678 ± 0.135999 (W 0.0159405) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.763094 ± 0.00374649 (W 0.00185253) | 0.760536 ± 0.000908394 (W 0.00169678) | 0.907402 ± 0.00314416 (W 0.0028672) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.826324 ± 0.0164202 (W 0.00194493) | 0.801195 ± 0.016483 (W 0.00176506) | 1.12333 ± 0.000815304 (W 0.00240491) | · | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.771864 ± 0.00730043 (W 0.00142634) | 0.770295 ± 0.00302775 (W 0.000962403) | 0.89321 ± 0.000448688 (W 0.000621574) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.760106 ± 0.00478502 (W 0.00444647) | 0.768396 ± 0.00657413 (W 0.000807608) | 1.05928 ± 0.00322082 (W 0.00263794) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00162 ± 1.1547e-05 (W 2.34521e-05) | 0.00161 ± 5.7735e-06 (W 2.30217e-05) | 0.00224 ± 1.52753e-05 (W 3.06301e-05) | · | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01218 ± 1.18462e-05 (W 2.20045e-05) | 0.01212 ± 2.02567e-05 (W 3.53454e-05) | 0.014859 ± 4.62637e-05 (W 6.10107e-05) | · | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038679 ± 4.04145e-05 (W 1.9084e-05) | 0.038669 ± 2.51661e-05 (W 4.313e-05) | 0.044988 ± 0.0001105 (W 0.000120089) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090927 ± 0.000164621 (W 8.09401e-05) | 0.091057 ± 0.000468757 (W 0.00204419) | 0.103597 ± 5.34821e-05 (W 0.000567816) | · | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.30622 ± 0.000520587 (W 0.00166038) | 0.30518 ± 0.00050899 (W 0.000806713) | 0.33398 ± 0.000986271 (W 0.00104914) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.733147 ± 0.00165573 (W 0.0012414) | 0.731587 ± 0.00281169 (W 0.00111229) | 0.791496 ± 0.00711772 (W 0.000969056) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 2.43532 ± 0.00586378 (W 0.00171512) | 2.43303 ± 0.00291839 (W 0.00182674) | 2.563 ± 0.0300241 (W 0.00195028) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 5.74906 ± 0.00599682 (W 0.00512815) | 5.73862 ± 0.00688625 (W 0.00322776) | 6.16466 ± 0.0353239 (W 0.00323014) | · | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 19.6304 ± 0.0138393 (W 0.0175838) | 19.6161 ± 0.0608575 (W 0.0214197) | 20.3742 ± 0.178264 (W 0.0261522) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.796895 ± 0.00135049 (W 0.00201192) | 0.797143 ± 0.000585048 (W 0.00150343) | 0.94505 ± 0.0046449 (W 0.000846486) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.809325 ± 0.002824 (W 0.00139988) | 0.805284 ± 0.00290044 (W 0.00669208) | 1.14235 ± 0.00223245 (W 0.00275497) | · | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.768656 ± 0.000855087 (W 0.00133623) | 0.756536 ± 0.00418789 (W 0.00138378) | 1.06487 ± 0.00207118 (W 0.00372975) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.772106 ± 0.0138906 (W 0.00141018) | 0.781215 ± 0.00641427 (W 0.00112303) | 0.893032 ± 3.51188e-05 (W 0.00153612) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00442 ± 0.00037272 (W 4.97715e-05) | 0.00528 ± 2.08167e-05 (W 3.08253e-05) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00551 ± 9.58662e-05 (W 8.8793e-05) | 0.00498 ± 1.52753e-05 (W 4.18234e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01493 ± 4.7085e-05 (W 4.36612e-05) | 0.022459 ± 0.000121533 (W 9.27265e-05) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.018689 ± 0.000439928 (W 0.000309387) | 0.01697 ± 9.02053e-05 (W 7.73518e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033139 ± 6.55744e-05 (W 0.000120083) | 0.052629 ± 0.000235903 (W 0.000207146) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046818 ± 0.000682794 (W 0.000535208) | 0.041939 ± 0.000104403 (W 0.0015939) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.060188 ± 0.000132035 (W 0.000114237) | 0.164315 ± 0.00029829 (W 0.0027766) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097967 ± 0.000559732 (W 0.00104242) | 0.107637 ± 0.000423474 (W 0.000694943) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.284821 ± 0.0023223 (W 0.00136093) | 1.62085 ± 0.00542901 (W 0.00710792) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.525314 ± 0.00405699 (W 0.0030961) | 0.624611 ± 0.0100733 (W 0.00223047) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.82992 ± 0.0120748 (W 0.00441697) | 13.5631 ± 0.037082 (W 0.024674) | - | 🔵 colmat 7.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.67415 ± 0.00894469 (W 0.00335974) | 5.32802 ± 0.0101871 (W 0.00769434) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.180565 ± 0.00120902 (W 0.00127636) | 0.556723 ± 0.00159739 (W 0.00281232) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.188794 ± 0.000754763 (W 0.0010223) | 0.285412 ± 0.00340499 (W 0.00308849) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.58028 ± 0.00349076 (W 0.0129266) | 24.7394 ± 0.113257 (W 0.062124) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.82787 ± 0.0389329 (W 0.0122737) | 10.0861 ± 0.0871561 (W 0.039539) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.06539 ± 0.00585087 (W 0.00584328) | 70.6131 ± 0.960765 (W 0.131191) | - | 🔵 colmat 13.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 7.92487 ± 0.0340578 (W 0.23807) | 12.5984 ± 3.06648 (W 0.0244325) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.159535 ± 0.000408207 (W 0.00114384) | 2.09312 ± 0.0055276 (W 0.0229528) | - | 🔵 colmat 13.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.255942 ± 0.00377299 (W 0.00116522) | 0.31665 ± 0.00332801 (W 0.00129599) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00258 ± 0 (W 1.41421e-05) | 0.00273 ± 5.7735e-06 (W 1.47377e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 1.48436e-05 (W 2.4984e-05) | 0.00235 ± 1e-05 (W 2.79285e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00846 ± 7.0406e-05 (W 5.93237e-05) | 0.019569 ± 0.00022942 (W 1.1371e-05) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00751 ± 2.0502e-05 (W 3.90922e-05) | 0.011369 ± 1.95021e-05 (W 3.03364e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017849 ± 7.64875e-05 (W 8.24397e-05) | 0.101457 ± 0.00010583 (W 0.000676003) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01642 ± 7.07602e-05 (W 8.1008e-05) | 0.020419 ± 5.2915e-05 (W 6.82591e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031789 ± 0.000298385 (W 7.82943e-05) | 0.180954 ± 0.000138132 (W 0.00102953) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033839 ± 1.73205e-05 (W 0.000100349) | 0.041799 ± 0.000142432 (W 0.000588858) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.163515 ± 0.000361732 (W 0.00127124) | 0.475836 ± 0.00196883 (W 0.00311766) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.169645 ± 0.00035609 (W 0.00115587) | 0.211493 ± 0.00471535 (W 0.00157828) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.02523 ± 0.00268088 (W 0.00347686) | 1.96133 ± 0.0100239 (W 0.00599016) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.01934 ± 0.0270764 (W 0.00977812) | 1.76486 ± 0.0226263 (W 0.00329614) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00456 ± 1.52753e-05 (W 3.11448e-05) | 0.00568 ± 1.52753e-05 (W 1.9084e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00633 ± 5.32948e-05 (W 4.59151e-05) | 0.00578 ± 0.000100167 (W 0.000135082) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014069 ± 6.11583e-05 (W 6.17195e-05) | 0.022809 ± 3.49333e-05 (W 0.00072128) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01926 ± 8.28674e-05 (W 7.46947e-05) | 0.017569 ± 6.03352e-05 (W 4.18127e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029679 ± 8.96679e-05 (W 7.05691e-05) | 0.051609 ± 7.75263e-05 (W 8.3823e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.046849 ± 7.9689e-05 (W 8.68464e-05) | 0.041669 ± 0.000972745 (W 0.00167227) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053839 ± 0.000204696 (W 0.000160079) | 0.117756 ± 0.00181248 (W 0.00162204) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072538 ± 0.000221157 (W 0.000143074) | 0.107207 ± 0.00178074 (W 0.00193615) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.260941 ± 0.00167237 (W 0.00127874) | 1.16271 ± 0.00229124 (W 0.0041212) | - | 🔵 colmat 4.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.350839 ± 0.00149556 (W 0.00151792) | 0.441206 ± 0.00101892 (W 0.00151309) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.82104 ± 0.000975906 (W 0.0021981) | 9.18423 ± 0.0520219 (W 0.0251789) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.95949 ± 0.0176331 (W 0.00261009) | 4.42209 ± 0.0590405 (W 0.00394433) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00353 ± 3.78594e-05 (W 4.25229e-05) | 0.00397 ± 6.08276e-06 (W 3.19092e-05) | 0.00473 ± 3.51188e-05 (W 5.61534e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0045 ± 0.000164652 (W 4.65854e-05) | 0.00492 ± 2.95014e-05 (W 3.34395e-05) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013089 ± 4.57202e-05 (W 9.79862e-05) | 0.01421 ± 0.000130641 (W 0.000110622) | 0.018649 ± 7.0946e-05 (W 5.93068e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01514 ± 5.7735e-06 (W 7.45875e-05) | 0.016539 ± 0.000119081 (W 9.87335e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02913 ± 0.000120666 (W 0.00012159) | 0.031169 ± 6.1101e-05 (W 0.000227266) | 0.040758 ± 0.000170823 (W 0.000950238) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037709 ± 0.000880019 (W 0.00165127) | 0.040019 ± 0.000147208 (W 0.00018428) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.054708 ± 0.00034075 (W 0.000911745) | 0.059729 ± 0.000136591 (W 0.00023952) | 0.078697 ± 0.000216796 (W 0.000164928) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.084777 ± 0.00036074 (W 0.0011806) | 0.092867 ± 0.000215019 (W 0.000664541) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.281351 ± 0.00126823 (W 0.0012104) | 0.364649 ± 0.000492951 (W 0.00148887) | 0.392048 ± 0.000623712 (W 0.00143907) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.466515 ± 0.00102474 (W 0.00160517) | 0.531783 ± 0.000147986 (W 0.00316921) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.66799 ± 0.00293253 (W 0.0025314) | 2.56746 ± 0.00530024 (W 0.00411197) | 2.25381 ± 0.00228316 (W 0.00215964) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 2.45667 ± 0.0076834 (W 0.0045634) | 3.30074 ± 0.00654184 (W 0.00476759) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.122736 ± 0.00029 (W 0.000520404) | 0.217373 ± 0.00034253 (W 0.00157175) | 0.123146 ± 0.000675747 (W 0.000934222) | 🔵 colmat 1.77× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129906 ± 0.00108281 (W 0.00117595) | 0.225083 ± 0.000386963 (W 0.0010685) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.46943 ± 0.0153793 (W 0.00970513) | 5.82623 ± 0.0138604 (W 0.00691548) | 4.79037 ± 0.0131312 (W 0.00801061) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.52478 ± 0.004337 (W 0.00559793) | 5.93443 ± 0.00190402 (W 0.00776587) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.64189 ± 0.00351477 (W 0.00285068) | 7.22847 ± 0.0162321 (W 0.0116791) | 9.33563 ± 0.013027 (W 0.0127379) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.77523 ± 0.0173456 (W 0.0119132) | 6.27282 ± 0.00118964 (W 0.0098651) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.179285 ± 0.00174452 (W 0.00136628) | 0.171135 ± 0.000355293 (W 0.00157728) | 0.397778 ± 0.00160812 (W 0.00126933) | · | 🔵 colmat 2.22× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.188184 ± 0.000768397 (W 0.00138623) | 0.177924 ± 0.00076193 (W 0.0012775) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 1.52753e-05 (W 1.02567e-05) | 0.0019 ± 1e-05 (W 1.14018e-05) | 0.00184 ± 1.1547e-05 (W 2.16795e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00211 ± 2e-05 (W 2.38747e-05) | 0.00236 ± 1e-05 (W 2.38747e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00613 ± 3e-05 (W 2.56944e-05) | 0.010159 ± 0.00181566 (W 1.90053e-05) | 0.00778 ± 4.72582e-05 (W 5.52377e-05) | 🔵 colmat 1.66× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00736 ± 2.51661e-05 (W 3.39441e-05) | 0.01146 ± 1.1547e-05 (W 2.78801e-05) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.013779 ± 6.68356e-05 (W 2.92267e-05) | 0.01787 ± 0.000147604 (W 3.68008e-05) | 0.017579 ± 0.000136137 (W 6.13376e-05) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.015989 ± 4.39356e-05 (W 4.73529e-05) | 0.02041 ± 0.000138601 (W 4.40375e-05) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.026109 ± 3.05505e-05 (W 5.64199e-05) | 0.033459 ± 0.000105548 (W 4.10512e-05) | 0.033239 ± 0.000107858 (W 7.76531e-05) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.029629 ± 4.64794e-05 (W 5.68331e-05) | 0.038349 ± 3.09892e-05 (W 0.000111504) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.136566 ± 0.000370203 (W 0.00139167) | 0.144976 ± 0.000852608 (W 0.00114354) | 0.175084 ± 0.000321455 (W 0.00105723) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.146375 ± 0.000477001 (W 0.00102276) | 0.166565 ± 0.000525097 (W 0.000938525) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.95383 ± 0.00250901 (W 0.0100582) | 0.878043 ± 0.0113412 (W 0.00114373) | 1.13725 ± 0.00277254 (W 0.00262912) | 🔴 colmat 1.09× slower than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.930091 ± 0.00249538 (W 0.00148065) | 0.981669 ± 0.00211654 (W 0.000955845) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00411 ± 2.51661e-05 (W 1.3274e-05) | 0.004199 ± 2.52389e-05 (W 4.06841e-05) | 0.00484 ± 3.25115e-05 (W 3.78153e-05) | · | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00511 ± 1.0504e-05 (W 3.2912e-05) | 0.00539 ± 2.08167e-05 (W 3.0971e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01326 ± 3.21455e-05 (W 5.92647e-05) | 0.01426 ± 8.83195e-05 (W 5.58775e-05) | 0.018129 ± 0.000212062 (W 9.55264e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01541 ± 4.78226e-05 (W 3.74593e-05) | 0.016439 ± 0.00015972 (W 5.73088e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029239 ± 0.000144212 (W 6.42651e-05) | 0.031339 ± 0.000306431 (W 0.000117558) | 0.040889 ± 0.000139715 (W 0.000124945) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.038579 ± 0.00151309 (W 0.00165168) | 0.040099 ± 0.000705148 (W 0.000282498) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053728 ± 0.000175586 (W 0.000876244) | 0.057018 ± 0.000361156 (W 0.000103702) | 0.077537 ± 0.0006305 (W 0.00013526) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057718 ± 0.000357258 (W 9.48483e-05) | 0.089787 ± 0.000219317 (W 0.000714472) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.272631 ± 0.00131429 (W 0.00149941) | 0.31176 ± 0.000491359 (W 0.00145698) | 0.383387 ± 0.001105 (W 0.00142836) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.293501 ± 0.000622682 (W 0.00157517) | 0.345079 ± 0.000749013 (W 0.00160537) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.66818 ± 0.0231071 (W 0.00119715) | 2.3528 ± 0.0040869 (W 0.00378441) | 2.21235 ± 0.00835823 (W 0.00326653) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.70479 ± 0.00551053 (W 0.00117316) | 2.38867 ± 0.00641137 (W 0.00494259) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00928 ± 5.2915e-05 (W 5.19355e-05) | 0.00733 ± 1.1547e-05 (W 2.26539e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01093 ± 4.04145e-05 (W 9.03233e-05) | 0.00788 ± 8.66025e-05 (W 2.88998e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033239 ± 0.000133167 (W 0.000133803) | 0.033249 ± 0.000204042 (W 0.000131263) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039419 ± 0.000525443 (W 0.000218349) | 0.032229 ± 9.50438e-05 (W 0.000663121) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.076627 ± 0.000260116 (W 0.000135983) | 0.080347 ± 0.000302875 (W 0.000925207) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.127316 ± 0.00147127 (W 0.00104376) | 0.109576 ± 0.000354824 (W 0.00116803) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.144115 ± 0.000207445 (W 0.00100078) | 0.362339 ± 0.00202619 (W 0.00305882) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.249952 ± 0.00119098 (W 0.00173305) | 0.251883 ± 0.00182344 (W 0.00211138) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.840862 ± 0.00818851 (W 0.0013613) | 3.31477 ± 0.0155991 (W 0.00992569) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.30209 ± 0.00609232 (W 0.00666377) | 1.58479 ± 0.0435757 (W 0.00256211) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 5.37832 ± 0.00618682 (W 0.00368589) | 17.2719 ± 0.0455485 (W 0.0288748) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.9694 ± 0.030404 (W 0.00548081) | 9.00085 ± 0.00567258 (W 0.00802392) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.443116 ± 0.0054522 (W 0.00125764) | 0.941543 ± 0.0706086 (W 0.00988192) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.484576 ± 0.00327191 (W 0.00164895) | 0.561612 ± 0.0053273 (W 0.00156951) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 17.8531 ± 0.0354241 (W 0.0200071) | 50.4921 ± 0.0473579 (W 0.0813446) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.9176 ± 0.162707 (W 0.138943) | 26.3642 ± 0.342174 (W 0.0636714) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.4139 ± 1.08422 (W 0.0195604) | 120.499 ± 67.6356 (W 0.324705) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 21.1319 ± 0.082573 (W 0.148132) | 51.0231 ± 57.5297 (W 0.103087) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.450586 ± 0.00152267 (W 0.00143896) | 2.38871 ± 0.00913688 (W 0.00708735) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.543993 ± 0.00117529 (W 0.00447198) | 0.574182 ± 0.021593 (W 0.00101392) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.003879 ± 5.50757e-06 (W 2.29826e-05) | 0.00687 ± 2.64575e-05 (W 1.31985e-05) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00338 ± 3.25115e-05 (W 2.59461e-05) | 0.00348 ± 1e-05 (W 3.04959e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0181 ± 4.50925e-05 (W 0.000113469) | 0.050319 ± 9.06661e-05 (W 0.000122239) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01722 ± 6.05007e-05 (W 4.11862e-05) | 0.02039 ± 7.83603e-05 (W 6.92481e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.044638 ± 0.000228408 (W 0.000146633) | 0.267662 ± 0.000259571 (W 0.000922171) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043679 ± 5.08626e-05 (W 0.000107081) | 0.047499 ± 6.78994e-05 (W 0.000674822) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.089147 ± 0.000233425 (W 0.000270609) | 0.487404 ± 0.000845346 (W 0.00108211) | - | 🔵 colmat 5.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092607 ± 0.000255147 (W 0.00074942) | 0.101367 ± 0.000288444 (W 0.000903852) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.517474 ± 0.000690386 (W 0.0023098) | 1.31571 ± 0.00597051 (W 0.00302075) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.512234 ± 0.00134354 (W 0.00156548) | 0.62465 ± 0.0087323 (W 0.0024681) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 3.12642 ± 0.0175849 (W 0.00212338) | 4.61448 ± 0.00828576 (W 0.0047707) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.25212 ± 0.00410823 (W 0.00677271) | 3.80731 ± 0.0257342 (W 0.00443883) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00932 ± 6.1101e-05 (W 3.35887e-05) | 0.00801 ± 4.46132e-05 (W 4.63605e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01213 ± 1e-05 (W 6.23883e-05) | 0.0087 ± 4.7648e-05 (W 6.1296e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032129 ± 0.000110151 (W 5.35724e-05) | 0.034339 ± 0.000134128 (W 9.95992e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.041039 ± 1.12694e-05 (W 8.05245e-05) | 0.033429 ± 4.58258e-05 (W 0.000124016) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.073278 ± 0.000256801 (W 0.000793523) | 0.083797 ± 0.000420381 (W 0.000990504) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.094287 ± 0.000116762 (W 8.01873e-05) | 0.110827 ± 0.000654561 (W 0.001777) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.135966 ± 6.245e-05 (W 0.000920824) | 0.254822 ± 0.00131367 (W 0.00200157) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.182714 ± 0.00139151 (W 0.0010623) | 0.246712 ± 0.000302804 (W 0.00185278) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.802076 ± 0.0022319 (W 0.00176987) | 2.49996 ± 0.0218124 (W 0.00413639) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.97897 ± 0.000620989 (W 0.00118631) | 1.13841 ± 0.0138755 (W 0.00267544) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.13215 ± 0.0147067 (W 0.00463498) | 13.1353 ± 0.112215 (W 0.0172118) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.05382 ± 0.0891875 (W 0.020657) | 7.38532 ± 0.0118009 (W 0.00375336) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.008319 ± 5.00033e-05 (W 0.000119291) | 0.00681 ± 1.95021e-05 (W 2.31344e-05) | 0.00672 ± 2.58908e-05 (W 9.08086e-05) | 🔴 colmat 1.22× slower than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009649 ± 0.000155725 (W 4.95106e-05) | 0.00798 ± 2.08167e-05 (W 7.50347e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030389 ± 0.000133167 (W 0.000107703) | 0.027939 ± 0.0001155 (W 3.4703e-05) | 0.029879 ± 7.0946e-05 (W 9.41807e-05) | 🔴 colmat 1.09× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034219 ± 0.000184481 (W 0.00016288) | 0.030999 ± 0.000128103 (W 6.38295e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.073368 ± 0.000316829 (W 0.00012777) | 0.070018 ± 7.37111e-05 (W 0.000114804) | 0.077258 ± 8.96679e-05 (W 0.000833681) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.116846 ± 0.000692655 (W 0.00100917) | 0.107217 ± 0.000354448 (W 0.00130635) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140916 ± 0.000173379 (W 0.000339301) | 0.145865 ± 0.000219317 (W 0.000899214) | 0.159005 ± 0.000412747 (W 0.00115943) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.231602 ± 0.00137358 (W 0.00204284) | 0.225693 ± 0.000385781 (W 0.00129369) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.819114 ± 0.00129857 (W 0.000951239) | 0.925602 ± 0.00322893 (W 0.0016105) | 0.989559 ± 0.00143314 (W 0.000815879) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 1.20965 ± 0.00532893 (W 0.000915669) | 1.31249 ± 0.00499131 (W 0.00150548) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.1787 ± 0.0113262 (W 0.00441547) | 5.57925 ± 0.0691159 (W 0.00749538) | 6.46565 ± 0.00541102 (W 0.00475517) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 6.61502 ± 0.0091455 (W 0.00626019) | 7.13971 ± 0.0834399 (W 0.00598352) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.381258 ± 0.00383451 (W 0.00232028) | 0.467677 ± 0.00486418 (W 0.00202079) | 0.379879 ± 0.0022853 (W 0.00171951) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.397219 ± 0.00503068 (W 0.0013337) | 0.482824 ± 0.00241758 (W 0.00164387) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.5433 ± 0.0900339 (W 0.0185717) | 16.6391 ± 0.170164 (W 0.0137783) | 17.6168 ± 0.0458898 (W 0.0144555) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.7148 ± 0.0634174 (W 0.00830476) | 17.0232 ± 0.105975 (W 0.0287298) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 17.0879 ± 0.0513243 (W 0.0185138) | 18.0358 ± 0.0482731 (W 0.023981) | 23.8623 ± 0.0166988 (W 0.0168142) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.4899 ± 0.074901 (W 0.0316993) | 16.9917 ± 0.287468 (W 0.0140748) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.449886 ± 0.000885794 (W 0.00137262) | 0.442736 ± 0.000905226 (W 0.00161843) | 0.62511 ± 0.00135286 (W 0.00146061) | · | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.472395 ± 0.00185071 (W 0.00188624) | 0.464305 ± 0.000851136 (W 0.00174624) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00289 ± 2.08167e-05 (W 1.09545e-05) | 0.00307 ± 1.52753e-05 (W 1.94936e-05) | 0.00318 ± 1.52753e-05 (W 2.91582e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00343 ± 3e-05 (W 2.60768e-05) | 0.00349 ± 6.9282e-05 (W 4.81165e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01509 ± 4.68722e-05 (W 3.89872e-05) | 0.0186 ± 0.000185572 (W 3.98786e-05) | 0.014909 ± 8.55005e-05 (W 5.22044e-05) | 🔵 colmat 1.23× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01704 ± 3.00056e-05 (W 4.02405e-05) | 0.02002 ± 4.96689e-05 (W 4.5236e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038689 ± 8.62168e-05 (W 6.84266e-05) | 0.043028 ± 0.000179834 (W 6.13457e-05) | 0.038989 ± 0.000111355 (W 7.84551e-05) | 🔵 colmat 1.11× faster than `faer` | · |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043108 ± 4.41626e-05 (W 8.73516e-05) | 0.046828 ± 0.000184356 (W 8.06864e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077718 ± 0.000221209 (W 0.000708513) | 0.086127 ± 0.000181475 (W 0.000124412) | 0.082137 ± 0.000228108 (W 0.000373551) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084637 ± 0.000231085 (W 0.000167348) | 0.092627 ± 5.50757e-05 (W 0.000611408) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.458056 ± 0.0016218 (W 0.00174297) | 0.495355 ± 0.00294048 (W 0.00154189) | 0.553373 ± 0.00181991 (W 0.00102904) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.479525 ± 0.0010551 (W 0.00126934) | 0.524613 ± 0.000744634 (W 0.00144486) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.87794 ± 0.00916552 (W 0.00161051) | 2.92818 ± 0.00739228 (W 0.00137762) | 3.77426 ± 0.00285914 (W 0.00305672) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.11863 ± 0.0603801 (W 0.0222393) | 3.07858 ± 0.00790529 (W 0.00251196) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00899 ± 5.50757e-05 (W 3.10048e-05) | 0.00742 ± 4.12351e-05 (W 2.08135e-05) | 0.00764 ± 4.10731e-05 (W 4.9943e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01048 ± 8.73689e-05 (W 5.25386e-05) | 0.00858 ± 1.52753e-05 (W 3.60167e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032879 ± 2.64575e-05 (W 0.000117601) | 0.029129 ± 0.000119304 (W 6.34823e-05) | 0.032559 ± 0.000135769 (W 8.08084e-05) | 🔴 colmat 1.13× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.036019 ± 6.65833e-05 (W 0.000120125) | 0.032289 ± 5.2915e-05 (W 4.32435e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.075238 ± 0.000320364 (W 0.000246311) | 0.072738 ± 0.000231726 (W 6.59189e-05) | 0.082007 ± 0.000136137 (W 0.000697559) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.118826 ± 0.000339795 (W 0.00171005) | 0.108506 ± 0.00183892 (W 0.00179755) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.147175 ± 0.000517021 (W 0.000688982) | 0.143806 ± 0.00101893 (W 0.000692981) | 0.170895 ± 0.000403188 (W 0.00123162) | · | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.237933 ± 0.00215012 (W 0.00161999) | 0.223783 ± 0.00147555 (W 0.00148668) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.838483 ± 0.0066012 (W 0.00135713) | 0.884912 ± 0.00817306 (W 0.00185572) | 1.08701 ± 0.0179007 (W 0.00110418) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.896823 ± 0.00858906 (W 0.00177121) | 0.894053 ± 0.00222066 (W 0.00150237) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.21047 ± 0.00374676 (W 0.00281258) | 5.50022 ± 0.014725 (W 0.00259651) | 6.67573 ± 0.00750752 (W 0.00481407) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 5.54713 ± 0.0040154 (W 0.00382217) | 5.51829 ± 0.0212643 (W 0.0037589) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004179 ± 3.06649e-05 (W 2.73715e-05) | 0.00511 ± 2e-05 (W 3.21123e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005389 ± 4.00042e-05 (W 5.17223e-05) | 0.00457 ± 6.9282e-05 (W 4.01273e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01315 ± 5.00033e-05 (W 5.66154e-05) | 0.021709 ± 1.21244e-05 (W 0.000119496) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01724 ± 3.15753e-05 (W 9.00072e-05) | 0.01467 ± 0.00019713 (W 4.23828e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027329 ± 9.01684e-05 (W 0.000101637) | 0.050619 ± 0.00036111 (W 0.000132251) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036969 ± 0.000219317 (W 0.000209762) | 0.030659 ± 7.37111e-05 (W 0.000209117) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.045109 ± 0.000225965 (W 5.21757e-05) | 0.096117 ± 0.000785048 (W 0.000731902) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.061398 ± 0.000619919 (W 0.00100176) | 0.055698 ± 6.65833e-05 (W 0.000223469) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192164 ± 0.00033126 (W 0.00174415) | 0.95208 ± 0.00497015 (W 0.00661039) | - | 🔵 colmat 4.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.346889 ± 0.000363501 (W 0.00139546) | 0.363609 ± 0.00264496 (W 0.00180854) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.981621 ± 0.00147675 (W 0.000699897) | 6.98964 ± 0.0250926 (W 0.0242746) | - | 🔵 colmat 7.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.7312 ± 0.00626364 (W 0.00275128) | 2.35576 ± 0.0518085 (W 0.00337432) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187774 ± 0.000856516 (W 0.00122362) | 0.512854 ± 0.000525071 (W 0.00145234) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.160355 ± 0.00233093 (W 0.00103546) | 0.189664 ± 0.00248784 (W 0.00581794) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.77113 ± 0.00570456 (W 0.00935235) | 17.1544 ± 0.0988868 (W 0.0372667) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.94827 ± 0.00660253 (W 0.0372587) | 5.82235 ± 0.0287304 (W 0.00778838) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.95106 ± 0.00841812 (W 0.0015336) | 42.6766 ± 1.76234 (W 0.0331743) | - | 🔵 colmat 14.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.93382 ± 0.0189195 (W 0.0642714) | 10.7763 ± 1.02932 (W 0.0968982) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.107037 ± 0.000388429 (W 0.000856986) | 2.05862 ± 0.0108409 (W 0.0117025) | - | 🔵 colmat 19.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.229572 ± 8.69502e-05 (W 0.000820255) | 0.287951 ± 0.00246999 (W 0.00251815) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0022 ± 5.85947e-05 (W 1.34164e-05) | 0.00268 ± 4.93288e-05 (W 8.3666e-06) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00175 ± 4.20357e-05 (W 2.4984e-05) | 0.0017 ± 5.7735e-06 (W 2.68328e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00919 ± 4.7648e-05 (W 1.94731e-05) | 0.01936 ± 4.58258e-05 (W 2.2832e-05) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00673 ± 0 (W 2.61381e-05) | 0.00677 ± 5.7735e-06 (W 2.51635e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016819 ± 5.2915e-05 (W 0.00017654) | 0.099507 ± 8.14453e-05 (W 0.000659732) | - | 🔵 colmat 5.92× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01336 ± 7.93725e-05 (W 4.91243e-05) | 0.01311 ± 3.59212e-05 (W 6.49561e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.028919 ± 0.00049813 (W 4.54973e-05) | 0.176265 ± 0.000103828 (W 0.000906307) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.023749 ± 2.62742e-05 (W 6.12389e-05) | 0.0235 ± 2.94449e-05 (W 5.36861e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.116307 ± 0.000791972 (W 0.00097352) | 0.407048 ± 0.000834686 (W 0.000971813) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.124226 ± 0.000315595 (W 0.00208095) | 0.124896 ± 0.000156312 (W 0.00113627) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.685218 ± 0.000949809 (W 0.00420289) | 1.21009 ± 0.00657634 (W 0.00623571) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.630461 ± 0.00610298 (W 0.00163764) | 0.759337 ± 0.00277238 (W 0.00146772) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00473 ± 1.57162e-05 (W 3.15785e-05) | 0.00563 ± 2e-05 (W 3.05647e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006419 ± 2.25167e-05 (W 1.84445e-05) | 0.00544 ± 5.03322e-05 (W 6.39234e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0128 ± 6.69104e-05 (W 3.81746e-05) | 0.022169 ± 0.00017407 (W 4.31891e-05) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01851 ± 3.45977e-05 (W 7.93429e-05) | 0.015189 ± 1.57162e-05 (W 9.13143e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025009 ± 5.55908e-05 (W 9.19957e-05) | 0.050599 ± 0.000562895 (W 9.36872e-05) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036509 ± 0.000198578 (W 0.000110757) | 0.030449 ± 3.60555e-05 (W 0.000874654) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040319 ± 0.000345591 (W 0.000127923) | 0.092907 ± 0.000687544 (W 0.000196413) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063238 ± 0.000315647 (W 0.000263761) | 0.056208 ± 0.0001605 (W 0.000121401) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.170025 ± 0.000469361 (W 0.000811878) | 0.522955 ± 0.00847894 (W 0.00692865) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.268581 ± 0.000742267 (W 0.00261894) | 0.288411 ± 0.00123964 (W 0.00260704) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.891872 ± 0.00459616 (W 0.000599308) | 5.17782 ± 0.0695706 (W 0.0132284) | - | 🔵 colmat 5.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.35454 ± 0.00304869 (W 0.00335828) | 1.9302 ± 0.0200979 (W 0.00239027) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00327 ± 1.58219e-05 (W 3.2912e-05) | 0.00362 ± 5.7735e-06 (W 2.38747e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00416 ± 5.95007e-05 (W 5.61249e-05) | 0.00442 ± 5.56776e-05 (W 2.19089e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011449 ± 1.95021e-05 (W 0.000121504) | 0.01209 ± 6.9282e-05 (W 0.000111934) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.012929 ± 9.15442e-05 (W 0.000178607) | 0.013819 ± 9.50438e-05 (W 0.000154888) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023789 ± 0.000153731 (W 0.000121323) | 0.025599 ± 0.000163707 (W 0.000132853) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026289 ± 5.85947e-05 (W 0.000174786) | 0.028759 ± 0.000116762 (W 0.0001423) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043668 ± 0.00056338 (W 0.000339055) | 0.046328 ± 0.000216634 (W 0.000325148) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.046329 ± 0.000128103 (W 0.000879958) | 0.051048 ± 0.000207775 (W 0.000153083) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.195154 ± 0.00120351 (W 0.000852736) | 0.205614 ± 0.00119855 (W 0.000784726) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279962 ± 0.00169259 (W 0.00191251) | 0.293411 ± 0.000240208 (W 0.00266352) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.04601 ± 0.00370465 (W 0.000987678) | 1.26698 ± 0.000366262 (W 0.00508868) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.4378 ± 0.0015181 (W 0.0028246) | 1.67383 ± 0.0144886 (W 0.00447919) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085737 ± 0.000431301 (W 0.00100107) | 0.147855 ± 0.00040917 (W 0.00150921) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.087527 ± 0.000252798 (W 0.00118141) | 0.152156 ± 0.000344684 (W 0.00150048) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.58335 ± 0.0513836 (W 0.0096022) | 3.49804 ± 0.0182485 (W 0.00852981) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.62879 ± 0.00348945 (W 0.00373393) | 3.55651 ± 0.013874 (W 0.00641988) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.7394 ± 0.0126971 (W 0.00483085) | 3.49348 ± 0.00507521 (W 0.00737838) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.76258 ± 0.0340107 (W 0.00434271) | 3.46375 ± 0.00572103 (W 0.00555502) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.153715 ± 0.000387857 (W 0.000951068) | 0.145796 ± 0.000597578 (W 0.000743636) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.157975 ± 0.000507642 (W 0.00126645) | 0.150196 ± 0.00101486 (W 0.00106806) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 5.7735e-06 (W 8.94427e-06) | 0.00129 ± 3.05505e-05 (W 8.94427e-06) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00171 ± 2e-05 (W 2.73861e-05) | 0.0017 ± 1.52753e-05 (W 2.19089e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00448 ± 0.00068187 (W 1.30843e-05) | 0.00562 ± 1.52753e-05 (W 1.24579e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00666 ± 3.78594e-05 (W 3.36333e-05) | 0.0066 ± 1.52753e-05 (W 2.19818e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01107 ± 5.50757e-05 (W 1.56621e-05) | 0.01081 ± 0.000788099 (W 3.67859e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01307 ± 5.7735e-06 (W 4.9963e-05) | 0.01257 ± 0.000820658 (W 6.23723e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.01977 ± 4.56107e-05 (W 2.16171e-05) | 0.019509 ± 0.000123423 (W 5.55725e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.0233 ± 2.46374e-05 (W 9.00233e-05) | 0.022739 ± 0.000130128 (W 0.000701106) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.088977 ± 5.19615e-05 (W 0.000120291) | 0.085747 ± 0.000454313 (W 0.000724814) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.100907 ± 0.000564122 (W 0.000166232) | 0.099877 ± 0.000494874 (W 0.00197437) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.484056 ± 0.000561949 (W 0.0017016) | 0.458336 ± 0.00432163 (W 0.00163955) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.523414 ± 0.00204216 (W 0.0023592) | 0.528344 ± 0.00270275 (W 0.00132061) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00403 ± 2.51661e-05 (W 3.41643e-05) | 0.00398 ± 1.48436e-05 (W 5.07169e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00507 ± 4e-05 (W 3.33047e-05) | 0.00488 ± 2.08167e-05 (W 4.71169e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012199 ± 4.53909e-05 (W 7.01591e-05) | 0.01243 ± 6.16468e-05 (W 4.95308e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01386 ± 5.7735e-06 (W 9.33451e-05) | 0.01405 ± 4.87545e-05 (W 5.41322e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024689 ± 0.000117189 (W 5.93734e-05) | 0.025529 ± 0.000109697 (W 5.85423e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026479 ± 0.000146289 (W 0.000113666) | 0.028569 ± 0.000144684 (W 6.94982e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042188 ± 0.0001155 (W 0.000113966) | 0.045089 ± 7e-05 (W 0.000154215) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045519 ± 0.000528214 (W 0.000164882) | 0.050409 ± 0.000291033 (W 0.000118094) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.191714 ± 0.000487562 (W 0.00118439) | 0.198454 ± 0.00120289 (W 0.000897636) | - | · | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.199294 ± 0.00247771 (W 0.00123056) | 0.216773 ± 0.000780833 (W 0.00162618) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.03012 ± 0.00152758 (W 0.00108567) | 1.19831 ± 0.00359405 (W 0.00286859) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.06544 ± 0.00177353 (W 0.00128509) | 1.28407 ± 0.00248531 (W 0.0022776) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00687 ± 3.17857e-05 (W 3.63621e-05) | 0.006549 ± 2.60832e-05 (W 5.92891e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008209 ± 4.0501e-05 (W 5.90017e-05) | 0.00629 ± 4.55741e-05 (W 9.9223e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.023789 ± 6.45523e-05 (W 9.52533e-05) | 0.028159 ± 0.000300721 (W 0.000106442) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028429 ± 0.000301464 (W 0.000139496) | 0.022469 ± 9.71253e-05 (W 0.000128651) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.052998 ± 4.04145e-05 (W 0.000131005) | 0.067358 ± 0.000405944 (W 0.000123386) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.069358 ± 0.000412189 (W 0.0014518) | 0.055489 ± 0.00131883 (W 0.00150131) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096307 ± 0.000194116 (W 0.00069647) | 0.186944 ± 0.00132405 (W 0.00116527) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.115916 ± 0.000223943 (W 0.000885829) | 0.135955 ± 0.00121621 (W 0.00218999) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.483585 ± 0.00122132 (W 0.00150358) | 1.74912 ± 0.00676498 (W 0.00421822) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.761616 ± 0.00422553 (W 0.00197924) | 0.767736 ± 0.00328762 (W 0.00179357) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 2.96888 ± 0.00505982 (W 0.00199616) | 14.3882 ± 0.0355237 (W 0.030453) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.13429 ± 0.00995226 (W 0.00528199) | 5.98793 ± 0.032872 (W 0.00480856) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.359919 ± 0.0015007 (W 0.00166698) | 0.602181 ± 0.00106297 (W 0.00250608) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.34103 ± 0.00025721 (W 0.00168467) | 0.34124 ± 0.0013327 (W 0.0117258) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 9.98158 ± 0.0464765 (W 0.0406753) | 26.3427 ± 0.0843715 (W 0.0302624) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.5506 ± 0.0208781 (W 0.0184694) | 12.9505 ± 0.0281226 (W 0.0181311) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.25266 ± 0.0414303 (W 0.0106322) | 76.1829 ± 2.62746 (W 0.117842) | - | 🔵 colmat 8.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 12.6573 ± 0.0342772 (W 0.0367785) | 17.7126 ± 27.2832 (W 0.200257) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.291231 ± 0.000180093 (W 0.00118976) | 2.3536 ± 0.00881886 (W 0.00726719) | - | 🔵 colmat 8.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.386968 ± 0.00207632 (W 0.00139238) | 0.441256 ± 0.00238726 (W 0.00211445) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008549 ± 3.05505e-05 (W 5.33404e-05) | 0.006 ± 1.52753e-05 (W 1.51063e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00802 ± 5.27289e-05 (W 2.28298e-05) | 0.00804 ± 1.52753e-05 (W 3.11641e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046998 ± 0.000147309 (W 0.000140365) | 0.046379 ± 6.50922e-05 (W 0.00072791) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044648 ± 9.84395e-05 (W 0.000129511) | 0.044609 ± 7.56329e-05 (W 0.000136442) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070677 ± 5.54106e-05 (W 0.000890858) | 0.294241 ± 0.000323471 (W 0.00118523) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067118 ± 3.05505e-05 (W 0.000142759) | 0.067688 ± 4.72582e-05 (W 0.000148492) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.127386 ± 0.000106927 (W 0.000547951) | 0.528564 ± 0.000901203 (W 0.000996693) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.124857 ± 0.000147208 (W 0.000399485) | 0.126436 ± 9.29157e-05 (W 0.0010683) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.478055 ± 0.00102549 (W 0.00167226) | 1.24268 ± 0.000987074 (W 0.00116619) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.444386 ± 0.00182665 (W 0.00206098) | 0.477676 ± 0.00393055 (W 0.00126758) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.22431 ± 0.0030776 (W 0.00302645) | 3.70041 ± 0.00275126 (W 0.00957692) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.12384 ± 0.00264011 (W 0.00895672) | 2.79541 ± 0.0168 (W 0.00413991) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00756 ± 2.88675e-05 (W 7.20923e-05) | 0.007229 ± 9.31504e-05 (W 2.73715e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009359 ± 6.50922e-05 (W 5.78299e-05) | 0.007189 ± 5.50757e-05 (W 0.000108813) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023449 ± 2.08167e-05 (W 7.67997e-05) | 0.028819 ± 0.000208167 (W 4.77493e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.029769 ± 4.72582e-05 (W 5.84808e-05) | 0.023629 ± 0.000104835 (W 9.06543e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051419 ± 4.14769e-05 (W 9.17622e-05) | 0.068038 ± 0.000467582 (W 3.96257e-05) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.070198 ± 7.63763e-05 (W 0.00151966) | 0.056958 ± 0.000512282 (W 0.000812657) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091757 ± 8.62168e-05 (W 0.000108376) | 0.140786 ± 0.00157579 (W 0.00218562) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.116586 ± 0.000502693 (W 8.4831e-05) | 0.136996 ± 0.000381104 (W 0.00180716) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.463336 ± 0.000473716 (W 0.00114505) | 1.31168 ± 0.00848395 (W 0.00591875) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.583512 ± 0.0022502 (W 0.00154091) | 0.588533 ± 0.00736427 (W 0.00239012) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.9452 ± 0.00486309 (W 0.00238871) | 9.97453 ± 0.0120758 (W 0.0145455) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.39851 ± 0.0292896 (W 0.00203805) | 5.11777 ± 0.0114197 (W 0.00321144) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0059 ± 2.64575e-05 (W 4.38178e-05) | 0.00529 ± 3.60555e-05 (W 2.20726e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007019 ± 2.62742e-05 (W 3.81864e-05) | 0.00614 ± 4.04145e-05 (W 4.17876e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02158 ± 0.000113006 (W 0.000139997) | 0.019449 ± 7e-05 (W 0.000103045) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02409 ± 6.26126e-05 (W 9.89758e-05) | 0.021569 ± 6.97161e-05 (W 0.000107342) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.048568 ± 0.00019173 (W 0.000154549) | 0.045699 ± 0.000150123 (W 0.00102876) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.058848 ± 0.00100393 (W 0.00115566) | 0.054058 ± 6.245e-05 (W 0.00135177) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.094107 ± 0.000595007 (W 0.000337668) | 0.087637 ± 0.000637579 (W 0.000839344) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099177 ± 0.000308599 (W 0.000701912) | 0.120656 ± 0.000760412 (W 0.00139066) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.493074 ± 0.000681733 (W 0.00160807) | 0.477335 ± 0.00148881 (W 0.00169635) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.685409 ± 0.00446371 (W 0.00214817) | 0.66441 ± 0.00293555 (W 0.00207686) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.00089 ± 0.00270974 (W 0.00346267) | 3.24575 ± 0.0026016 (W 0.00193464) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.7929 ± 0.00347502 (W 0.00589553) | 3.93864 ± 0.00892933 (W 0.00381307) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.257392 ± 0.00156873 (W 0.00104699) | 0.273132 ± 0.000459097 (W 0.00181334) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.270011 ± 0.000467665 (W 0.00132649) | 0.283001 ± 0.000375278 (W 0.00136183) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.4853 ± 0.0141938 (W 0.0102345) | 8.67518 ± 0.00672741 (W 0.00825034) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.63746 ± 0.0292408 (W 0.0137889) | 8.77148 ± 0.00981033 (W 0.0060327) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.82549 ± 0.0143498 (W 0.0176864) | 9.32816 ± 0.0148206 (W 0.00856696) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.96725 ± 0.0155735 (W 0.0114746) | 9.3169 ± 0.032927 (W 0.0287548) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.303201 ± 0.000928565 (W 0.00172514) | 0.293201 ± 0.00234718 (W 0.00122581) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.31486 ± 0.000852193 (W 0.0016641) | 0.301511 ± 0.00225923 (W 0.00112619) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00767 ± 0 (W 3.33647e-05) | 0.00767 ± 1.1547e-05 (W 1.43248e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00806 ± 1.1547e-05 (W 4.27703e-05) | 0.00802 ± 1.70392e-05 (W 2.47043e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043668 ± 7e-05 (W 7.08329e-05) | 0.043608 ± 3.82143e-05 (W 0.000129067) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044558 ± 5.91636e-05 (W 0.000126848) | 0.044568 ± 7.26659e-05 (W 9.97813e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064658 ± 6e-05 (W 0.000134796) | 0.065238 ± 0.000153948 (W 0.000110223) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066828 ± 0.000416213 (W 0.000832809) | 0.067728 ± 0.000106927 (W 0.00014758) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117276 ± 6.62596e-05 (W 0.000643163) | 0.117997 ± 9.64365e-05 (W 0.00015058) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120976 ± 0.000207052 (W 0.000655233) | 0.122706 ± 0.000216033 (W 0.00116243) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.401718 ± 0.000523259 (W 0.00145939) | 0.408518 ± 0.000621279 (W 0.00136461) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.415947 ± 0.000891983 (W 0.00140956) | 0.428986 ± 0.000772691 (W 0.00097604) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.88081 ± 0.00339755 (W 0.0015281) | 1.90534 ± 0.00112381 (W 0.0018962) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.93354 ± 0.0024166 (W 0.000968847) | 2.00085 ± 0.00289941 (W 0.00614486) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0067 ± 2e-05 (W 3.1372e-05) | 0.00585 ± 1.73205e-05 (W 2.75717e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.007859 ± 2.58908e-05 (W 7.26856e-05) | 0.0069 ± 1.1547e-05 (W 2.13588e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02269 ± 6.02246e-05 (W 6.49015e-05) | 0.020489 ± 7.5368e-05 (W 4.96216e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025109 ± 7.81025e-05 (W 8.53299e-05) | 0.022699 ± 0.00042981 (W 4.38543e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050229 ± 0.000256451 (W 7.4962e-05) | 0.046768 ± 0.000262298 (W 9.76181e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.060148 ± 0.00129469 (W 0.0016968) | 0.055359 ± 0.00030814 (W 0.00162776) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.093397 ± 0.000166433 (W 0.000656921) | 0.087057 ± 0.000475016 (W 0.000220792) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.098727 ± 0.000528141 (W 0.000715843) | 0.120737 ± 0.000618574 (W 0.00199757) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.484176 ± 0.00134914 (W 0.0013294) | 0.458817 ± 0.00109344 (W 0.00169646) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.509964 ± 0.00110632 (W 0.00112575) | 0.489876 ± 0.00160505 (W 0.00176895) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.97789 ± 0.0247433 (W 0.00910931) | 2.9624 ± 0.000878218 (W 0.00239014) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.03976 ± 0.00657134 (W 0.0024442) | 3.07674 ± 0.00405998 (W 0.00338285) | - | · | - | `*` one row has no measurement here |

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
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `eab1664171b787e4d261ab3f5bdc619951092dfdd58c785f96aea2e60a0465d5`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/upstream-faer --label evo2-small-openblas-j8579 --reps 5 --aa 3 --prime-ms 250 --threads 1 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T080327Z-evo2-small-openblas-j8579/`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2959193 kHz, mean 2973914.221 kHz, median 2973959.5 kHz; max 37.5 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4354 sample(s))
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T17:18:44.410557Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.77%, worst 1939.47% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 251 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 1.44%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00116 ± 0.000135277 (W 6.0663e-05) | 0.00499 ± 0.000280416 (W 0.000411686) | 0.0008 ± 1.1547e-05 (W 2.86356e-05) | 🔵 colmat 4.30× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-openblas` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00341 ± 0.000155885 (W 0.000220747) | 0.00683 ± 0.000276466 (W 0.000634628) | 0.005779 ± 2.28108e-05 (W 2.70222e-05) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00428 ± 2.08167e-05 (W 7.81614e-05) | 0.01125 ± 0.000569298 (W 0.000712875) | 0.01936 ± 0.000100167 (W 7.47951e-05) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 4.52× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0068 ± 6.1101e-05 (W 9.57194e-05) | 0.015279 ± 0.000549154 (W 0.000377214) | 0.01211 ± 4.16333e-05 (W 8.87654e-05) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01566 ± 0.000234592 (W 0.000234355) | 0.021839 ± 0.000608712 (W 0.000395029) | 0.030069 ± 0.000253246 (W 0.0003176) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030439 ± 0.000486179 (W 0.000284658) | 0.349509 ± 0.00307685 (W 0.00500776) | 0.048739 ± 0.000443915 (W 0.000400022) | 🔵 colmat 11.48× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.088707 ± 0.000327522 (W 0.000161338) | 0.488995 ± 0.00135803 (W 0.00612671) | 0.128686 ± 0.000270986 (W 0.0012305) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.483305 ± 0.00104747 (W 0.00515919) | 0.792875 ± 0.579047 (W 0.0176195) | 0.285691 ± 0.159945 (W 0.000696728) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.18765 ± 0.00828567 (W 0.00763411) | 1.94288 ± 0.080056 (W 0.114226) | 0.823634 ± 0.0031821 (W 0.0968001) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037789 ± 0.000146936 (W 0.00101206) | 0.207494 ± 0.00229333 (W 0.00337134) | 0.126017 ± 0.000827007 (W 0.000526232) | 🔵 colmat 5.49× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.070788 ± 0.000359073 (W 0.000925378) | 0.151125 ± 0.00112817 (W 0.00230396) | 0.075407 ± 0.000344515 (W 0.00106323) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.037809 ± 0.000378197 (W 0.00153675) | 0.158995 ± 0.00187163 (W 0.0144606) | 0.056509 ± 0.00010065 (W 0.000219932) | 🔵 colmat 4.21× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035179 ± 0.001909 (W 0.000354471) | 0.047739 ± 0.0121821 (W 0.00223181) | 0.070308 ± 0.00115235 (W 0.000946499) | · | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00107 ± 4.3589e-05 (W 5.06952e-05) | 0.005039 ± 0.000162687 (W 0.000695283) | 0.00078 ± 5.7735e-06 (W 2.86356e-05) | 🔵 colmat 4.71× faster than `faer` | 🔴 colmat 1.37× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00339 ± 8.88819e-05 (W 0.000100499) | 0.00631 ± 0.00023516 (W 0.000527216) | 0.00574 ± 3.05505e-05 (W 3.12922e-05) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00445 ± 0.000147309 (W 8.01873e-05) | 0.0116 ± 0.00060781 (W 0.000723997) | 0.019179 ± 9.80833e-05 (W 0.00060466) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 4.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00648 ± 0.000100167 (W 0.000147473) | 0.01478 ± 1.57162e-05 (W 0.000401927) | 0.012079 ± 3.10966e-05 (W 7.05642e-05) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01451 ± 0.000177858 (W 0.000286863) | 0.021399 ± 0.000110151 (W 0.000349364) | 0.029839 ± 0.000104083 (W 0.000722793) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030499 ± 0.000325115 (W 0.000140606) | 0.351969 ± 0.00688961 (W 0.00814654) | 0.048308 ± 0.000180093 (W 0.000472941) | 🔵 colmat 11.54× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.086107 ± 0.00225666 (W 0.000328479) | 0.488175 ± 0.000837351 (W 0.00491413) | 0.128836 ± 0.000712671 (W 0.00188792) | 🔵 colmat 5.67× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.486324 ± 0.00192997 (W 0.0107359) | 0.792215 ± 0.0173716 (W 0.032491) | 0.285451 ± 0.000901684 (W 0.00170149) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.70× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.1877 ± 0.00699142 (W 0.00685349) | 1.92992 ± 0.00296136 (W 0.0630584) | 0.821124 ± 0.00444217 (W 0.00418348) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028719 ± 0.000195533 (W 0.000205913) | 0.079938 ± 0.00348248 (W 0.00293075) | 0.063049 ± 0.000359653 (W 0.0012424) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.073617 ± 0.00107355 (W 0.00147896) | 0.194514 ± 0.00111724 (W 0.00716685) | 0.118397 ± 0.116338 (W 0.0029093) | 🔵 colmat 2.64× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.034639 ± 0.000205183 (W 0.000610737) | 0.049008 ± 0.000335962 (W 0.00125542) | 0.070387 ± 0.000767807 (W 0.00146648) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037809 ± 7.57188e-05 (W 0.00349432) | 0.159895 ± 0.0014163 (W 0.00425947) | 0.056708 ± 0.000546407 (W 0.000882581) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0031 ± 5.03322e-05 (W 0.000137004) | 0.00326 ± 2.3094e-05 (W 3.20187e-05) | 0.00455 ± 5.7735e-06 (W 2.34776e-05) | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.47× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.004539 ± 8.87149e-05 (W 0.000101569) | 0.01224 ± 0.000524691 (W 0.000650655) | 0.01039 ± 5.1316e-05 (W 7.86524e-05) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008539 ± 0.0001555 (W 0.000156704) | 0.017639 ± 0.000304746 (W 0.000507067) | 0.02226 ± 3.9879e-05 (W 0.000143716) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016009 ± 5.00033e-05 (W 0.000175594) | 0.02199 ± 0.000315357 (W 0.000534073) | 0.036849 ± 0.00013 (W 0.000134396) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044389 ± 1.73205e-05 (W 0.000156094) | 0.058338 ± 0.000701712 (W 0.000929051) | 0.072358 ± 0.000365011 (W 0.0003569) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.100507 ± 0.00189318 (W 0.000265238) | 0.394258 ± 0.00776283 (W 0.035686) | 0.152065 ± 0.000966592 (W 0.00138422) | 🔵 colmat 3.92× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.566742 ± 0.00100894 (W 0.0044929) | 0.912061 ± 0.0288418 (W 0.0366588) | 0.457406 ± 0.00126895 (W 0.00264744) | 🔵 colmat 1.61× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.08577 ± 0.00306464 (W 0.00359078) | 1.28279 ± 0.10597 (W 0.138081) | 1.0492 ± 0.00375631 (W 0.00268085) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.15375 ± 0.0392824 (W 0.0374849) | 3.16045 ± 0.0522455 (W 0.141605) | 3.32065 ± 0.00850201 (W 0.0146078) | · | 🔵 colmat 1.05× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.112077 ± 0.00067566 (W 0.000578614) | 0.312651 ± 0.00400762 (W 0.00500217) | 0.374449 ± 0.00234508 (W 0.00207555) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 3.34× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.137516 ± 0.000374032 (W 0.00199954) | 0.270492 ± 0.00267375 (W 0.00217341) | 0.275251 ± 0.0150063 (W 0.0109225) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097927 ± 0.000414045 (W 0.00032691) | 0.263172 ± 0.00901348 (W 0.0138529) | 0.177294 ± 0.000156781 (W 0.00115623) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099547 ± 0.000753678 (W 0.000814703) | 0.115707 ± 0.00100234 (W 0.00211532) | 0.198104 ± 0.00142442 (W 0.0032169) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00318 ± 5.2915e-05 (W 9.31128e-05) | 0.00324 ± 2.3094e-05 (W 3.49285e-05) | 0.00455 ± 2e-05 (W 1.92354e-05) | · | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00461 ± 0.000115326 (W 8.13585e-05) | 0.012659 ± 0.000351611 (W 0.000428412) | 0.010399 ± 3.55949e-05 (W 8.84438e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00844 ± 0.000196927 (W 0.000836162) | 0.018039 ± 0.000471265 (W 0.000482686) | 0.02227 ± 9.50438e-06 (W 0.000192404) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01574 ± 0.000149132 (W 0.000166401) | 0.022189 ± 0.000200333 (W 0.00032914) | 0.036809 ± 0.000302379 (W 0.000189903) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042758 ± 0.00076264 (W 0.000309566) | 0.058268 ± 0.0577082 (W 0.000709627) | 0.072397 ± 0.000387604 (W 0.000489528) | · | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.098917 ± 0.00037581 (W 0.0002751) | 0.400707 ± 0.00392416 (W 0.0160029) | 0.152555 ± 0.000400042 (W 0.000865361) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.568292 ± 0.00261685 (W 0.0056964) | 0.936751 ± 0.000642106 (W 0.00574421) | 0.458216 ± 0.0013795 (W 0.00315726) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.08709 ± 0.00472608 (W 0.00434095) | 1.14732 ± 0.0893564 (W 0.217076) | 1.05027 ± 0.000490541 (W 0.00295162) | · | · | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.17873 ± 0.00527172 (W 0.0469663) | 3.1394 ± 0.0216014 (W 0.0446163) | 3.32115 ± 0.00432469 (W 0.00563846) | · | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102577 ± 0.00111651 (W 0.000952901) | 1.98482 ± 0.0562418 (W 0.129237) | 0.186614 ± 0.000792212 (W 0.00215787) | 🔵 colmat 19.35× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.154295 ± 0.00325571 (W 0.00240688) | 0.33986 ± 0.00703569 (W 0.0134242) | 0.335939 ± 0.0192327 (W 0.00987429) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099397 ± 0.000168622 (W 0.0011907) | 0.118607 ± 0.00135113 (W 0.00163909) | 0.201833 ± 0.00494256 (W 0.00611507) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098247 ± 0.000320364 (W 0.000348855) | 0.261091 ± 0.00307067 (W 0.00681803) | 0.177465 ± 0.000220061 (W 0.00121978) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1e-05 (W 4.38178e-05) | 0.00527 ± 5.72742e-05 (W 0.000263636) | 0.00045 ± 1e-05 (W 2.16795e-05) | 🔵 colmat 8.50× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00338 ± 4.04145e-05 (W 9.25159e-05) | 0.00541 ± 0.000181475 (W 0.000579575) | 0.00289 ± 5.7735e-06 (W 2.96648e-05) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00406 ± 5.85947e-05 (W 0.000133706) | 0.00714 ± 0.000242962 (W 0.000624087) | 0.00958 ± 4.6188e-05 (W 0.000653825) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00486 ± 0.000134288 (W 0.000157892) | 0.01021 ± 0.00020618 (W 0.000461863) | 0.00651 ± 6.4291e-05 (W 0.000166764) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00887 ± 3.84318e-05 (W 0.000164964) | 0.019969 ± 0.000208806 (W 0.000566527) | 0.017519 ± 0.000262107 (W 0.000498802) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01774 ± 8.59089e-05 (W 0.00025788) | 0.395747 ± 0.00550939 (W 0.00659802) | 0.026739 ± 0.00023029 (W 0.000180499) | 🔵 colmat 22.31× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045049 ± 0.0002295 (W 0.000278601) | 0.64014 ± 0.00321178 (W 0.00524484) | 0.061869 ± 0.000105406 (W 0.000282981) | 🔵 colmat 14.21× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104857 ± 0.0015789 (W 0.000458073) | 0.777786 ± 0.0165557 (W 0.0510122) | 0.132596 ± 0.0006812 (W 0.00154865) | 🔵 colmat 7.42× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.674489 ± 0.00293673 (W 0.0035248) | 1.15098 ± 0.00240454 (W 0.011368) | 0.375609 ± 0.00151003 (W 0.00134605) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031439 ± 0.000305123 (W 0.000391036) | 0.196303 ± 0.00178278 (W 0.00377382) | 0.064198 ± 0.00015885 (W 0.000894902) | 🔵 colmat 6.24× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.052958 ± 8.3865e-05 (W 0.000299449) | 0.084537 ± 0.00126075 (W 0.00239256) | 0.055079 ± 0.00023063 (W 0.000747449) | 🔵 colmat 1.60× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.018229 ± 0.000279429 (W 0.000403557) | 0.083467 ± 0.00139634 (W 0.00182884) | 0.0304 ± 0.000191338 (W 0.000273624) | 🔵 colmat 4.58× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.022909 ± 0.000195577 (W 0.000348554) | 0.026379 ± 0.00144893 (W 0.000751586) | 0.052978 ± 0.000118323 (W 0.00154726) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 2.31× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 3.83406e-05) | 0.00501 ± 0.000111072 (W 0.000429645) | 0.00046 ± 1.1547e-05 (W 1.67332e-05) | 🔵 colmat 8.08× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00337 ± 0.000111505 (W 0.00010229) | 0.00522 ± 0.000155349 (W 0.000262063) | 0.002889 ± 1.12694e-05 (W 2.4984e-05) | 🔵 colmat 1.55× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00397 ± 7.37111e-05 (W 0.000115239) | 0.00661 ± 0.00031241 (W 0.000396497) | 0.009549 ± 1.00167e-05 (W 3.68144e-05) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00499 ± 0.000163707 (W 0.000137088) | 0.01064 ± 0.000565597 (W 0.000664587) | 0.006629 ± 8.68927e-05 (W 0.000151261) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00871 ± 0.000100167 (W 0.000119433) | 0.01944 ± 0.000476393 (W 0.000346778) | 0.016979 ± 0.000800317 (W 0.000826724) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016799 ± 0.000536796 (W 0.000416754) | 0.390608 ± 0.00505555 (W 0.00731965) | 0.027049 ± 0.000633588 (W 0.000438714) | 🔵 colmat 23.25× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045189 ± 0.000581877 (W 0.000356232) | 0.64556 ± 0.00425366 (W 0.0220318) | 0.062318 ± 0.00051264 (W 0.00101781) | 🔵 colmat 14.29× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104356 ± 0.000221654 (W 0.000367051) | 0.795646 ± 0.00617483 (W 0.125403) | 0.133866 ± 0.000649985 (W 0.00111355) | 🔵 colmat 7.62× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.674136 ± 0.000976506 (W 0.00598754) | 1.1513 ± 0.00655904 (W 0.00389567) | 0.375488 ± 0.000750593 (W 0.00290592) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026599 ± 0.000185203 (W 0.000220073) | 0.492205 ± 0.00183994 (W 0.0374963) | 0.033409 ± 0.000240624 (W 0.000571988) | 🔵 colmat 18.50× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.051759 ± 0.00040928 (W 0.00054048) | 0.069198 ± 0.00121762 (W 0.0048608) | 0.097797 ± 0.00940211 (W 0.0127635) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.02286 ± 9.78621e-05 (W 0.000210236) | 0.025949 ± 0.000431868 (W 0.000756827) | 0.053758 ± 0.00141407 (W 0.00179176) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018229 ± 9.60902e-05 (W 0.000540959) | 0.083237 ± 0.000763566 (W 0.00195148) | 0.030379 ± 0.000272274 (W 0.000995173) | 🔵 colmat 4.57× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00312 ± 8.14453e-05 (W 0.000288526) | 0.00514 ± 0.000488501 (W 0.00062215) | 0.00224 ± 5.7735e-06 (W 2.94958e-05) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.39× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0039 ± 8.5049e-05 (W 0.000110201) | 0.00994 ± 5.2915e-05 (W 0.000363999) | 0.00501 ± 7.2111e-05 (W 3.92963e-05) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005449 ± 5.63057e-05 (W 0.000143771) | 0.016689 ± 0.00110068 (W 0.000750829) | 0.010259 ± 8.90524e-05 (W 9.63182e-05) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01004 ± 0.112268 (W 0.000272865) | 0.021659 ± 0.000156205 (W 0.000365939) | 0.016789 ± 4.07063e-05 (W 6.49561e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02382 ± 0.000259095 (W 0.000220198) | 0.030839 ± 0.000418688 (W 0.00059466) | 0.036369 ± 0.000255454 (W 0.0010482) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051418 ± 0.000591523 (W 0.000404512) | 0.352869 ± 0.00140847 (W 0.00502816) | 0.065688 ± 0.0003305 (W 0.000477653) | 🔵 colmat 6.86× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.160785 ± 0.000571621 (W 0.00109398) | 0.552741 ± 0.00302222 (W 0.00247519) | 0.193704 ± 0.00146404 (W 0.00125163) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669749 ± 0.00175745 (W 0.0057311) | 0.96651 ± 0.00481569 (W 0.046402) | 0.488195 ± 0.00264567 (W 0.00173547) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.37× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.86175 ± 0.0138127 (W 0.0802684) | 2.50293 ± 0.0142737 (W 0.0609401) | 1.35913 ± 0.000909049 (W 0.00370426) | 🔵 colmat 1.34× faster than `faer` | 🔴 colmat 1.37× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064198 ± 0.00032078 (W 0.000283637) | 0.306401 ± 0.00277076 (W 0.00426521) | 0.161335 ± 0.000752219 (W 0.00202613) | 🔵 colmat 4.77× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.071047 ± 0.000571665 (W 0.00110547) | 0.154495 ± 0.000584836 (W 0.00330565) | 0.122926 ± 0.0064816 (W 0.00067334) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052728 ± 0.000217869 (W 0.000196876) | 0.177025 ± 0.000439587 (W 0.0122495) | 0.083927 ± 0.000674656 (W 0.000411317) | 🔵 colmat 3.36× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051828 ± 0.000138924 (W 0.000149493) | 0.065558 ± 0.00305799 (W 0.00146679) | 0.106106 ± 0.00127267 (W 0.00178099) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00279 ± 4.93288e-05 (W 8.47184e-05) | 0.00517 ± 0.00041534 (W 0.000454225) | 0.00225 ± 1e-05 (W 3.39116e-05) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00396 ± 0.000150444 (W 0.000186467) | 0.00997 ± 0.000497427 (W 0.000587351) | 0.00489 ± 2e-05 (W 7.04982e-05) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00544 ± 0.000119304 (W 6.23073e-05) | 0.01666 ± 0.000324705 (W 0.000611572) | 0.01018 ± 1.48436e-05 (W 4.61335e-05) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00938 ± 0.000134288 (W 0.000134455) | 0.0217 ± 0.000231726 (W 0.000635047) | 0.01675 ± 7.54983e-05 (W 8.0835e-05) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023359 ± 0.00033126 (W 0.000197738) | 0.030879 ± 0.000102144 (W 0.000477985) | 0.036049 ± 0.000354448 (W 0.00101644) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051478 ± 8.73689e-05 (W 0.000103539) | 0.353539 ± 0.00718375 (W 0.00860956) | 0.066708 ± 0.000614356 (W 0.000591921) | 🔵 colmat 6.87× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.158985 ± 0.000568929 (W 0.00123408) | 0.551253 ± 0.00102319 (W 0.00306563) | 0.193953 ± 0.000814703 (W 0.000920054) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669529 ± 0.00102051 (W 0.00723087) | 0.9591 ± 0.0413869 (W 0.0347013) | 0.513494 ± 0.00154079 (W 0.00249689) | 🔵 colmat 1.43× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.85296 ± 0.00670755 (W 0.00489841) | 2.51584 ± 0.00307932 (W 0.013066) | 1.3668 ± 0.00380853 (W 0.00411367) | 🔵 colmat 1.36× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058769 ± 0.000266759 (W 0.000566103) | 1.00217 ± 0.0420021 (W 0.0394785) | 0.089878 ± 0.000746204 (W 0.00159773) | 🔵 colmat 17.05× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.073278 ± 0.000890191 (W 0.00265315) | 0.195944 ± 0.000827124 (W 0.00789562) | 0.198923 ± 0.00159552 (W 0.0090696) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.052019 ± 0.0010886 (W 0.000204969) | 0.065568 ± 0.00304007 (W 0.00115703) | 0.107447 ± 0.00134911 (W 0.00157847) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053138 ± 0.000115326 (W 0.000180345) | 0.178064 ± 0.0036462 (W 0.0132572) | 0.084048 ± 0.0020499 (W 0.00130205) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00441 ± 3.51188e-05 (W 3.50714e-05) | 0.00529 ± 1.73205e-05 (W 4.22753e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00574 ± 5.50757e-05 (W 0.00016132) | 0.00522 ± 6.1101e-05 (W 0.000129785) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01834 ± 0.000232659 (W 0.000305783) | 0.027069 ± 0.0010499 (W 0.00145731) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020479 ± 2.51661e-05 (W 0.000171675) | 0.025879 ± 0.0033796 (W 0.00340304) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.066768 ± 0.00304622 (W 0.00241685) | 0.073638 ± 0.0111217 (W 0.00608684) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.062148 ± 0.00129063 (W 0.000686535) | 0.060978 ± 0.00530736 (W 0.00577214) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.132506 ± 0.00239385 (W 0.00578142) | 0.190125 ± 0.0035107 (W 0.00619871) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097597 ± 0.000414769 (W 0.00117219) | 0.112727 ± 0.00226324 (W 0.014204) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.293101 ± 0.00107126 (W 0.0031218) | 1.56022 ± 0.136295 (W 0.327537) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.550753 ± 0.00300107 (W 0.0019693) | 0.659889 ± 0.0236049 (W 0.0221719) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.05639 ± 0.00668546 (W 0.00622474) | 9.11231 ± 0.206151 (W 0.104519) | - | 🔵 colmat 8.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.25862 ± 0.0509452 (W 0.00775981) | 4.79417 ± 0.00615115 (W 0.0565691) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.247782 ± 0.00201073 (W 0.00171056) | 0.726458 ± 0.0118885 (W 0.0142372) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.251432 ± 0.00150214 (W 0.00125647) | 0.353409 ± 0.00336056 (W 0.00576563) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.25436 ± 0.00699841 (W 0.00982551) | 23.155 ± 0.0850518 (W 0.565944) | - | 🔵 colmat 10.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.70152 ± 0.137353 (W 0.044265) | 8.73236 ± 0.233228 (W 0.129872) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.19415 ± 0.029414 (W 0.0113181) | 12.9902 ± 2.15214 (W 0.214294) | - | 🔵 colmat 10.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.12085 ± 0.016786 (W 0.190146) | 9.67995 ± 2.61511 (W 0.525713) | - | 🔵 colmat 3.10× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075017 ± 0.000480219 (W 0.00208165) | 0.446397 ± 0.00564603 (W 0.00620254) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.139936 ± 0.00104613 (W 0.00119713) | 0.261242 ± 0.018716 (W 0.00642144) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00258 ± 1.1547e-05 (W 1.41492e-05) | 0.00263 ± 5.7735e-07 (W 8.63319e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0022 ± 2e-05 (W 0.000145499) | 0.00225 ± 1.52753e-05 (W 4.58258e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00852 ± 0.000268514 (W 3.78972e-05) | 0.01901 ± 0.000131074 (W 1.66523e-05) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0077 ± 5.7735e-06 (W 0.000154949) | 0.011049 ± 1.70392e-05 (W 3.51041e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01924 ± 0.000538229 (W 8.99239e-05) | 0.039869 ± 0.00122932 (W 0.00244835) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018099 ± 0.000490721 (W 9.93242e-05) | 0.034539 ± 0.00108302 (W 0.00262416) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031459 ± 0.000693109 (W 0.000347232) | 0.074508 ± 0.00470807 (W 0.0300853) | - | 🔵 colmat 2.37× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.038799 ± 0.00025697 (W 0.000210291) | 0.061598 ± 0.00343716 (W 0.00513291) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.130986 ± 0.00129384 (W 0.00100362) | 0.406437 ± 0.0473123 (W 0.0645686) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.168215 ± 0.000950609 (W 0.00143314) | 0.275381 ± 0.00827749 (W 0.00705069) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.593312 ± 0.00131992 (W 0.00445742) | 1.5382 ± 0.00805565 (W 0.0591154) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.62488 ± 0.0167556 (W 0.00398953) | 1.82304 ± 0.022093 (W 0.026903) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00483 ± 0.000186602 (W 3.60583e-05) | 0.00571 ± 1.52753e-05 (W 3.1305e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00668 ± 5.1316e-05 (W 0.000134645) | 0.00577 ± 5.55908e-05 (W 0.000102128) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.017809 ± 0.000155757 (W 0.000532136) | 0.028409 ± 0.00105765 (W 0.00213597) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021849 ± 6.6335e-05 (W 8.59145e-05) | 0.02315 ± 0.000701969 (W 0.00317517) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.051718 ± 0.00162354 (W 0.00196793) | 0.071038 ± 0.00582023 (W 0.00484935) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.066548 ± 0.000876429 (W 0.00181919) | 0.058358 ± 0.00361174 (W 0.00522856) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.091527 ± 0.00269739 (W 0.00212867) | 0.155675 ± 0.00634029 (W 0.00785726) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.095317 ± 0.000313422 (W 0.000573297) | 0.118707 ± 0.0122712 (W 0.013755) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.276021 ± 0.000340569 (W 0.00185994) | 1.13926 ± 0.0104707 (W 0.017375) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.352249 ± 0.00102515 (W 0.00252857) | 0.583442 ± 0.0508561 (W 0.0247973) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.941773 ± 0.00703232 (W 0.00466592) | 7.11995 ± 0.0391435 (W 0.0968788) | - | 🔵 colmat 7.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.31148 ± 0.047292 (W 0.00614888) | 4.46503 ± 0.0479621 (W 0.0745715) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00352 ± 4.04145e-05 (W 6.24276e-05) | 0.004 ± 5.7735e-06 (W 8.6569e-05) | 0.00481 ± 5.2915e-05 (W 6.30079e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00453 ± 4e-05 (W 0.0001648) | 0.00483 ± 1.18462e-05 (W 7.26443e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01404 ± 9.86425e-05 (W 0.000146415) | 0.019739 ± 0.00191315 (W 0.00233764) | 0.018679 ± 0.000162666 (W 0.000105519) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016299 ± 0.000138818 (W 0.000173943) | 0.02226 ± 0.00431662 (W 0.00272603) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.037608 ± 6.97639e-05 (W 0.000612595) | 0.042639 ± 0.000789071 (W 0.00459748) | 0.040639 ± 0.000483608 (W 9.80474e-05) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.055719 ± 0.00152434 (W 0.000557146) | 0.052908 ± 0.00730782 (W 0.00556262) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.072058 ± 0.000585967 (W 0.000825811) | 0.088228 ± 0.0101814 (W 0.0108711) | 0.078198 ± 0.000140962 (W 0.000150736) | · | 🔵 colmat 1.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.087778 ± 0.00585141 (W 0.0152477) | 0.105537 ± 0.0122316 (W 0.0131594) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.254302 ± 0.00271 (W 0.00268614) | 0.535303 ± 0.00921432 (W 0.0360553) | 0.214603 ± 0.000368077 (W 0.00178862) | 🔵 colmat 2.10× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.489705 ± 0.00255786 (W 0.00213364) | 0.583952 ± 0.00444578 (W 0.0293127) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.925551 ± 0.00541845 (W 0.00552647) | 2.62361 ± 0.0996701 (W 0.07857) | 1.98333 ± 0.0209156 (W 0.0194878) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.86927 ± 0.145666 (W 0.00618979) | 2.93111 ± 0.159531 (W 0.0593815) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.151525 ± 0.000919569 (W 0.00119022) | 0.269772 ± 0.00492285 (W 0.00695485) | 0.104377 ± 0.000353695 (W 0.000572545) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.192464 ± 0.00140096 (W 0.00213451) | 0.332979 ± 0.00399824 (W 0.00538507) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.82937 ± 0.0284377 (W 0.00757282) | 4.252 ± 0.287765 (W 0.1794) | 2.27513 ± 0.067303 (W 0.091135) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.87301 ± 0.148617 (W 0.0125294) | 5.14971 ± 0.139107 (W 0.0271064) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.681349 ± 0.0016866 (W 0.00223939) | 1.65952 ± 0.164927 (W 0.109607) | 5.2859 ± 0.0294866 (W 0.0590815) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 7.76× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14228 ± 0.0109941 (W 0.00805538) | 2.53324 ± 0.137159 (W 0.140375) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.047419 ± 0.000584836 (W 0.00113332) | 0.098577 ± 0.00444338 (W 0.00736266) | 0.258042 ± 0.000448442 (W 0.0013055) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 5.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.086417 ± 0.00140472 (W 0.00168649) | 0.141495 ± 0.00140969 (W 0.00574232) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00168 ± 0.000112694 (W 1.67332e-05) | 0.00184 ± 0 (W 0.000190132) | 0.00196 ± 2.3094e-05 (W 2.5499e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.17× faster than `lapack-openblas` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00214 ± 2.08167e-05 (W 5.54076e-05) | 0.00221 ± 1.1547e-05 (W 3.02523e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006239 ± 0.000238384 (W 4.28392e-05) | 0.0099 ± 1e-05 (W 0.000182385) | 0.007849 ± 1.12694e-05 (W 8.05996e-05) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00758 ± 3.27159e-05 (W 0.000134411) | 0.01107 ± 0.000150444 (W 3.97643e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01511 ± 9.84886e-05 (W 5.75091e-05) | 0.028229 ± 0.145139 (W 0.00255266) | 0.01774 ± 0.00015009 (W 8.21724e-05) | · | 🔵 colmat 1.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017729 ± 0.000104835 (W 0.000126017) | 0.033199 ± 0.00169105 (W 0.00213327) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.02949 ± 0.000805846 (W 0.000410629) | 0.048389 ± 0.00157934 (W 0.004801) | 0.038279 ± 0.000158219 (W 0.000410634) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034819 ± 0.0386477 (W 0.000409466) | 0.052998 ± 0.00362806 (W 0.00570411) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.106477 ± 0.00256016 (W 0.00178174) | 0.166515 ± 0.0136699 (W 0.0138843) | 0.134385 ± 0.000740952 (W 0.000980459) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.137756 ± 0.00193195 (W 0.00167879) | 0.231794 ± 0.00319791 (W 0.00866907) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.364409 ± 0.00284243 (W 0.00337704) | 0.855733 ± 0.0198793 (W 0.0203881) | 0.593013 ± 0.00519643 (W 0.00491152) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.516744 ± 0.00301948 (W 0.00232292) | 1.08817 ± 0.0128983 (W 0.0196635) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00421 ± 1e-05 (W 3.11641e-05) | 0.00432 ± 6.35085e-05 (W 4.52769e-05) | 0.0049 ± 9.29157e-05 (W 4.60435e-05) | · | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005289 ± 3.5171e-05 (W 6.6251e-05) | 0.00528 ± 4.04145e-05 (W 5.38256e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01499 ± 2.51661e-05 (W 0.000104074) | 0.019059 ± 0.00236724 (W 0.00158534) | 0.018049 ± 0.000364317 (W 5.60205e-05) | · | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017039 ± 9.64365e-05 (W 7.51286e-05) | 0.02187 ± 0.000403952 (W 0.000387626) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.038779 ± 0.000305593 (W 0.000375567) | 0.046519 ± 0.00353716 (W 0.00412596) | 0.040889 ± 0.000159594 (W 9.02064e-05) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.81 of the difference) | 🔵 colmat 1.05× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.059768 ± 0.00181269 (W 0.00208087) | 0.050458 ± 0.00594215 (W 0.00256423) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.070927 ± 0.000849463 (W 0.00129943) | 0.084968 ± 0.0046287 (W 0.0065091) | 0.349849 ± 0.00457563 (W 0.00288154) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 4.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.083527 ± 0.000767876 (W 0.000951224) | 0.095607 ± 0.00708746 (W 0.0106242) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.226113 ± 0.00117925 (W 0.00158488) | 0.435067 ± 0.0136393 (W 0.0126985) | 0.770817 ± 0.00243386 (W 0.00485466) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.298111 ± 0.0019738 (W 0.00127326) | 0.502995 ± 0.017246 (W 0.0158326) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.762926 ± 0.00596483 (W 0.00481538) | 2.24207 ± 0.129432 (W 0.0938309) | 1.77609 ± 0.0201222 (W 0.00830645) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.091 ± 0.00158326 (W 0.00545692) | 2.56002 ± 0.0431813 (W 0.042481) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00867 ± 4.95008e-05 (W 5.56893e-05) | 0.00689 ± 2.08167e-05 (W 4.34994e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01028 ± 0.000107858 (W 0.000139797) | 0.00748 ± 3.78594e-05 (W 7.13106e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.053869 ± 0.001255 (W 0.0012765) | 0.032099 ± 6.4291e-05 (W 0.000159906) | - | 🔴 colmat 1.68× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.051829 ± 0.000512689 (W 0.00040948) | 0.030639 ± 0.000134536 (W 0.000157258) | - | 🔴 colmat 1.69× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.115346 ± 0.000285832 (W 0.00176862) | 0.081527 ± 0.000541073 (W 0.000981497) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.144266 ± 0.00100865 (W 0.00122478) | 0.080367 ± 0.0162874 (W 0.0122736) | - | 🔴 colmat 1.80× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.208223 ± 0.0118354 (W 0.00439369) | 0.375239 ± 0.00299555 (W 0.00931484) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.265302 ± 0.00131412 (W 0.0048927) | 0.211294 ± 0.0157583 (W 0.0315689) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.606131 ± 0.00234755 (W 0.00220582) | 2.76896 ± 0.0130157 (W 0.0613757) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.05204 ± 0.0023875 (W 0.0023989) | 1.35423 ± 0.0740348 (W 0.020299) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.9798 ± 0.137463 (W 0.0251316) | 9.3664 ± 0.263039 (W 0.10297) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.98343 ± 0.0184798 (W 0.0112685) | 5.89536 ± 0.71494 (W 0.212632) | - | 🔵 colmat 1.48× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.526044 ± 0.00186947 (W 0.00114262) | 1.0052 ± 0.0227049 (W 0.0107214) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.462955 ± 0.00237192 (W 0.00222095) | 0.546584 ± 0.0161196 (W 0.00549478) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.30355 ± 0.00407587 (W 0.0216175) | 41.9627 ± 0.290461 (W 0.442431) | - | 🔵 colmat 6.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.26522 ± 0.137313 (W 0.0444029) | 17.0788 ± 0.370958 (W 0.143425) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.50909 ± 0.353943 (W 0.0160929) | 13.8203 ± 22.3981 (W 1.56456) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.20611 ± 0.0362858 (W 0.0208051) | 9.70894 ± 0.622024 (W 0.271626) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.150395 ± 0.00303491 (W 0.00187706) | 0.465835 ± 0.0157216 (W 0.00833351) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.218353 ± 0.00386787 (W 0.00211774) | 0.283651 ± 0.00473621 (W 0.003358) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00427 ± 0.000671238 (W 3.04664e-05) | 0.00856 ± 4.2194e-05 (W 0.000193577) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00371 ± 1.18462e-05 (W 0.000156385) | 0.00346 ± 5.7735e-06 (W 3.72048e-05) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018759 ± 0.000219393 (W 0.000124299) | 0.067608 ± 8.5049e-05 (W 9.89454e-05) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01881 ± 0.000106397 (W 0.000121964) | 0.020109 ± 5.2915e-05 (W 7.28169e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.047669 ± 0.000803264 (W 0.000448081) | 0.108296 ± 0.00126897 (W 0.00203927) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.050179 ± 0.000593976 (W 0.000184131) | 0.052779 ± 0.00172049 (W 0.00254025) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.087027 ± 0.000174261 (W 0.000566276) | 0.217203 ± 0.0757931 (W 0.0793269) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.095327 ± 0.00108011 (W 0.000411497) | 0.113006 ± 0.00769376 (W 0.00942385) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.293691 ± 0.000601692 (W 0.00171507) | 0.902383 ± 0.0816127 (W 0.0588783) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.35778 ± 0.00152012 (W 0.00312207) | 0.568602 ± 0.0143221 (W 0.0165104) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.833566 ± 0.00186688 (W 0.00345009) | 2.4723 ± 0.0326593 (W 0.10146) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.38797 ± 0.0149136 (W 0.0297493) | 2.76796 ± 0.317072 (W 0.0376542) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00875 ± 1.73205e-05 (W 3.9323e-05) | 0.00763 ± 5.74195e-05 (W 8.28867e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01111 ± 3.56417e-05 (W 5.78982e-05) | 0.00831 ± 6.7159e-05 (W 9.95505e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.044829 ± 0.00066285 (W 0.000715827) | 0.033079 ± 8.7178e-05 (W 0.00112333) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.050548 ± 0.000569181 (W 0.000392314) | 0.032069 ± 6.50641e-05 (W 0.000133903) | - | 🔴 colmat 1.58× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.088207 ± 0.000210801 (W 0.00149155) | 0.083107 ± 0.00135126 (W 0.00722474) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.095477 ± 0.000355715 (W 0.00067961) | 0.081608 ± 0.00146073 (W 0.0118823) | - | 🔴 colmat 1.17× slower than `faer` (marginal: spread 0.86 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.146185 ± 0.000733226 (W 0.00109513) | 0.273181 ± 0.062012 (W 0.0113453) | - | 🔵 colmat 1.87× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.176585 ± 0.00110759 (W 0.0013557) | 0.216684 ± 0.00658498 (W 0.0262984) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.549252 ± 0.00285138 (W 0.00198527) | 2.14876 ± 0.0142705 (W 0.205902) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.64318 ± 0.00251774 (W 0.00275279) | 1.06174 ± 0.220008 (W 0.018896) | - | 🔵 colmat 1.65× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.77356 ± 0.0105208 (W 0.00522295) | 8.00653 ± 0.526527 (W 0.113614) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.7107 ± 0.0111154 (W 0.0993637) | 5.27968 ± 0.0325455 (W 0.0362549) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007719 ± 4.98029e-05 (W 4.16917e-05) | 0.00652 ± 1.52753e-05 (W 0.000171832) | 0.00699 ± 2.3388e-05 (W 6.45306e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00897 ± 4.7648e-05 (W 0.000103398) | 0.007529 ± 0.000145248 (W 9.22236e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.042409 ± 0.000176466 (W 0.000715399) | 0.026359 ± 0.00016204 (W 0.00022916) | 0.029889 ± 0.000153948 (W 9.33285e-05) | 🔴 colmat 1.61× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |
| `lu/n64/b1 [api-inclusive]` | 0.050129 ± 0.000606647 (W 0.000746115) | 0.029379 ± 9.80833e-05 (W 8.60233e-05) | - | 🔴 colmat 1.71× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.081747 ± 0.000283931 (W 0.000936009) | 0.070527 ± 0.00011622 (W 0.00981601) | 0.077068 ± 0.000104069 (W 0.00111184) | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.87 of the difference) | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.134886 ± 0.000360046 (W 0.0012982) | 0.106576 ± 0.0169798 (W 0.0136184) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.145926 ± 0.00191007 (W 0.00173188) | 0.143896 ± 0.0322843 (W 0.0173131) | 0.3568 ± 0.00164401 (W 0.00247993) | · | 🔵 colmat 2.45× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.253922 ± 0.00032131 (W 0.00235657) | 0.195734 ± 0.0287969 (W 0.0373284) | - | 🔴 colmat 1.30× slower than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.514254 ± 0.00337454 (W 0.00291599) | 0.929242 ± 0.0192614 (W 0.0398754) | 0.97569 ± 0.00096805 (W 0.00635583) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.996019 ± 0.00386112 (W 0.00294005) | 1.04661 ± 0.00980124 (W 0.0510477) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.67882 ± 0.00352948 (W 0.00569084) | 3.65616 ± 0.161184 (W 0.0697667) | 2.23757 ± 0.0144485 (W 0.0147764) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.70065 ± 0.0543431 (W 0.094141) | 4.2424 ± 0.0626418 (W 0.0725773) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.386378 ± 0.00300149 (W 0.00181737) | 0.434206 ± 0.00261581 (W 0.00406419) | 0.379628 ± 0.00481327 (W 0.00650146) | 🔵 colmat 1.12× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.439477 ± 0.0024842 (W 0.00170476) | 0.522063 ± 0.00364243 (W 0.358937) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.58577 ± 0.273526 (W 0.0415421) | 7.31931 ± 0.0940227 (W 0.0332653) | 6.04257 ± 0.124504 (W 0.0635499) | 🔵 colmat 1.31× faster than `faer` | · | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 7.14019 ± 0.0673104 (W 0.0271056) | 9.36804 ± 0.298238 (W 0.0682084) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.10113 ± 0.0528306 (W 0.0235857) | 3.46076 ± 0.131959 (W 0.180534) | 11.0679 ± 0.0263936 (W 0.044313) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 5.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.94282 ± 0.0124804 (W 0.0267334) | 5.07373 ± 0.0747697 (W 0.111827) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.105277 ± 0.00101081 (W 0.00106841) | 0.136466 ± 0.00322004 (W 0.00610686) | 0.452926 ± 0.00341589 (W 0.00532931) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 4.30× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.177724 ± 0.00163805 (W 0.00233226) | 0.233783 ± 0.00551264 (W 0.00863442) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00312 ± 7.50555e-05 (W 2.89862e-05) | 0.00308 ± 2.08167e-05 (W 8.33139e-05) | 0.00323 ± 4.3589e-05 (W 4.03733e-05) | · | · | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00372 ± 1.47309e-05 (W 0.000146933) | 0.00346 ± 1.1547e-05 (W 3.78153e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01597 ± 0.000193676 (W 9.32861e-05) | 0.018819 ± 7e-05 (W 3.92084e-05) | 0.029809 ± 0.000652253 (W 0.00119496) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01861 ± 5.48361e-05 (W 9.99265e-05) | 0.019979 ± 8.49137e-05 (W 6.25084e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.041139 ± 0.000322429 (W 0.000361362) | 0.049979 ± 0.0021062 (W 0.00202019) | 0.066008 ± 0.000460326 (W 0.000873666) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.049718 ± 0.000244684 (W 0.000498068) | 0.052358 ± 0.00295055 (W 0.00259249) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.078898 ± 0.00146289 (W 0.000875183) | 0.084917 ± 0.00505571 (W 0.00403169) | 0.103117 ± 0.00115378 (W 0.00125166) | · | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.087377 ± 0.000215484 (W 0.000490801) | 0.104907 ± 0.0013579 (W 0.0079618) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.262443 ± 0.00136098 (W 0.00132491) | 0.372209 ± 0.00736203 (W 0.0143004) | 0.486264 ± 0.0657788 (W 0.00269137) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.33154 ± 0.00136125 (W 0.00158621) | 0.483035 ± 0.0133037 (W 0.012728) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.778547 ± 0.00446922 (W 0.00247057) | 1.51279 ± 0.109315 (W 0.414457) | 1.19281 ± 0.012724 (W 0.00413591) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19729 ± 0.001103 (W 0.00528418) | 1.75623 ± 0.0134961 (W 0.0483183) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00833 ± 2.64575e-05 (W 6.69873e-05) | 0.00712 ± 7e-05 (W 0.000104786) | 0.00769 ± 3.49333e-05 (W 4.16677e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00974 ± 9.53939e-05 (W 5.0836e-05) | 0.008139 ± 9.54481e-05 (W 5.83541e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.040889 ± 0.000161967 (W 0.000653451) | 0.02793 ± 7.84241e-05 (W 5.84996e-05) | 0.032769 ± 6.80686e-05 (W 9.56556e-05) | 🔴 colmat 1.46× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-openblas` |  |
| `solve/n64/b1 [api-inclusive]` | 0.048958 ± 0.000618035 (W 0.000699244) | 0.030859 ± 0.000808352 (W 0.000212532) | - | 🔴 colmat 1.59× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.076038 ± 0.00106921 (W 0.000572549) | 0.073458 ± 0.000575355 (W 0.00119283) | 0.082848 ± 0.000158557 (W 0.000846661) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.130446 ± 0.000518298 (W 0.00153551) | 0.080497 ± 0.0155394 (W 0.011925) | - | 🔴 colmat 1.62× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.135956 ± 0.000302379 (W 0.000918025) | 0.179785 ± 0.00894085 (W 0.0236926) | 0.356659 ± 0.00314309 (W 0.00350818) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.246602 ± 0.000996369 (W 0.00294002) | 0.184854 ± 0.0353138 (W 0.0207284) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.453356 ± 0.000835097 (W 0.00244766) | 0.781267 ± 0.027219 (W 0.0353572) | 0.9671 ± 0.00430925 (W 0.00726143) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.622471 ± 0.00198401 (W 0.00264051) | 0.849523 ± 0.049212 (W 0.034041) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.47919 ± 0.0039702 (W 0.00430882) | 3.28089 ± 0.212417 (W 0.0368774) | 2.14705 ± 0.00291103 (W 0.0221793) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.30689 ± 0.00510003 (W 0.00962806) | 3.82518 ± 0.0359372 (W 0.0888597) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00427 ± 3.60555e-05 (W 3.10677e-05) | 0.00511 ± 1.52753e-05 (W 2.36897e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00546 ± 2.02567e-05 (W 4.48241e-05) | 0.00462 ± 3.05505e-05 (W 5.04103e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013359 ± 5.5109e-05 (W 7.15416e-05) | 0.027389 ± 0.0261984 (W 0.00127418) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.0175 ± 9.25041e-05 (W 9.65831e-05) | 0.020159 ± 0.000152644 (W 0.00058568) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042389 ± 0.00103058 (W 0.00170406) | 0.076077 ± 0.00552047 (W 0.00352257) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036689 ± 0.000345109 (W 0.000225056) | 0.054568 ± 0.000528186 (W 0.00371269) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.091387 ± 0.000691166 (W 0.00187428) | 0.144556 ± 0.000393107 (W 0.00929222) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.075188 ± 0.00047585 (W 0.000815626) | 0.114866 ± 0.00489932 (W 0.00828461) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.210104 ± 0.000718165 (W 0.00326807) | 1.12962 ± 0.0137209 (W 0.0243898) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.351709 ± 0.00115763 (W 0.00130819) | 0.524604 ± 0.0175075 (W 0.0261023) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.708799 ± 0.00852035 (W 0.0071767) | 5.75508 ± 0.0282702 (W 0.102172) | - | 🔵 colmat 8.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.39771 ± 0.0160112 (W 0.00413732) | 3.11869 ± 0.148724 (W 0.361446) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.196074 ± 0.00108531 (W 0.00124741) | 0.623711 ± 0.00339134 (W 0.00670934) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.198194 ± 0.000836321 (W 0.00197628) | 0.253322 ± 0.00442566 (W 0.00715799) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.73122 ± 0.00293464 (W 0.0764552) | 16.6422 ± 0.175682 (W 0.0635205) | - | 🔵 colmat 9.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.88686 ± 0.0531728 (W 0.0254225) | 5.32948 ± 0.0125385 (W 0.321965) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.805745 ± 0.0191387 (W 0.0116057) | 8.38656 ± 0.181464 (W 0.58077) | - | 🔵 colmat 10.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.8869 ± 0.0880747 (W 0.267143) | 7.14541 ± 0.11354 (W 0.127291) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.055259 ± 0.00111936 (W 0.00082508) | 0.435826 ± 0.0770384 (W 0.0585752) | - | 🔵 colmat 7.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.114156 ± 0.000444478 (W 0.000547316) | 0.240643 ± 0.00289662 (W 0.00445612) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00237 ± 5.7735e-06 (W 1.87083e-05) | 0.00262 ± 2.08167e-05 (W 0.000187118) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0019 ± 5.7735e-06 (W 3.31662e-05) | 0.00169 ± 2.51661e-05 (W 4.74342e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01008 ± 8.3865e-05 (W 4.27703e-05) | 0.018959 ± 9.59705e-05 (W 1.52086e-05) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00764 ± 2.64575e-05 (W 6.58582e-05) | 0.006679 ± 2.52389e-05 (W 3.98271e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01813 ± 5.04017e-05 (W 4.44443e-05) | 0.038489 ± 0.00526668 (W 0.00392419) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014519 ± 6.60328e-05 (W 8.99072e-05) | 0.024859 ± 0.0015514 (W 0.00132482) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030999 ± 0.000261534 (W 0.000142353) | 0.073098 ± 0.00352392 (W 0.00307766) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02691 ± 8.48548e-05 (W 0.000162881) | 0.044889 ± 0.00101557 (W 0.00318414) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.102337 ± 0.000513712 (W 0.000848321) | 0.308751 ± 0.00749328 (W 0.0203153) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.125646 ± 0.00101081 (W 0.00104373) | 0.262172 ± 0.0083668 (W 0.0114474) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.391578 ± 0.00542365 (W 0.00335964) | 1.36517 ± 0.022365 (W 0.0563052) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.446236 ± 0.00772602 (W 0.0066862) | 1.33287 ± 0.0411624 (W 0.0361771) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00479 ± 6.37207e-05 (W 3.34395e-05) | 0.00559 ± 4.53909e-05 (W 4.23934e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00641 ± 3.21455e-05 (W 6.74403e-05) | 0.005239 ± 1.00167e-05 (W 8.228e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01309 ± 3.10966e-05 (W 6.78034e-05) | 0.02989 ± 0.00171797 (W 0.00131429) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01857 ± 0.000135031 (W 0.000127013) | 0.021089 ± 0.00213641 (W 0.00222705) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.034289 ± 0.000785048 (W 0.000437573) | 0.070528 ± 0.000555908 (W 0.00299164) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038368 ± 0.000206229 (W 0.000475132) | 0.057088 ± 0.00320672 (W 0.00440521) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.069468 ± 0.000738986 (W 0.00240266) | 0.141566 ± 0.00268019 (W 0.0028262) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.080088 ± 0.000808554 (W 0.000782975) | 0.106816 ± 0.00633694 (W 0.00902409) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.214853 ± 0.000191912 (W 0.00189578) | 0.837894 ± 0.0113158 (W 0.012944) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.267582 ± 0.00143843 (W 0.0020734) | 0.510594 ± 0.0114104 (W 0.0173647) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.65029 ± 0.00193828 (W 0.00287776) | 4.81784 ± 0.263371 (W 0.52174) | - | 🔵 colmat 7.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.94362 ± 0.0220061 (W 0.00713187) | 2.76374 ± 0.232848 (W 0.0422601) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00328 ± 2.88675e-05 (W 1.88733e-05) | 0.00364 ± 1e-05 (W 2.36897e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00413 ± 1.52753e-05 (W 6.53621e-05) | 0.00442 ± 6.65833e-05 (W 3.22676e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011689 ± 0.000255396 (W 0.000186752) | 0.01752 ± 0.000168791 (W 0.0013425) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013239 ± 0.000135525 (W 0.000127025) | 0.019749 ± 0.000395546 (W 0.00235313) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024299 ± 0.000339755 (W 0.000302204) | 0.053138 ± 0.00486243 (W 0.00461751) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.027209 ± 0.000401049 (W 0.000228878) | 0.054509 ± 0.00261716 (W 0.00520569) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.051638 ± 0.000236432 (W 0.0007967) | 0.111436 ± 0.00420034 (W 0.00622022) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.058648 ± 0.00712125 (W 0.000810387) | 0.112847 ± 0.00809815 (W 0.00759699) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.172705 ± 0.00133061 (W 0.00112053) | 0.439486 ± 0.0174511 (W 0.0268431) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.291592 ± 0.00142944 (W 0.00172033) | 0.499135 ± 0.0166413 (W 0.030525) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.614261 ± 0.000810946 (W 0.00284603) | 2.07727 ± 0.044331 (W 0.0768149) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.09331 ± 0.002448 (W 0.00522579) | 2.19569 ± 0.0428058 (W 0.0518088) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.118126 ± 0.00100539 (W 0.00146066) | 0.205864 ± 0.00672012 (W 0.00649921) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.138616 ± 0.000418609 (W 0.000936202) | 0.228543 ± 0.00506352 (W 0.00819489) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.36366 ± 0.0803548 (W 0.00439856) | 2.99012 ± 0.0168269 (W 0.0195844) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 1.811 ± 0.00661001 (W 0.0249484) | 3.51109 ± 0.0166818 (W 0.0277146) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.442197 ± 0.00287387 (W 0.00282272) | 1.27748 ± 0.0392242 (W 0.0512709) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.67435 ± 0.00339643 (W 0.0051579) | 1.96417 ± 0.0696759 (W 0.0663922) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.035599 ± 0.000542801 (W 0.00116117) | 0.094207 ± 0.000372872 (W 0.00621376) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057749 ± 0.00041784 (W 0.00158368) | 0.111116 ± 0.00176413 (W 0.00519626) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00147 ± 1e-05 (W 1.67332e-05) | 0.00129 ± 5.7735e-06 (W 2.48998e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00192 ± 2.3094e-05 (W 0.00011811) | 0.001659 ± 1.70392e-05 (W 4.52769e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00656 ± 3.21455e-05 (W 1.88202e-05) | 0.00564 ± 2.64575e-05 (W 0.000184215) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00759 ± 3.49333e-05 (W 0.000146018) | 0.00654 ± 3.01164e-05 (W 3.72854e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.012219 ± 3.19427e-05 (W 3.99662e-05) | 0.021139 ± 0.0019415 (W 0.00121914) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01422 ± 6.09945e-05 (W 8.76487e-05) | 0.026479 ± 0.00100301 (W 0.000909336) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.022469 ± 1.57162e-05 (W 0.000164196) | 0.039138 ± 0.00182793 (W 0.00313261) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02643 ± 0.000107037 (W 0.000296746) | 0.042399 ± 0.00253598 (W 0.00427562) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.086797 ± 0.0035654 (W 0.00459472) | 0.185834 ± 0.00654926 (W 0.0100316) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.100706 ± 0.000374607 (W 0.00099856) | 0.226123 ± 0.00394923 (W 0.0144163) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.252443 ± 0.00385874 (W 0.00654658) | 0.868685 ± 0.0513523 (W 0.0405733) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.33501 ± 0.00290735 (W 0.0033592) | 1.04351 ± 0.0202565 (W 0.0717616) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00405 ± 2.51661e-05 (W 5.81911e-05) | 0.004 ± 2.95014e-05 (W 2.95161e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00513 ± 2.51661e-05 (W 0.000160369) | 0.0049 ± 3e-05 (W 4.91935e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01221 ± 7.16961e-05 (W 3.61428e-05) | 0.01817 ± 0.00175047 (W 0.00169141) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014059 ± 0.000324705 (W 0.000157934) | 0.01997 ± 0.00221187 (W 0.00190206) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025379 ± 0.000128557 (W 0.00023895) | 0.052118 ± 0.00153036 (W 0.00176188) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.028419 ± 0.000225462 (W 0.000405672) | 0.053788 ± 0.00153137 (W 0.00367693) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053878 ± 0.000215871 (W 0.00058897) | 0.099617 ± 0.00220731 (W 0.004566) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.060478 ± 0.000166533 (W 0.000788621) | 0.106556 ± 0.00523586 (W 0.00778876) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.178184 ± 0.000507996 (W 0.00169163) | 0.438266 ± 0.0134819 (W 0.0138568) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.212713 ± 0.00364723 (W 0.00161459) | 0.468685 ± 0.0210623 (W 0.0156521) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.537543 ± 0.0016411 (W 0.0037143) | 1.99834 ± 0.0869855 (W 0.0944817) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.710748 ± 0.00334659 (W 0.00327037) | 2.13969 ± 0.0247745 (W 0.0430408) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00675 ± 3.82143e-05 (W 6.83689e-05) | 0.00661 ± 5.19615e-06 (W 0.000189262) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00818 ± 6.65833e-05 (W 7.23899e-05) | 0.006449 ± 3.19427e-05 (W 0.000112184) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.044059 ± 0.000528488 (W 0.00111674) | 0.032529 ± 0.000963812 (W 0.00179643) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.037948 ± 0.000151163 (W 0.000581686) | 0.027479 ± 0.00503159 (W 0.00485676) | - | 🔴 colmat 1.38× slower than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.091417 ± 0.00349154 (W 0.00363221) | 0.088357 ± 0.0040815 (W 0.00973691) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.083047 ± 0.000674797 (W 0.00153197) | 0.077148 ± 0.0054374 (W 0.0107454) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.164965 ± 0.00238939 (W 0.0033853) | 0.212733 ± 0.00324749 (W 0.00827643) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.123546 ± 0.001202 (W 0.00103665) | 0.139845 ± 0.0061476 (W 0.00946048) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.397108 ± 0.000446449 (W 0.0017311) | 1.61031 ± 0.0125968 (W 0.0231813) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.63366 ± 0.00189984 (W 0.00281428) | 0.756006 ± 0.0329588 (W 0.037664) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.40208 ± 0.0592943 (W 0.0800268) | 9.11496 ± 0.244261 (W 0.148465) | - | 🔵 colmat 6.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.58939 ± 0.0537087 (W 0.00810783) | 4.82591 ± 0.0187958 (W 0.073251) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.373498 ± 0.0022307 (W 0.00273612) | 0.740627 ± 0.00710855 (W 0.0131446) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.349559 ± 0.0048051 (W 0.00254491) | 0.393987 ± 0.00174333 (W 0.00763568) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.64184 ± 0.0126514 (W 0.0143544) | 22.2745 ± 0.0862469 (W 0.136258) | - | 🔵 colmat 4.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.90753 ± 0.0703235 (W 0.0268354) | 9.26458 ± 0.276057 (W 0.599612) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.67528 ± 0.00580297 (W 0.00742235) | 13.6293 ± 7.85986 (W 0.540393) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.08369 ± 0.015815 (W 0.0539005) | 8.22757 ± 0.295732 (W 0.260852) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.108047 ± 0.000707574 (W 0.00251135) | 0.477606 ± 0.00588382 (W 0.0129823) | - | 🔵 colmat 4.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.161645 ± 6e-05 (W 0.000504212) | 0.30565 ± 0.00721693 (W 0.00367181) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008559 ± 3.10966e-05 (W 4.40136e-05) | 0.00747 ± 2.51661e-05 (W 2.36284e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008139 ± 2.00083e-05 (W 6.7493e-05) | 0.00803 ± 3.76431e-05 (W 5.60107e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047058 ± 8.07486e-05 (W 0.000139066) | 0.058818 ± 0.000195244 (W 0.000659901) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044719 ± 0.000141774 (W 0.000219889) | 0.044628 ± 0.00010055 (W 0.000173572) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.073238 ± 0.000116762 (W 0.000113451) | 0.097567 ± 0.012331 (W 0.00402677) | - | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.071508 ± 0.00010116 (W 0.000216255) | 0.078217 ± 0.0038772 (W 0.00186684) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.125766 ± 0.000766877 (W 0.000466289) | 0.159976 ± 0.00507803 (W 0.00458809) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.125286 ± 0.000495076 (W 0.000873859) | 0.136095 ± 0.00515561 (W 0.00403855) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.364629 ± 0.000373631 (W 0.00210989) | 0.587662 ± 0.0843982 (W 0.0861631) | - | 🔵 colmat 1.61× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.368939 ± 0.000726104 (W 0.0030672) | 0.494874 ± 0.0131986 (W 0.0103169) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.997069 ± 0.0710207 (W 0.00202475) | 2.0307 ± 0.0118071 (W 0.10966) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.0948 ± 0.00423308 (W 0.00340283) | 2.22961 ± 0.0234316 (W 0.022399) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00722 ± 3.60555e-05 (W 4.11607e-05) | 0.00724 ± 6.35085e-05 (W 2.36685e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00901 ± 4.6188e-05 (W 5.68085e-05) | 0.00736 ± 1.58219e-05 (W 6.05904e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033639 ± 0.000328695 (W 0.000771213) | 0.033859 ± 0.00292632 (W 0.0025933) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.038479 ± 0.000664254 (W 0.000422954) | 0.028239 ± 0.000468081 (W 0.00346422) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.074388 ± 0.00254831 (W 0.00189458) | 0.086518 ± 0.00643336 (W 0.0053199) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.083817 ± 0.000392616 (W 0.00183469) | 0.068158 ± 0.00935447 (W 0.0068624) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.125026 ± 0.000527501 (W 0.00253835) | 0.166165 ± 0.00320399 (W 0.00521815) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.123516 ± 0.000418498 (W 0.000448346) | 0.151455 ± 0.00498983 (W 0.0164896) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.375648 ± 0.00248936 (W 0.00158222) | 1.17722 ± 0.000801792 (W 0.0171603) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.434916 ± 0.00178177 (W 0.00243506) | 0.628221 ± 0.010665 (W 0.0262207) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.22081 ± 0.0025064 (W 0.00338037) | 7.13277 ± 0.0190803 (W 0.059699) | - | 🔵 colmat 5.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.66321 ± 0.00256979 (W 0.00768436) | 4.53657 ± 0.119722 (W 0.100898) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00587 ± 7e-05 (W 8.32478e-05) | 0.00525 ± 1.73205e-05 (W 0.000188884) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00689 ± 4.58258e-05 (W 6.64018e-05) | 0.00613 ± 4.10731e-05 (W 3.98271e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029259 ± 0.000296704 (W 0.000434454) | 0.024219 ± 0.00331983 (W 0.00304652) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.033239 ± 0.000666191 (W 0.000487768) | 0.035258 ± 0.00500824 (W 0.00481186) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.057768 ± 0.000300056 (W 0.000641381) | 0.063178 ± 0.00157214 (W 0.00547012) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.074198 ± 0.000710422 (W 0.00160066) | 0.080637 ± 0.00511284 (W 0.00994576) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.097767 ± 0.000846581 (W 0.000675033) | 0.119387 ± 0.00508499 (W 0.0120797) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.114836 ± 0.000766323 (W 0.000866923) | 0.139235 ± 0.0137581 (W 0.0187663) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.343879 ± 0.00264338 (W 0.003267) | 0.545023 ± 0.00737622 (W 0.0355727) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.575802 ± 0.00138088 (W 0.003908) | 0.63816 ± 0.0459053 (W 0.032338) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.23229 ± 0.00490156 (W 0.0174435) | 2.6251 ± 0.0391057 (W 0.0502287) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.20375 ± 0.0239335 (W 0.0182487) | 2.87567 ± 0.108656 (W 0.0521743) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.263762 ± 0.00206942 (W 0.00223088) | 0.30976 ± 0.00358385 (W 0.00671635) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.3115 ± 0.000662231 (W 0.00224555) | 0.360918 ± 0.00568091 (W 0.00512054) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.93113 ± 0.138245 (W 0.0151596) | 4.6914 ± 0.0655486 (W 0.028973) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 4.79485 ± 0.0259371 (W 0.00894834) | 5.6716 ± 0.170313 (W 0.0208311) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.15249 ± 0.00576661 (W 0.00438815) | 1.93799 ± 0.0656552 (W 0.110927) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.12406 ± 0.0449967 (W 0.0176457) | 2.81456 ± 0.0635372 (W 0.124512) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.070208 ± 0.00025865 (W 0.00101323) | 0.120866 ± 0.00198008 (W 0.00684403) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.109246 ± 0.000312666 (W 0.00212634) | 0.161675 ± 0.0012822 (W 0.00557296) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.007709 ± 6.35085e-06 (W 3.68008e-05) | 0.00769 ± 3.17857e-05 (W 1.48054e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00815 ± 1.00167e-05 (W 0.000145245) | 0.008 ± 5.7735e-06 (W 4.1944e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043689 ± 4.50925e-05 (W 0.000102773) | 0.043639 ± 0.000179602 (W 0.000160864) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044809 ± 1.52753e-05 (W 0.000175947) | 0.044378 ± 1.48436e-05 (W 0.000124773) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.067958 ± 0.000760285 (W 0.000211767) | 0.075107 ± 0.00231141 (W 0.00355019) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.070678 ± 0.000276816 (W 0.000250901) | 0.082437 ± 0.00420495 (W 0.00437137) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.116947 ± 0.000538173 (W 0.000427472) | 0.128826 ± 0.00236455 (W 0.00501942) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.121687 ± 0.0687645 (W 0.000459064) | 0.134556 ± 0.0012365 (W 0.00554386) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.31865 ± 0.00264046 (W 0.002463) | 0.380808 ± 0.00824656 (W 0.00721737) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.34077 ± 0.00226443 (W 0.00240121) | 0.443587 ± 0.00354457 (W 0.0128167) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.820655 ± 0.0029868 (W 0.00528822) | 1.24284 ± 0.00529461 (W 0.0115368) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.967531 ± 0.0530462 (W 0.622252) | 1.49709 ± 0.0447245 (W 0.0376258) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006449 ± 2.00083e-05 (W 3.97894e-05) | 0.0059 ± 2.25167e-05 (W 3.31843e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00765 ± 1.18462e-05 (W 4.17528e-05) | 0.00687 ± 6.95725e-05 (W 3.12442e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.030849 ± 0.000160728 (W 0.000418569) | 0.024709 ± 0.000337194 (W 0.0030176) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.033479 ± 0.00047655 (W 0.000390339) | 0.0275 ± 0.00436234 (W 0.0033776) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.059598 ± 0.000466083 (W 0.000287871) | 0.064088 ± 0.00631644 (W 0.00420237) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.075797 ± 0.000509124 (W 0.0018482) | 0.081747 ± 0.00494643 (W 0.00783133) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096587 ± 0.000275136 (W 0.000717858) | 0.110216 ± 0.00700421 (W 0.00912849) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.113287 ± 0.0011253 (W 0.00398593) | 0.128616 ± 0.00243254 (W 0.0112544) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.31314 ± 0.00133057 (W 0.00186096) | 0.517344 ± 0.0241001 (W 0.0205782) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.389688 ± 0.00144462 (W 0.00252118) | 0.557972 ± 0.0102924 (W 0.0175336) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.03263 ± 0.00312461 (W 0.0154705) | 2.21749 ± 0.0940755 (W 0.0476675) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.47604 ± 0.00269684 (W 0.00437549) | 2.65282 ± 0.0744842 (W 0.0718265) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-small-openblas-t16-all`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T165640Z-p276.2-small-openblas-t16-all/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2844360.56 kHz, median 2968172.0 kHz; max 58 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 4166 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (746 sample(s) across 21 cell(s); recorded; run kept).**
</details>

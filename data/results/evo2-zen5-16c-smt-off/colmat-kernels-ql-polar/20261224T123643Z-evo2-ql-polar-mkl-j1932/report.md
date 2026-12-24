# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T12:49:11.759320Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.59%, worst 16.04% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 15 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.17%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.251442 ± 0.000160935 (W 0.000622433) | 0.430537 ± 0.000406735 (W 0.00152985) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.283092 ± 0.00246953 (W 0.00247759) | 0.33393 ± 0.000655006 (W 0.00190298) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.37786 ± 0.0118257 (W 0.00321071) | 2.25426 ± 0.00730562 (W 0.00373406) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.55383 ± 0.0039422 (W 0.00313568) | 1.62584 ± 0.0160163 (W 0.00544128) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.85632 ± 0.468726 (W 0.0118406) | 19.7124 ± 1.47091 (W 0.0303294) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 8.66697 ± 0.214665 (W 0.0106272) | 10.717 ± 0.0262954 (W 0.00727103) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.066808 ± 0.000219393 (W 0.000158001) | 0.108747 ± 0.00050418 (W 0.000147537) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.048309 ± 4.50925e-05 (W 0.00015228) | 0.072648 ± 0.000171561 (W 0.000238166) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.49887 ± 0.0235219 (W 0.0174287) | 13.4819 ± 0.294701 (W 0.0310756) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.68975 ± 0.0179239 (W 0.00861538) | 7.81253 ± 0.0148495 (W 0.0106625) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.746107 ± 0.000767398 (W 0.002211) | 1.38375 ± 0.00668829 (W 0.00405874) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.836804 ± 0.00206478 (W 0.00572622) | 0.930411 ± 0.00157553 (W 0.00207856) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.553323 ± 0.000875043 (W 0.00117048) | 0.894802 ± 0.00174706 (W 0.0014817) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.612141 ± 0.000918041 (W 0.00291258) | 0.66266 ± 0.000843169 (W 0.0019411) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.22114 ± 0.0238008 (W 0.00613283) | 6.01298 ± 0.0953232 (W 0.00658124) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 3.33724 ± 0.0122789 (W 0.00851142) | 3.84984 ± 0.176368 (W 0.00906634) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.256442 ± 0.00158863 (W 0.0014085) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.24001 ± 0.000555204 (W 0.00186933) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 7.8506 ± 0.0354634 (W 0.0150263) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.069238 ± 0.000253574 (W 0.000174557) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.42835 ± 0.000412913 (W 0.0101725) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.751897 ± 0.00156663 (W 0.00183578) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.516604 ± 0.00120926 (W 0.00128956) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.65713 ± 0.0101175 (W 0.0103341) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.182814 ± 0.00136847 (W 0.000905861) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.03086 ± 0.00746338 (W 0.00108447) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.16261 ± 0.013827 (W 0.00246916) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036869 ± 0.000195021 (W 8.64881e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 2.89026 ± 0.0427187 (W 0.00271239) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.303671 ± 0.00244924 (W 0.00139284) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.3203 ± 0.00160376 (W 0.00121275) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.61971 ± 0.0118478 (W 0.00321641) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.241252 ± 0.00110545 (W 0.000994374) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.11099 ± 0.00531851 (W 0.00113513) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 6.63898 ± 0.0228469 (W 0.00902175) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.063338 ± 0.00031241 (W 0.000884098) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 2.95746 ± 0.0021352 (W 0.00482409) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.30657 ± 0.000711939 (W 0.00129104) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.33911 ± 0.000655187 (W 0.00174584) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.71169 ± 0.016397 (W 0.00183831) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.266202 ± 0.00339893 (W 0.00152201) | 8.29532 ± 0.0137053 (W 0.00382263) | - | 🔵 colmat 31.16× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.69364 ± 0.00334891 (W 0.00192045) | 64.9289 ± 0.050703 (W 0.0280331) | - | 🔵 colmat 38.34× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 12.744 ± 0.0742112 (W 0.0179805) | 542.289 ± 11.9286 (W 1.28465) | - | 🔵 colmat 42.55× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.054238 ± 0.000936225 (W 0.00117598) | 1.10526 ± 0.00274294 (W 0.001743) | - | 🔵 colmat 20.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 6.47716 ± 0.0361948 (W 0.0148217) | 386.017 ± 1.36425 (W 0.36011) | - | 🔵 colmat 59.60× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.64296 ± 0.00346731 (W 0.00161752) | 24.5634 ± 0.0384949 (W 0.0136576) | - | 🔵 colmat 38.20× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.581992 ± 0.000716715 (W 0.00149308) | 20.4486 ± 0.0279096 (W 0.00978108) | - | 🔵 colmat 35.14× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 3.96766 ± 0.00867637 (W 0.00892472) | 164.114 ± 0.355622 (W 0.0849999) | - | 🔵 colmat 41.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.35759 ± 0.00936961 (W 0.00570144) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.94752 ± 0.00409701 (W 0.00377272) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.54321 ± 0.0568199 (W 0.0121899) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.63038 ± 0.0356087 (W 0.01246) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 52.1436 ± 0.267285 (W 0.0777334) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 59.7523 ± 0.581021 (W 0.385097) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.30441 ± 0.00169031 (W 0.00120849) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.456856 ± 0.00419872 (W 0.00115347) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 15.7131 ± 0.0463227 (W 0.0133096) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 18.0452 ± 0.00345352 (W 0.0221588) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.08778 ± 0.00513021 (W 0.00212117) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.24149 ± 0.00433086 (W 0.00333997) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.91577 ± 0.0133367 (W 0.00610905) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.49901 ± 0.00483234 (W 0.00559311) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.1863 ± 0.0570084 (W 0.0160509) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.308 ± 0.309482 (W 0.00779612) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.09201 ± 0.00414631 (W 0.00444751) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.10603 ± 0.00797929 (W 0.00282878) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.711 ± 0.164973 (W 0.0190028) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.7062 ± 0.0377631 (W 0.0102806) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 126.034 ± 1.1244 (W 0.757486) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 126.831 ± 0.741778 (W 0.477921) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.364028 ± 0.00174004 (W 0.0011705) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.36585 ± 0.00147401 (W 0.00112828) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 21.6796 ± 0.0342449 (W 0.0266015) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.8023 ± 0.108418 (W 0.016389) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.06142 ± 0.00708955 (W 0.00779567) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.06193 ± 0.00306701 (W 0.00262519) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.61128 ± 0.00790534 (W 0.00393132) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.62413 ± 0.00661095 (W 0.00285531) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 17.9273 ± 0.284757 (W 0.0201379) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.8786 ± 0.0961164 (W 0.0233838) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.212444 ± 0.00144072 (W 0.000705804) | 0.270152 ± 0.00377509 (W 0.0009317) | 0.578783 ± 0.00270396 (W 0.00279107) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.267792 ± 0.0010927 (W 0.00192134) | 0.32021 ± 0.00132704 (W 0.00198213) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.19271 ± 0.0031604 (W 0.00167477) | 1.24022 ± 0.00381619 (W 0.00141567) | 3.47208 ± 0.00635519 (W 0.00429747) | · | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.48572 ± 0.00204744 (W 0.00328402) | 1.5258 ± 0.00761981 (W 0.00715627) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.43094 ± 0.0268702 (W 0.00695025) | 7.89193 ± 0.0144552 (W 0.00422072) | 25.0267 ± 0.0779751 (W 0.044621) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.4143 ± 0.0224173 (W 0.011501) | 8.67772 ± 0.0123531 (W 0.017425) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.041398 ± 0.000225515 (W 6.07561e-05) | 0.067888 ± 0.000341516 (W 0.000168915) | 0.089937 ± 0.000165227 (W 0.00023846) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044588 ± 0.000174605 (W 0.00011447) | 0.071287 ± 0.000465758 (W 0.000161939) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 5.74737 ± 0.00809063 (W 0.00568722) | 5.94874 ± 0.0142942 (W 0.00342652) | 13.4061 ± 0.0262038 (W 0.0124839) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.456 ± 0.0158655 (W 0.0101669) | 6.84489 ± 0.00563131 (W 0.0054534) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.613271 ± 0.00385628 (W 0.00159605) | 0.67401 ± 0.00289392 (W 0.00146493) | 1.1871 ± 0.00202426 (W 0.00365463) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.781235 ± 0.00455806 (W 0.00362685) | 0.879623 ± 0.00109322 (W 0.00189551) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.474995 ± 0.000341585 (W 0.00159618) | 0.498995 ± 0.0011115 (W 0.00151361) | 1.11628 ± 0.00290357 (W 0.00299992) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.584072 ± 0.000568888 (W 0.00212018) | 0.62997 ± 0.000860581 (W 0.00171749) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.79155 ± 0.0237594 (W 0.00615893) | 2.90957 ± 0.00739707 (W 0.0040004) | 7.57444 ± 0.0206067 (W 0.0134216) | · | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `qr/512x256/b1 [api-inclusive]` | 3.19687 ± 0.00943975 (W 0.00453946) | 3.40358 ± 0.00705407 (W 0.00706681) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.242402 ± 3.60555e-05 (W 0.000998371) | - | 0.429087 ± 0.00254487 (W 0.00147415) | - | 🔵 colmat 1.77× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.11306 ± 0.00109106 (W 0.00183261) | - | 2.68352 ± 0.00934674 (W 0.00404086) | - | 🔵 colmat 2.41× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 6.64817 ± 0.0117582 (W 0.00280251) | - | 19.8159 ± 0.0584288 (W 0.0200976) | - | 🔵 colmat 2.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063538 ± 0.000193477 (W 0.000859866) | - | 0.078088 ± 0.000537246 (W 0.000182809) | - | 🔵 colmat 1.23× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.23532 ± 0.0129195 (W 0.0129903) | - | 11.2831 ± 0.0472809 (W 0.0137524) | - | 🔵 colmat 2.16× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.766797 ± 0.00246659 (W 0.00350386) | - | 1.03836 ± 0.00236713 (W 0.00195151) | - | 🔵 colmat 1.35× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.478875 ± 0.000460239 (W 0.00127803) | - | 0.886732 ± 0.00181388 (W 0.00172547) | - | 🔵 colmat 1.85× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.52782 ± 0.00664696 (W 0.00492911) | - | 5.70533 ± 0.00968872 (W 0.0060693) | - | 🔵 colmat 2.26× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.225474 ± 0.00161799 (W 0.000862716) | - | 0.427907 ± 0.000410366 (W 0.00179514) | - | 🔵 colmat 1.90× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.10326 ± 0.00469103 (W 0.00148457) | - | 2.70831 ± 0.00736628 (W 0.00428896) | - | 🔵 colmat 2.45× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.51378 ± 0.0118252 (W 0.00914534) | - | 23.2737 ± 0.0694008 (W 0.0296696) | - | 🔵 colmat 3.10× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.061738 ± 0.000464579 (W 0.000103586) | - | 0.082078 ± 0.000790361 (W 0.000200133) | - | 🔵 colmat 1.33× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.00995 ± 0.000741774 (W 0.00515953) | - | 7.21366 ± 0.0262034 (W 0.00856033) | - | 🔵 colmat 2.40× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.30763 ± 0.000434293 (W 0.00167068) | - | 0.806324 ± 0.00172545 (W 0.00149867) | - | 🔵 colmat 2.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.31898 ± 0.00186976 (W 0.00130681) | - | 0.696658 ± 0.00355663 (W 0.00278154) | - | 🔵 colmat 2.18× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.76889 ± 0.0444364 (W 0.00317234) | - | 4.54336 ± 0.0234241 (W 0.0072214) | - | 🔵 colmat 2.57× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.256382 ± 0.000653261 (W 0.00127608) | - | 0.459556 ± 0.000898128 (W 0.00179399) | - | 🔵 colmat 1.79× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.18206 ± 0.00271972 (W 0.00146695) | - | 2.91093 ± 0.0520042 (W 0.00485493) | - | 🔵 colmat 2.46× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 8.00758 ± 0.0145918 (W 0.00497239) | - | 25.0942 ± 0.00742652 (W 0.0245361) | - | 🔵 colmat 3.13× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.069517 ± 0.000347463 (W 0.000221292) | - | 0.086687 ± 0.000227377 (W 0.000111226) | - | 🔵 colmat 1.25× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.38246 ± 0.0127004 (W 0.00718788) | - | 7.77758 ± 0.0239485 (W 0.00772435) | - | 🔵 colmat 2.30× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.358849 ± 0.00177455 (W 0.00176083) | - | 0.704078 ± 0.00149748 (W 0.002282) | - | 🔵 colmat 1.96× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.351209 ± 0.00225221 (W 0.00132686) | - | 0.735577 ± 0.00305443 (W 0.00210479) | - | 🔵 colmat 2.09× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.92906 ± 0.00184041 (W 0.00598774) | - | 5.0834 ± 0.0487144 (W 0.00725239) | - | 🔵 colmat 2.64× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.228824 ± 0.00135352 (W 0.00119936) | 0.229432 ± 0.0206383 (W 0.00155604) | 0.291431 ± 0.00065925 (W 0.00109438) | · | 🔵 colmat 1.27× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/n256/b1` | 1.53599 ± 0.000394882 (W 0.00139626) | 1.53847 ± 0.00399314 (W 0.00115239) | 1.71319 ± 0.00411882 (W 0.00249204) | · | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 12.046 ± 0.0188508 (W 0.0120902) | 12.1817 ± 0.0889569 (W 0.0135705) | 13.5357 ± 0.124878 (W 0.143297) | · | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.040028 ± 0.000484424 (W 6.2219e-05) | 0.040189 ± 0.000732992 (W 0.000101519) | 0.053818 ± 0.000286182 (W 0.000101967) | · | 🔵 colmat 1.34× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 8.04132 ± 0.0155107 (W 0.00298597) | 8.06288 ± 0.00393117 (W 0.00520314) | 7.75755 ± 0.0487976 (W 0.00766247) | · | · |  |
| `qp3/1024x64/b1` | 0.64013 ± 0.00205558 (W 0.00116892) | 0.63958 ± 0.00127884 (W 0.00151317) | 0.611611 ± 0.00548583 (W 0.00181155) | · | · |  |
| `qp3/256x128/b1` | 0.505595 ± 0.000926708 (W 0.00118766) | 0.503164 ± 0.000285255 (W 0.00135805) | 0.552473 ± 0.00101894 (W 0.00142852) | · | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 3.63464 ± 0.0250424 (W 0.0026492) | 3.64218 ± 0.00237731 (W 0.00309616) | 3.81461 ± 0.029415 (W 0.00315948) | · | · |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.33997 ± 0.00359951 (W 0.00428864) | - | 1.96423 ± 0.00698654 (W 0.00418732) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.91299 ± 0.00262802 (W 0.00386224) | - | 2.44678 ± 0.00238305 (W 0.00396469) | - | 🔵 colmat 1.28× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.41178 ± 0.00902789 (W 0.00851442) | - | 12.0792 ± 0.0414406 (W 0.0150262) | - | 🔵 colmat 1.63× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.54692 ± 0.0162414 (W 0.0118516) | - | 13.8775 ± 0.0785217 (W 0.0146622) | - | 🔵 colmat 1.45× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 49.9663 ± 0.73148 (W 1.18022) | - | 90.6358 ± 0.194956 (W 0.0513367) | - | 🔵 colmat 1.81× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 57.6818 ± 0.498402 (W 0.337289) | - | 100.825 ± 0.427212 (W 0.0641492) | - | 🔵 colmat 1.75× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.307591 ± 0.00234698 (W 0.00109944) | - | 0.379698 ± 0.000988029 (W 0.00155459) | - | 🔵 colmat 1.23× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.455176 ± 0.00227201 (W 0.00102551) | - | 0.512945 ± 0.000700055 (W 0.00103287) | - | 🔵 colmat 1.13× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.3007 ± 0.0144648 (W 0.00634884) | - | 30.0438 ± 0.0098424 (W 0.0220071) | - | 🔵 colmat 2.10× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 16.4688 ± 0.0141653 (W 0.0202153) | - | 32.052 ± 0.0562278 (W 0.0167431) | - | 🔵 colmat 1.95× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.02005 ± 0.00243342 (W 0.00222192) | - | 1.90908 ± 0.00372642 (W 0.00191365) | - | 🔵 colmat 1.87× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.17916 ± 0.00371653 (W 0.0041633) | - | 2.06105 ± 0.00364573 (W 0.00369948) | - | 🔵 colmat 1.75× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.88805 ± 0.00188059 (W 0.00893454) | - | 3.31757 ± 0.00469998 (W 0.00572548) | - | 🔵 colmat 1.76× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.49774 ± 0.00750173 (W 0.00427366) | - | 3.79888 ± 0.0045532 (W 0.00730976) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 10.5747 ± 0.00796118 (W 0.0130635) | - | 22.0673 ± 0.151172 (W 0.00864512) | - | 🔵 colmat 2.09× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.6588 ± 0.00579534 (W 0.0116642) | - | 24.4259 ± 0.0286807 (W 0.0306101) | - | 🔵 colmat 1.93× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.11433 ± 0.00767447 (W 0.00485342) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.12151 ± 0.010711 (W 0.00652416) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 15.0419 ± 0.100519 (W 0.00850654) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.8725 ± 0.222233 (W 0.0484603) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 127.158 ± 0.53031 (W 0.61999) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 126.141 ± 1.3328 (W 0.447695) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.367049 ± 0.00100643 (W 0.00102069) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.368908 ± 0.00292768 (W 0.00109094) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 21.6891 ± 0.50573 (W 0.0174277) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.7929 ± 0.808637 (W 0.0546783) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.01881 ± 0.00134559 (W 0.00183024) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.0223 ± 0.00580862 (W 0.00229793) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.63551 ± 0.00148761 (W 0.00442128) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.65015 ± 0.00207487 (W 0.00710745) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 19.0253 ± 0.716737 (W 0.0427701) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.7157 ± 0.56204 (W 0.0710586) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.671899 ± 0.00201974 (W 0.00123066) | 0.95137 ± 0.00442783 (W 0.00088948) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.808705 ± 0.00494711 (W 0.00203754) | 0.879655 ± 0.00222792 (W 0.00165854) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.30297 ± 0.0851368 (W 0.0107094) | 5.99019 ± 0.225542 (W 0.00935525) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 4.789 ± 0.0245197 (W 0.00268824) | 5.0875 ± 0.171107 (W 0.0113336) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 27.5541 ± 0.0616261 (W 0.0345351) | 34.4682 ± 2.57527 (W 0.0155573) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 28.3557 ± 0.0437182 (W 0.0251178) | 30.4701 ± 0.385868 (W 0.02093) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156255 ± 0.000650439 (W 0.0023533) | 0.225673 ± 0.000397366 (W 0.000924032) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.143566 ± 0.000901499 (W 0.00141041) | 0.191805 ± 0.000626799 (W 0.00217711) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 21.4228 ± 0.0243356 (W 0.0321509) | 32.9257 ± 0.0120541 (W 0.0187921) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 21.8588 ± 0.0841879 (W 0.0124145) | 23.9461 ± 0.122468 (W 0.0262443) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.99903 ± 0.0108452 (W 0.00279053) | 2.91026 ± 0.102036 (W 0.00830269) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.27592 ± 0.00739583 (W 0.00252145) | 2.43019 ± 0.0128184 (W 0.00461541) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.60935 ± 0.00960027 (W 0.00200438) | 2.05787 ± 0.0150816 (W 0.00219959) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.78237 ± 0.00206211 (W 0.00195849) | 1.87161 ± 0.0106023 (W 0.00175511) | - | · | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 9.84206 ± 0.0303428 (W 0.00602635) | 17.3519 ± 0.253634 (W 0.0445573) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 10.3112 ± 0.0172971 (W 0.00816345) | 11.4253 ± 0.0120313 (W 0.00769963) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.618831 ± 0.00162352 (W 0.00147477) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 3.67009 ± 0.0660882 (W 0.00216009) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 22.7889 ± 0.0521519 (W 0.15511) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.145185 ± 0.000604208 (W 0.000253435) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.5693 ± 0.280415 (W 0.107294) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.86051 ± 0.0154931 (W 0.00186176) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.38184 ± 0.00303739 (W 0.00142251) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.79289 ± 0.0732518 (W 0.00751907) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.565872 ± 0.00807 (W 0.00173211) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 3.45694 ± 0.0182408 (W 0.00284813) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 21.2487 ± 0.0402914 (W 0.0166019) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.098597 ± 6.76782e-05 (W 9.25376e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.88716 ± 0.0164716 (W 0.00485905) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.0473 ± 0.00345696 (W 0.00104858) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.985231 ± 0.00242365 (W 0.00127569) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.60377 ± 0.0507073 (W 0.0162749) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.64115 ± 0.00272256 (W 0.00141892) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 3.55313 ± 0.00705136 (W 0.002356) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 21.7213 ± 0.0579381 (W 0.011707) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.147556 ± 0.000707599 (W 0.00131966) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.0079 ± 0.0126198 (W 0.00475119) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.05603 ± 0.00141505 (W 0.0019982) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.02291 ± 0.000753908 (W 0.000791675) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.72047 ± 0.017235 (W 0.00237802) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.555103 ± 0.0009492 (W 0.00179811) | 9.01095 ± 0.0253179 (W 0.00801195) | - | 🔵 colmat 16.23× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 3.61729 ± 0.0394764 (W 0.00552004) | 70.201 ± 1.529 (W 0.0355865) | - | 🔵 colmat 19.41× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 24.777 ± 0.319789 (W 0.223054) | 622.395 ± 41.463 (W 0.674525) | - | 🔵 colmat 25.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.098667 ± 0.00015308 (W 0.000117449) | 1.19751 ± 0.002529 (W 0.00138371) | - | 🔵 colmat 12.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 17.1914 ± 0.00120684 (W 0.207287) | 384.248 ± 0.755307 (W 0.40575) | - | 🔵 colmat 22.35× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 1.52724 ± 0.00815087 (W 0.0018077) | 27.1312 ± 0.0273566 (W 0.0230586) | - | 🔵 colmat 17.76× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 1.20364 ± 0.00128114 (W 0.00203814) | 22.2207 ± 0.0251007 (W 0.0351155) | - | 🔵 colmat 18.46× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 7.86528 ± 0.0117597 (W 0.00269398) | 205.147 ± 0.804028 (W 1.28017) | - | 🔵 colmat 26.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.60393 ± 0.00133875 (W 0.00473456) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.18165 ± 0.00244343 (W 0.00441783) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 17.568 ± 0.0498172 (W 0.0382282) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 19.5309 ± 0.0388374 (W 0.0416095) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 114.381 ± 0.810206 (W 0.569319) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 122.036 ± 0.7716 (W 0.46083) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.515255 ± 0.000918118 (W 0.00129946) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.65522 ± 0.00132504 (W 0.00146331) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 43.3903 ± 0.504393 (W 0.101367) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 45.4847 ± 0.350093 (W 0.0230557) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.78404 ± 0.0179294 (W 0.00295008) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.93002 ± 0.0262114 (W 0.00189482) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.3372 ± 0.00868853 (W 0.00894547) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.93036 ± 0.0110423 (W 0.00211863) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 29.4947 ± 0.88972 (W 0.0843959) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 31.5576 ± 0.14245 (W 0.051554) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.53104 ± 0.014792 (W 0.00442365) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.54151 ± 0.0102775 (W 0.00760523) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 48.5844 ± 0.826983 (W 0.0466689) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 48.5731 ± 0.141708 (W 0.0675944) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 333.882 ± 8.89136 (W 0.0908314) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 333.974 ± 8.00144 (W 0.115771) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.06294 ± 0.00288979 (W 0.00150041) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.06268 ± 0.00140875 (W 0.00143872) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 69.8652 ± 1.82835 (W 0.206705) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 74.0055 ± 2.39319 (W 0.185045) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 3.00748 ± 0.00564145 (W 0.00231687) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 3.0089 ± 0.00485267 (W 0.00178396) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.03199 ± 0.0268698 (W 0.0030318) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.08336 ± 0.0215668 (W 0.00261194) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 60.046 ± 1.36629 (W 0.365531) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 59.763 ± 2.03886 (W 0.216484) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.67073 ± 0.00512928 (W 0.0013571) | 0.738548 ± 0.00283529 (W 0.001323) | 1.68196 ± 0.00405547 (W 0.00352558) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.788586 ± 0.00149234 (W 0.00180265) | 0.854076 ± 0.00191023 (W 0.001882) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.13176 ± 0.0131338 (W 0.00294954) | 4.24708 ± 0.0248419 (W 0.00404404) | 10.8961 ± 0.0218107 (W 0.0325619) | · | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.7211 ± 0.00907545 (W 0.00291163) | 4.82686 ± 0.0151465 (W 0.00445163) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9689 ± 0.0943236 (W 0.0175838) | 26.3563 ± 0.128481 (W 0.014315) | 68.0421 ± 0.14079 (W 0.0465492) | · | 🔵 colmat 2.62× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 28.0619 ± 0.101997 (W 0.0200595) | 28.6082 ± 0.102775 (W 0.0149898) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.121107 ± 0.000130117 (W 0.000911519) | 0.171285 ± 8.0829e-05 (W 0.000742309) | 0.282432 ± 0.0015562 (W 0.00126153) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.139576 ± 0.0013476 (W 0.00140628) | 0.190385 ± 0.000651634 (W 0.0023507) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 19.888 ± 0.0730219 (W 0.00948668) | 20.296 ± 0.00543004 (W 0.0205936) | 44.7308 ± 0.0754342 (W 0.0494259) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 21.4438 ± 0.0381981 (W 0.0118798) | 22.0616 ± 0.0922097 (W 0.00705722) | - | · | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.83654 ± 0.0121168 (W 0.00314528) | 1.93543 ± 0.0104822 (W 0.00130467) | 3.75599 ± 0.00861048 (W 0.00866052) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.21626 ± 0.0238325 (W 0.00323664) | 2.34104 ± 0.0111848 (W 0.00268536) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.52666 ± 0.00386787 (W 0.00184313) | 1.56963 ± 0.0079728 (W 0.0013411) | 3.47336 ± 0.00411997 (W 0.0107008) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 1.75822 ± 0.00410833 (W 0.00267693) | 1.82872 ± 0.0102014 (W 0.00343695) | - | · | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 9.30077 ± 0.0167798 (W 0.00508006) | 9.50726 ± 0.00970671 (W 0.0030643) | 22.1917 ± 0.0161558 (W 0.0235296) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `qr/512x256/b1 [api-inclusive]` | 10.2105 ± 0.0280014 (W 0.00621879) | 10.4899 ± 0.0162332 (W 0.0136597) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.64125 ± 0.0013615 (W 0.00145525) | - | 1.32493 ± 0.00166425 (W 0.00249705) | - | 🔵 colmat 2.07× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 3.56451 ± 0.0133225 (W 0.00213113) | - | 8.76508 ± 0.026893 (W 0.0104717) | - | 🔵 colmat 2.46× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 21.7847 ± 0.0549145 (W 0.01919) | - | 54.5803 ± 0.111489 (W 0.0494828) | - | 🔵 colmat 2.51× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.147065 ± 0.000918172 (W 0.000852381) | - | 0.217373 ± 0.000389744 (W 0.00109142) | - | 🔵 colmat 1.48× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.1685 ± 0.0316436 (W 0.00784241) | - | 35.271 ± 0.0314876 (W 0.0283154) | - | 🔵 colmat 2.18× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.912 ± 0.00369974 (W 0.00110153) | - | 3.40524 ± 0.00442418 (W 0.00293715) | - | 🔵 colmat 1.78× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.39795 ± 0.0209228 (W 0.00682705) | - | 2.76451 ± 0.0649063 (W 0.00756355) | - | 🔵 colmat 1.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.70103 ± 0.13838 (W 0.00435134) | - | 17.6277 ± 0.0379254 (W 0.0213014) | - | 🔵 colmat 2.29× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.579043 ± 0.00241807 (W 0.00176042) | - | 1.54732 ± 0.00522105 (W 0.00597196) | - | 🔵 colmat 2.67× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 3.45313 ± 0.0102991 (W 0.00396623) | - | 10.7487 ± 0.122343 (W 0.0199151) | - | 🔵 colmat 3.11× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 21.8728 ± 0.0824627 (W 0.00988766) | - | 65.67 ± 0.264088 (W 0.113461) | - | 🔵 colmat 3.00× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.135136 ± 0.000399541 (W 0.00098157) | - | 0.238743 ± 0.000746539 (W 0.000737726) | - | 🔵 colmat 1.77× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.84275 ± 0.042475 (W 0.0214053) | - | 28.1157 ± 0.0692409 (W 0.0413761) | - | 🔵 colmat 2.86× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.01938 ± 0.0071343 (W 0.00108068) | - | 3.16847 ± 0.00793548 (W 0.013595) | - | 🔵 colmat 3.11× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.964618 ± 0.00189648 (W 0.00128307) | - | 2.69828 ± 0.00804527 (W 0.00390195) | - | 🔵 colmat 2.80× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.57271 ± 0.0117448 (W 0.0060266) | - | 16.4251 ± 0.0368652 (W 0.0187658) | - | 🔵 colmat 2.95× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.620141 ± 0.00306544 (W 0.00150469) | - | 1.65261 ± 0.00818692 (W 0.00511085) | - | 🔵 colmat 2.66× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 3.53176 ± 0.00467263 (W 0.00166801) | - | 12.2456 ± 0.0249549 (W 0.0170036) | - | 🔵 colmat 3.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 22.5256 ± 0.0417571 (W 0.0103974) | - | 72.6852 ± 0.243697 (W 0.111583) | - | 🔵 colmat 3.23× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.145536 ± 0.000260097 (W 0.000296208) | - | 0.238233 ± 0.000487203 (W 0.000905238) | - | 🔵 colmat 1.64× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.4092 ± 0.0399085 (W 0.00486133) | - | 28.9984 ± 0.140168 (W 0.0372752) | - | 🔵 colmat 2.79× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.09957 ± 0.00483511 (W 0.00110563) | - | 2.42144 ± 0.00575845 (W 0.0050281) | - | 🔵 colmat 2.20× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.00633 ± 0.00200573 (W 0.000831366) | - | 2.85107 ± 0.00777586 (W 0.00740739) | - | 🔵 colmat 2.83× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.80128 ± 0.0138254 (W 0.0172125) | - | 17.6334 ± 0.0909308 (W 0.0295401) | - | 🔵 colmat 3.04× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.504534 ± 0.00279565 (W 0.00206232) | 0.502794 ± 0.00208998 (W 0.00132013) | 1.02365 ± 0.00433889 (W 0.00136582) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |
| `qp3/n256/b1` | 3.44812 ± 0.0475911 (W 0.00361399) | 3.39197 ± 0.00931008 (W 0.00618372) | 6.7424 ± 0.0330286 (W 0.00374272) | · | 🔵 colmat 1.96× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 25.9162 ± 0.0285149 (W 0.00794593) | 25.8928 ± 0.0229579 (W 0.0177966) | 41.6959 ± 0.0533416 (W 0.0240348) | · | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.084618 ± 0.000246712 (W 0.000809712) | 0.083197 ± 0.00029416 (W 0.000131724) | 0.132816 ± 0.000126623 (W 9.20717e-05) | · | 🔵 colmat 1.57× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 18.8715 ± 0.013129 (W 0.0102384) | 18.8258 ± 0.0229156 (W 0.0153241) | 25.0287 ± 0.0832905 (W 0.00456431) | · | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 1.48584 ± 0.0119177 (W 0.00217024) | 1.47486 ± 0.00260209 (W 0.00135164) | 2.1567 ± 0.00748163 (W 0.00210447) | · | 🔵 colmat 1.45× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 1.11471 ± 0.0110398 (W 0.00242164) | 1.10275 ± 0.000908551 (W 0.00374186) | 2.06116 ± 0.00473371 (W 0.00161274) | · | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 8.03611 ± 0.0648996 (W 0.00643401) | 7.97994 ± 0.0569512 (W 0.0126433) | 12.9162 ± 0.0291602 (W 0.0164811) | · | 🔵 colmat 1.61× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.57364 ± 0.00362849 (W 0.00349855) | - | 5.09578 ± 0.00920714 (W 0.00886446) | - | 🔵 colmat 1.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.16401 ± 0.00506559 (W 0.00419204) | - | 5.60552 ± 0.00870399 (W 0.0118579) | - | 🔵 colmat 1.77× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 17.0266 ± 0.0649382 (W 0.0258252) | - | 34.4029 ± 0.0569216 (W 0.0417306) | - | 🔵 colmat 2.02× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 19.0241 ± 0.0724198 (W 0.0368676) | - | 38.6226 ± 0.414339 (W 0.0849748) | - | 🔵 colmat 2.03× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 113.29 ± 0.510525 (W 0.435317) | - | 235.358 ± 1.83073 (W 0.420468) | - | 🔵 colmat 2.08× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 120.04 ± 0.311813 (W 0.408355) | - | 270.222 ± 0.698384 (W 0.868721) | - | 🔵 colmat 2.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.513655 ± 0.000285932 (W 0.0012848) | - | 0.871343 ± 0.00277297 (W 0.0020108) | - | 🔵 colmat 1.70× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.65909 ± 0.000662093 (W 0.00118817) | - | 1.00582 ± 0.0024777 (W 0.00067302) | - | 🔵 colmat 1.53× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 42.3143 ± 0.814497 (W 0.0698456) | - | 96.2656 ± 0.135442 (W 0.077669) | - | 🔵 colmat 2.28× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 44.6136 ± 0.186544 (W 0.0681264) | - | 95.5152 ± 0.108997 (W 0.0621456) | - | 🔵 colmat 2.14× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.70658 ± 0.0143806 (W 0.00570864) | - | 6.47047 ± 0.0183168 (W 0.00980117) | - | 🔵 colmat 2.39× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.85394 ± 0.0198439 (W 0.00251883) | - | 6.59311 ± 0.0187937 (W 0.00953835) | - | 🔵 colmat 2.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.2945 ± 0.0076574 (W 0.00301731) | - | 9.46853 ± 0.0305593 (W 0.0182076) | - | 🔵 colmat 2.20× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.86552 ± 0.00541794 (W 0.00427735) | - | 9.92069 ± 0.0224047 (W 0.0122701) | - | 🔵 colmat 2.04× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 28.0041 ± 0.500137 (W 0.0495922) | - | 64.052 ± 0.138314 (W 0.149116) | - | 🔵 colmat 2.29× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 30.0931 ± 0.0691661 (W 0.0233341) | - | 63.7836 ± 0.429489 (W 0.0487914) | - | 🔵 colmat 2.12× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.56363 ± 0.0224205 (W 0.0090854) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.57985 ± 0.0175091 (W 0.00899838) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 48.3453 ± 0.511254 (W 0.304062) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 48.575 ± 0.220124 (W 0.0698697) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 338.206 ± 1.23063 (W 0.625385) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 338.31 ± 9.21186 (W 0.200236) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.0681 ± 0.00233876 (W 0.00138818) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.07046 ± 0.00052238 (W 0.00228343) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 67.7352 ± 1.00066 (W 0.0541988) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 67.8475 ± 0.730703 (W 0.0677036) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.95519 ± 0.0102954 (W 0.00148571) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.96522 ± 0.0070946 (W 0.00291942) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.12738 ± 0.0130364 (W 0.00433909) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.15055 ± 0.0668409 (W 0.00301372) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 57.6569 ± 0.533224 (W 0.244274) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 57.4799 ± 0.490918 (W 0.246308) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `9195095374351ab8e59557f14838cf0ddbc9f60d`
- toolkit commit: `ec01be2a6729722109f117e8b645999f044fb1a8`
- measured binary SHA-256: `94e90535b8acf32859c60af51f3a96443cd99d5d0818d53ff9b2d6b17f59326a`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/upstream-faer --label evo2-ql-polar-mkl-j1932 --reps 5 --aa 3 --prime-ms 250 --threads 1 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T123643Z-evo2-ql-polar-mkl-j1932/`

**What was measured**

The `colmat QL/RQ, LQ, column-pivoted QR and polar (SVD, QDWH), with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-ql-polar.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2957547 kHz, mean 2973002.151 kHz, median 2972413.0 kHz; max 42.85 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 648 sample(s))
</details>

# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T15:20:57.667292Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.76%, worst 14.33% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 11 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.16%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.250242 ± 0.00112082 (W 0.000846888) | 0.430966 ± 0.00134059 (W 0.00126218) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.281831 ± 0.00228056 (W 0.00522702) | 0.33498 ± 0.000712299 (W 0.000828448) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.36704 ± 0.00464199 (W 0.00218386) | 2.26236 ± 0.00278717 (W 0.00603517) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.54778 ± 0.00567109 (W 0.00216519) | 1.61572 ± 0.0197309 (W 0.00264057) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.8352 ± 0.00920907 (W 0.00665414) | 19.6249 ± 0.10409 (W 0.0176069) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 8.88 ± 0.0184347 (W 0.00907772) | 10.6907 ± 0.0105147 (W 0.0116889) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.067158 ± 0.000508167 (W 0.000183494) | 0.107326 ± 0.000323234 (W 0.000882588) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.047949 ± 0.00023 (W 0.000920859) | 0.072778 ± 0.000212298 (W 0.000943437) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.44809 ± 0.024515 (W 0.00614392) | 13.4871 ± 0.0134387 (W 0.0208645) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.6306 ± 0.00537047 (W 0.00681167) | 7.77784 ± 0.0243398 (W 0.00853641) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.736007 ± 0.00185398 (W 0.00138967) | 1.38213 ± 0.00172587 (W 0.00452031) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.826914 ± 0.00464373 (W 0.00202573) | 0.932921 ± 0.0053343 (W 0.00715804) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.547153 ± 0.00132304 (W 0.00161357) | 0.900362 ± 0.00424037 (W 0.003304) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.610461 ± 0.000840317 (W 0.00114034) | 0.665219 ± 0.00332113 (W 0.00238327) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.1537 ± 0.00956179 (W 0.00328914) | 5.89566 ± 0.0423882 (W 0.0074392) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 3.3056 ± 0.00889316 (W 0.00383447) | 3.85725 ± 0.132262 (W 0.00797337) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.256912 ± 0.000609289 (W 0.000983789) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.22255 ± 0.00578094 (W 0.00193292) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 7.81942 ± 0.307205 (W 0.0126221) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.069498 ± 0.000302303 (W 0.000903294) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.19856 ± 0.00334363 (W 0.0330795) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.704578 ± 0.00367391 (W 0.00228469) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.506634 ± 0.00129005 (W 0.00191107) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.62098 ± 0.0142322 (W 0.00166884) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.179654 ± 0.00101794 (W 0.00112168) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.03524 ± 0.00761365 (W 0.00106501) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.15532 ± 0.105712 (W 0.0107481) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036639 ± 0.00011 (W 0.000100947) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 2.90198 ± 0.019917 (W 0.00310468) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.30239 ± 0.000709014 (W 0.00204678) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.32309 ± 0.00185987 (W 0.00104342) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.61665 ± 0.009965 (W 0.00219199) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.243492 ± 0.00139289 (W 0.00114597) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.11411 ± 0.00378689 (W 0.00105079) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 6.63259 ± 0.0117777 (W 0.00738707) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.064058 ± 0.000721318 (W 0.000206591) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 2.96066 ± 0.00420508 (W 0.00144958) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.30762 ± 0.00284067 (W 0.00138907) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.337569 ± 0.000926301 (W 0.00220991) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.69268 ± 0.00792814 (W 0.00272124) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.232413 ± 0.00181505 (W 0.00134996) | 8.27807 ± 0.0198738 (W 0.00564829) | - | 🔵 colmat 35.62× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.71937 ± 0.0918318 (W 0.00248992) | 64.7336 ± 0.187071 (W 0.0418509) | - | 🔵 colmat 37.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n512/b1` | 12.6839 ± 0.094118 (W 0.0199922) | 541.881 ± 8.78848 (W 1.35114) | - | 🔵 colmat 42.72× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.051279 ± 0.000598699 (W 7.60283e-05) | 1.10702 ± 0.00280572 (W 0.00110938) | - | 🔵 colmat 21.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 6.4188 ± 0.00519127 (W 0.00718592) | 376.46 ± 1.23365 (W 0.31331) | - | 🔵 colmat 58.65× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.63097 ± 0.000298161 (W 0.00113927) | 24.6718 ± 0.0691139 (W 0.0133809) | - | 🔵 colmat 39.10× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.576682 ± 0.000784965 (W 0.00148222) | 20.3955 ± 0.0628306 (W 0.0105147) | - | 🔵 colmat 35.37× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 3.97375 ± 0.0953134 (W 0.00662672) | 163.142 ± 0.927594 (W 0.0760544) | - | 🔵 colmat 41.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.35988 ± 0.00543442 (W 0.00336959) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.94271 ± 0.00666025 (W 0.00516213) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.48073 ± 0.0107499 (W 0.0208488) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.61844 ± 0.0640185 (W 0.0145667) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 51.9879 ± 0.155392 (W 0.103922) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 59.5842 ± 0.141301 (W 0.11063) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.305431 ± 0.00425223 (W 0.000817601) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.455125 ± 0.00391855 (W 0.00197825) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 15.6739 ± 0.028713 (W 0.00734823) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 17.9112 ± 0.0171367 (W 0.016315) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.07233 ± 0.00886848 (W 0.00900024) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.22761 ± 0.0062985 (W 0.00502315) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.89924 ± 0.00343016 (W 0.00354352) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.48354 ± 0.0110321 (W 0.00923119) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.2329 ± 0.0326486 (W 0.0165591) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.2377 ± 0.0196522 (W 0.0165061) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.09541 ± 0.00862763 (W 0.00404886) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.11223 ± 0.000382143 (W 0.00446303) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.6336 ± 0.22993 (W 0.0218177) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.9637 ± 0.121474 (W 0.0229312) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 125.4 ± 0.786044 (W 0.386107) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 125.837 ± 0.755428 (W 0.93436) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.362859 ± 0.00100732 (W 0.00120357) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.365168 ± 0.000807961 (W 0.00208646) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 21.6225 ± 0.777652 (W 0.0272357) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.7923 ± 0.0204619 (W 0.0321335) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.04032 ± 0.00602742 (W 0.0040439) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.05116 ± 0.00290104 (W 0.00348389) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.60518 ± 0.0107746 (W 0.00655487) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.62794 ± 0.00532319 (W 0.00381774) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 18.2639 ± 0.40152 (W 0.0298075) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 18.3947 ± 0.2986 (W 0.0141389) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.212263 ± 0.00147291 (W 0.000750109) | 0.269632 ± 0.00235773 (W 0.0008925) | 0.459655 ± 0.00399173 (W 0.00285845) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.270292 ± 0.00219537 (W 0.00187364) | 0.31946 ± 0.00119549 (W 0.00128761) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.19985 ± 0.0025353 (W 0.00181827) | 1.24065 ± 0.00158119 (W 0.00191239) | 2.3474 ± 0.00522179 (W 0.00587632) | · | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 1.49085 ± 0.00891984 (W 0.00283427) | 1.52497 ± 0.00532682 (W 0.00340228) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.45644 ± 0.158061 (W 0.0129524) | 7.90153 ± 0.0189975 (W 0.0122396) | 18.0886 ± 0.0563774 (W 0.0191769) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | 🔵 colmat 2.43× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 8.6293 ± 0.0263822 (W 0.0118844) | 8.67086 ± 0.0225801 (W 0.0153962) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.041268 ± 0.000180888 (W 6.44461e-05) | 0.067418 ± 0.000194679 (W 0.000156289) | 0.074448 ± 0.000456586 (W 0.000136859) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044108 ± 0.000129642 (W 9.42406e-05) | 0.070817 ± 0.000176315 (W 5.91202e-05) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 5.70268 ± 0.0329098 (W 0.0115311) | 5.94137 ± 0.0794088 (W 0.00576806) | 9.64459 ± 0.0721795 (W 0.00854935) | · | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.4288 ± 0.0104255 (W 0.00675606) | 6.82812 ± 0.0224711 (W 0.00408184) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.602101 ± 0.0017762 (W 0.00164738) | 0.665579 ± 0.00332405 (W 0.00204585) | 0.934661 ± 0.00472025 (W 0.00309123) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.773505 ± 0.0043635 (W 0.00332697) | 0.878542 ± 0.00353887 (W 0.00263991) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.473155 ± 0.0024319 (W 0.00138133) | 0.499814 ± 0.000953939 (W 0.00134371) | 0.892052 ± 0.0102658 (W 0.00299046) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.581641 ± 0.0014597 (W 0.00214998) | 0.62858 ± 0.00373017 (W 0.00295029) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.81268 ± 0.0165739 (W 0.00337196) | 2.90125 ± 0.0134299 (W 0.00245201) | 5.40456 ± 0.0584626 (W 0.00733266) | · | 🔵 colmat 1.92× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 3.1899 ± 0.00622113 (W 0.00572777) | 3.38941 ± 0.019863 (W 0.00468048) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.242352 ± 0.000605208 (W 0.00113641) | - | 0.438796 ± 0.00435693 (W 0.00124304) | - | 🔵 colmat 1.81× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.11764 ± 0.00235297 (W 0.00136151) | - | 1.79717 ± 0.0038988 (W 0.00472731) | - | 🔵 colmat 1.61× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 6.64192 ± 0.0119788 (W 0.00834256) | - | 13.0364 ± 0.02891 (W 0.0168723) | - | 🔵 colmat 1.96× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063538 ± 0.000119304 (W 0.000146219) | - | 0.070148 ± 0.000265016 (W 0.00010757) | - | 🔵 colmat 1.10× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.18613 ± 0.0468513 (W 0.00619967) | - | 7.84118 ± 0.0122574 (W 0.00880158) | - | 🔵 colmat 1.51× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.757476 ± 0.00384093 (W 0.00178288) | - | 0.98212 ± 0.00598409 (W 0.00143031) | - | 🔵 colmat 1.30× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.477345 ± 0.0035664 (W 0.00131876) | - | 0.905531 ± 0.0111167 (W 0.00110735) | - | 🔵 colmat 1.90× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.51251 ± 0.00280434 (W 0.00906734) | - | 4.08679 ± 0.0221712 (W 0.00570217) | - | 🔵 colmat 1.63× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.222983 ± 0.00182352 (W 0.00110673) | - | 0.527803 ± 0.00306561 (W 0.00214659) | - | 🔵 colmat 2.37× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.09596 ± 0.0035408 (W 0.00220096) | - | 2.47318 ± 0.0241115 (W 0.00520843) | - | 🔵 colmat 2.26× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.47508 ± 0.0273597 (W 0.0135144) | - | 18.7716 ± 0.109079 (W 0.0776655) | - | 🔵 colmat 2.51× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.060938 ± 0.000155242 (W 0.000117172) | - | 0.077798 ± 0.000306187 (W 9.39111e-05) | - | 🔵 colmat 1.28× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.00728 ± 0.0126287 (W 0.00880781) | - | 5.9493 ± 0.110907 (W 0.0132147) | - | 🔵 colmat 1.98× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.308051 ± 0.000211093 (W 0.00162915) | - | 0.597751 ± 0.00392011 (W 0.00207618) | - | 🔵 colmat 1.94× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.31684 ± 0.00100381 (W 0.00110569) | - | 0.819504 ± 0.0122166 (W 0.00187117) | - | 🔵 colmat 2.59× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.80476 ± 0.0359724 (W 0.00498875) | - | 4.04034 ± 0.0224985 (W 0.0135297) | - | 🔵 colmat 2.24× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.256532 ± 0.000240563 (W 0.00126949) | - | 0.535613 ± 0.00117784 (W 0.00230351) | - | 🔵 colmat 2.09× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.16626 ± 0.0063517 (W 0.00291074) | - | 2.41257 ± 0.0143607 (W 0.00539471) | - | 🔵 colmat 2.07× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 7.96456 ± 0.019946 (W 0.00653343) | - | 18.3774 ± 0.115474 (W 0.0288956) | - | 🔵 colmat 2.31× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.069918 ± 0.000145661 (W 0.000883332) | - | 0.078877 ± 0.000184825 (W 0.000163268) | - | 🔵 colmat 1.13× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.39475 ± 0.0100795 (W 0.00807736) | - | 5.90205 ± 0.0472422 (W 0.0255421) | - | 🔵 colmat 1.74× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.355449 ± 0.00201063 (W 0.00104555) | - | 0.6203 ± 0.000550488 (W 0.0011467) | - | 🔵 colmat 1.75× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.349559 ± 0.000803389 (W 0.00145775) | - | 0.813664 ± 0.00426019 (W 0.00127502) | - | 🔵 colmat 2.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.91873 ± 0.00851055 (W 0.00671201) | - | 3.92421 ± 0.100864 (W 0.00893121) | - | 🔵 colmat 2.05× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.229843 ± 0.00031 (W 0.000914532) | 0.227903 ± 0.000920344 (W 0.000978777) | 0.280232 ± 0.00121993 (W 0.000903288) | · | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 1.53997 ± 0.00803685 (W 0.00146248) | 1.53887 ± 0.00325161 (W 0.00199352) | 1.51868 ± 0.00401613 (W 0.00275501) | · | · |  |
| `qp3/n512/b1` | 12.0382 ± 0.0949658 (W 0.0100583) | 12.017 ± 0.0681495 (W 0.0148967) | 12.4083 ± 0.0694407 (W 0.0975968) | · | · |  |
| `qp3/n64/b1` | 0.042579 ± 0.000428525 (W 0.000132745) | 0.040788 ± 0.000783454 (W 5.50473e-05) | 0.052398 ± 0.000180093 (W 0.000183576) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 8.00783 ± 0.0290511 (W 0.00531955) | 7.99383 ± 0.0102692 (W 0.00546315) | 6.80689 ± 0.0258952 (W 0.0162222) | · | 🔴 colmat 1.18× slower than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 0.63829 ± 0.00106547 (W 0.00158585) | 0.63086 ± 0.00116307 (W 0.00124903) | 0.570472 ± 0.00127786 (W 0.00106495) | · | 🔴 colmat 1.12× slower than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.506324 ± 0.0193961 (W 0.00100008) | 0.499125 ± 0.00303206 (W 0.00121542) | 0.531663 ± 0.000295127 (W 0.00134999) | · | · | `!` between-start range over 5% |
| `qp3/512x256/b1` | 3.63224 ± 0.00641398 (W 0.00766648) | 3.62618 ± 0.0226852 (W 0.0032959) | 3.30912 ± 0.0192111 (W 0.00487551) | · | 🔴 colmat 1.10× slower than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.33777 ± 0.0134253 (W 0.00487521) | - | 1.60603 ± 0.00715097 (W 0.00422533) | - | 🔵 colmat 1.20× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.91067 ± 0.00571622 (W 0.00568029) | - | 2.05846 ± 0.00240333 (W 0.00564071) | - | 🔵 colmat 1.08× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.40946 ± 0.0123075 (W 0.0213367) | - | 9.82735 ± 0.0801517 (W 0.0156971) | - | 🔵 colmat 1.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.5229 ± 0.0625378 (W 0.0148395) | - | 11.6337 ± 0.157807 (W 0.013314) | - | 🔵 colmat 1.22× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 49.9831 ± 0.233008 (W 0.0871339) | - | 80.0789 ± 1.39063 (W 0.29541) | - | 🔵 colmat 1.60× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 57.7052 ± 0.267431 (W 0.101095) | - | 86.4398 ± 0.960916 (W 0.192972) | - | 🔵 colmat 1.50× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.306881 ± 0.00218148 (W 0.00118713) | - | 0.31391 ± 0.00107686 (W 0.000918831) | - | · | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.452175 ± 0.00609963 (W 0.000998376) | - | 0.442246 ± 0.00210048 (W 0.00119865) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.2617 ± 0.0334756 (W 0.0133049) | - | 23.0785 ± 0.28637 (W 0.0119298) | - | 🔵 colmat 1.62× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 16.4085 ± 0.0175129 (W 0.0188515) | - | 24.9196 ± 0.530993 (W 0.0188697) | - | 🔵 colmat 1.52× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.01122 ± 0.00388342 (W 0.00211018) | - | 1.80339 ± 0.00655402 (W 0.00249774) | - | 🔵 colmat 1.78× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.16675 ± 0.00443065 (W 0.00336679) | - | 1.93015 ± 0.00333317 (W 0.00121246) | - | 🔵 colmat 1.65× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.8717 ± 0.00540169 (W 0.0047908) | - | 2.82045 ± 0.0234103 (W 0.00466459) | - | 🔵 colmat 1.51× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.48434 ± 0.00915975 (W 0.00350586) | - | 3.26651 ± 0.0127458 (W 0.00781188) | - | 🔵 colmat 1.31× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 10.5577 ± 0.0293212 (W 0.018067) | - | 16.6262 ± 0.0704037 (W 0.0197631) | - | 🔵 colmat 1.57× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.6342 ± 0.0158742 (W 0.0212527) | - | 18.6123 ± 0.066828 (W 0.0161073) | - | 🔵 colmat 1.47× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.11286 ± 0.0126288 (W 0.00432932) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.12763 ± 0.00308633 (W 0.00561598) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.898 ± 0.246876 (W 0.00851221) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.9841 ± 0.252409 (W 0.0176034) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 126.019 ± 0.897059 (W 0.426002) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 126.71 ± 1.16917 (W 0.534047) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.365998 ± 0.00132438 (W 0.00124463) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.368368 ± 0.00177553 (W 0.00128551) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 21.3966 ± 0.0827991 (W 0.0193419) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 22.5275 ± 0.66317 (W 0.254882) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.00104 ± 0.00325303 (W 0.00233094) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.01417 ± 0.00493397 (W 0.00204748) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.60641 ± 0.0116028 (W 0.0029662) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.64397 ± 0.0114675 (W 0.00442629) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 18.5684 ± 0.0829727 (W 0.0195976) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 18.7655 ± 0.0727314 (W 0.0177724) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.669269 ± 0.0017429 (W 0.00133943) | 0.9534 ± 0.00189991 (W 0.00127885) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.806065 ± 0.00295594 (W 0.00208614) | 0.887152 ± 0.00129137 (W 0.00141274) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.28873 ± 0.0622902 (W 0.0104514) | 6.00333 ± 0.0855846 (W 0.00962898) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.77742 ± 0.0098078 (W 0.00457717) | 5.12799 ± 0.134923 (W 0.00773755) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |
| `qr/n512/b1` | 27.4586 ± 0.0224184 (W 0.0117187) | 34.5501 ± 0.10327 (W 0.024271) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 28.2301 ± 0.162263 (W 0.0138249) | 30.5363 ± 0.0698635 (W 0.0130414) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156165 ± 0.000407717 (W 0.000575647) | 0.227692 ± 0.000213854 (W 0.00093997) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.143336 ± 0.00122042 (W 0.00113567) | 0.193963 ± 0.000714731 (W 0.001355) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 21.4304 ± 0.111312 (W 0.022973) | 32.8406 ± 0.0576146 (W 0.027286) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 21.7271 ± 0.069967 (W 0.0149789) | 24.0636 ± 0.119881 (W 0.00750239) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.99356 ± 0.0165025 (W 0.00451592) | 3.05936 ± 0.105578 (W 0.0107105) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.30034 ± 0.0261368 (W 0.00306085) | 2.44894 ± 0.0124756 (W 0.0041636) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.59524 ± 0.0040906 (W 0.00356729) | 2.05185 ± 0.0018823 (W 0.0018438) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.77704 ± 0.00532708 (W 0.00337174) | 1.87915 ± 0.0078725 (W 0.00399165) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 9.83837 ± 0.0242216 (W 0.0058064) | 17.3562 ± 1.41322 (W 0.0112088) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 10.3201 ± 0.0432932 (W 0.00939791) | 11.4432 ± 0.00774415 (W 0.00516766) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.62064 ± 0.00151 (W 0.00143471) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 3.76067 ± 0.0738761 (W 0.00438791) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 22.6761 ± 0.046351 (W 0.105514) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.144966 ± 0.000388382 (W 0.000904928) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.5612 ± 0.0400278 (W 0.192716) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.80156 ± 0.0110794 (W 0.00472594) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.37392 ± 0.00612137 (W 0.00193964) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.8561 ± 0.0247928 (W 0.00461875) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.566392 ± 0.00216237 (W 0.00128802) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 3.46357 ± 0.0130795 (W 0.00224245) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 21.2567 ± 0.0476605 (W 0.00942285) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.100497 ± 0.000355894 (W 0.000106251) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.88073 ± 0.0535417 (W 0.00398972) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.05211 ± 0.00604729 (W 0.00131758) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.989209 ± 0.00112281 (W 0.00145032) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.67693 ± 0.064646 (W 0.00427453) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.657419 ± 0.00151767 (W 0.00133031) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 3.63194 ± 0.0198731 (W 0.00338324) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 22.0533 ± 0.0248584 (W 0.0161454) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.151046 ± 0.000397304 (W 0.000616466) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.0593 ± 0.0123363 (W 0.00437119) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.06048 ± 0.00196403 (W 0.00160069) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.04081 ± 0.00295781 (W 0.000892611) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.75856 ± 0.0165127 (W 0.00344575) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.523603 ± 0.00325042 (W 0.00141957) | 9.0033 ± 0.0187597 (W 0.0125546) | - | 🔵 colmat 17.19× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 3.58295 ± 0.0540052 (W 0.00478054) | 73.4708 ± 0.780742 (W 0.0781218) | - | 🔵 colmat 20.51× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 27.2564 ± 0.215348 (W 0.0966798) | 633.795 ± 30.4872 (W 1.90638) | - | 🔵 colmat 23.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.094157 ± 0.000671739 (W 0.000784128) | 1.19638 ± 0.00123176 (W 0.00100803) | - | 🔵 colmat 12.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 20.1292 ± 0.186676 (W 0.236738) | 382.437 ± 1.21572 (W 0.125325) | - | 🔵 colmat 19.00× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 1.536 ± 0.00761978 (W 0.00205182) | 26.7234 ± 0.333328 (W 0.0252981) | - | 🔵 colmat 17.40× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 1.19682 ± 0.00447522 (W 0.00228811) | 22.1549 ± 0.0828927 (W 0.0164846) | - | 🔵 colmat 18.51× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 8.34579 ± 0.0839283 (W 0.00681423) | 204.575 ± 0.427333 (W 0.489335) | - | 🔵 colmat 24.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.62247 ± 0.0152401 (W 0.00395399) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.18624 ± 0.00585109 (W 0.00526695) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 16.6398 ± 0.5224 (W 0.0433569) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 19.3058 ± 0.478924 (W 0.0332105) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 114.246 ± 0.309353 (W 0.126745) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 121.293 ± 0.26007 (W 0.187404) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.516354 ± 0.000468718 (W 0.00151182) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.655569 ± 0.000572547 (W 0.00197585) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 42.9991 ± 0.57824 (W 0.0497699) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 45.0255 ± 0.456791 (W 0.0366813) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.79454 ± 0.0110399 (W 0.00235808) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.94274 ± 0.020168 (W 0.00152871) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.33052 ± 0.00445224 (W 0.00184062) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.91422 ± 0.0136213 (W 0.00410661) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 28.0177 ± 0.91988 (W 0.0534522) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 30.0065 ± 0.0359185 (W 0.0529233) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.52173 ± 0.0274447 (W 0.00741344) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.52866 ± 0.0262687 (W 0.00390457) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 48.8865 ± 0.186313 (W 0.0241982) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 48.7621 ± 0.231006 (W 0.0297957) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 332.444 ± 0.32427 (W 0.117643) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 332.587 ± 0.656822 (W 0.080591) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.06033 ± 0.00511522 (W 0.000872084) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.06522 ± 0.00352512 (W 0.00135066) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 72.0255 ± 0.10962 (W 0.58693) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 72.5613 ± 1.66574 (W 0.585329) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.99287 ± 0.0168988 (W 0.00216615) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 3.00127 ± 0.016159 (W 0.00249814) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.03306 ± 0.0332744 (W 0.0034938) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.06017 ± 0.0436002 (W 0.0125977) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 57.7355 ± 0.931199 (W 0.373009) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 57.6438 ± 1.02044 (W 0.103201) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.661419 ± 0.00602334 (W 0.00139945) | 0.752397 ± 0.00466566 (W 0.00105555) | 1.13697 ± 0.00686684 (W 0.00380108) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.787785 ± 0.0020665 (W 0.00216307) | 0.864462 ± 0.00685543 (W 0.00200715) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.13037 ± 0.00985248 (W 0.00285768) | 4.25575 ± 0.0100549 (W 0.00457361) | 6.78877 ± 0.0211643 (W 0.00931483) | · | 🔵 colmat 1.64× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 4.70469 ± 0.0198533 (W 0.00364715) | 4.86212 ± 0.0139613 (W 0.00367781) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9458 ± 0.036604 (W 0.0116976) | 26.5379 ± 0.0688454 (W 0.0212275) | 41.2647 ± 0.115553 (W 0.0211853) | · | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 27.9444 ± 0.0718021 (W 0.0110809) | 28.742 ± 0.0585159 (W 0.0172744) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.120136 ± 0.000130128 (W 0.000829066) | 0.172345 ± 0.000432135 (W 0.000855074) | 0.188544 ± 0.00088476 (W 0.00109931) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.142955 ± 0.0021053 (W 0.00141838) | 0.192064 ± 0.00135611 (W 0.00120936) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 19.8614 ± 0.0209309 (W 0.0242106) | 20.3226 ± 0.103685 (W 0.00641319) | 28.5639 ± 0.0905706 (W 0.029802) | · | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `qr/1024x256/b1 [api-inclusive]` | 21.3831 ± 0.063662 (W 0.0169077) | 22.1444 ± 0.0939254 (W 0.016579) | - | · | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.83258 ± 0.00894897 (W 0.00240945) | 1.95344 ± 0.0126172 (W 0.0032225) | 2.57106 ± 0.00387947 (W 0.00295225) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.20223 ± 0.00973468 (W 0.00271699) | 2.36168 ± 0.00898865 (W 0.00355424) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.51904 ± 0.00526215 (W 0.00229279) | 1.58028 ± 0.00495927 (W 0.00165362) | 2.35052 ± 0.00448241 (W 0.00296027) | · | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 1.75188 ± 0.00454992 (W 0.00204988) | 1.83208 ± 0.000500317 (W 0.00219805) | - | · | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 9.27251 ± 0.0273069 (W 0.00414013) | 9.55335 ± 0.0323744 (W 0.00376351) | 13.8607 ± 0.0169834 (W 0.00873279) | · | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 10.154 ± 0.0196575 (W 0.0108689) | 10.5679 ± 0.0311513 (W 0.00939281) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.659988 ± 0.000762089 (W 0.00192127) | - | 0.859963 ± 0.00101211 (W 0.00189361) | - | 🔵 colmat 1.30× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 3.63234 ± 0.0303475 (W 0.00340241) | - | 5.11962 ± 0.0083212 (W 0.0059133) | - | 🔵 colmat 1.41× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 22.0357 ± 0.084528 (W 0.0114033) | - | 31.6493 ± 0.0961704 (W 0.0250847) | - | 🔵 colmat 1.44× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.150955 ± 0.000380832 (W 0.000985174) | - | 0.158935 ± 0.000511762 (W 0.000748151) | - | 🔵 colmat 1.05× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.6518 ± 0.0725625 (W 0.00689192) | - | 22.2786 ± 0.0407185 (W 0.0152736) | - | 🔵 colmat 1.34× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 2.05041 ± 0.0155583 (W 0.00158157) | - | 2.2686 ± 0.0162017 (W 0.00582567) | - | 🔵 colmat 1.11× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.44777 ± 0.00230003 (W 0.00251139) | - | 1.77139 ± 0.00422586 (W 0.00155254) | - | 🔵 colmat 1.22× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.91667 ± 0.015562 (W 0.00433633) | - | 10.5322 ± 0.038808 (W 0.00372782) | - | 🔵 colmat 1.33× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.575112 ± 0.00155792 (W 0.00124963) | - | 1.40662 ± 0.00901987 (W 0.00400021) | - | 🔵 colmat 2.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 3.43728 ± 0.00701455 (W 0.00221717) | - | 9.07442 ± 0.0694628 (W 0.0185382) | - | 🔵 colmat 2.64× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 21.8144 ± 0.0292482 (W 0.0160531) | - | 50.5883 ± 0.374064 (W 0.28678) | - | 🔵 colmat 2.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.133686 ± 0.00073945 (W 0.000840684) | - | 0.162015 ± 0.000537246 (W 0.000753981) | - | 🔵 colmat 1.21× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.81955 ± 0.237006 (W 0.00839098) | - | 18.1129 ± 0.115281 (W 0.0230418) | - | 🔵 colmat 1.84× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.01927 ± 0.00179972 (W 0.00863038) | - | 1.35141 ± 0.00450164 (W 0.00401444) | - | 🔵 colmat 1.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.975369 ± 0.00778258 (W 0.00114967) | - | 2.14895 ± 0.00140011 (W 0.0045837) | - | 🔵 colmat 2.20× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.53979 ± 0.0328662 (W 0.00295725) | - | 11.9331 ± 0.0285377 (W 0.0215714) | - | 🔵 colmat 2.15× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.6195 ± 0.00138695 (W 0.00123682) | - | 1.33947 ± 0.00744714 (W 0.00710905) | - | 🔵 colmat 2.16× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 3.52022 ± 0.00678288 (W 0.00276099) | - | 8.99115 ± 0.0195774 (W 0.0177422) | - | 🔵 colmat 2.55× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 22.415 ± 0.0946315 (W 0.0111709) | - | 51.4894 ± 0.320108 (W 0.0340319) | - | 🔵 colmat 2.30× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.144295 ± 0.000284312 (W 0.00104758) | - | 0.164504 ± 0.00320272 (W 0.000655855) | - | 🔵 colmat 1.14× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.3446 ± 0.0423531 (W 0.0061212) | - | 17.9301 ± 0.109276 (W 0.0224595) | - | 🔵 colmat 1.73× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.08591 ± 0.00944326 (W 0.000996619) | - | 1.35822 ± 0.00518953 (W 0.00397269) | - | 🔵 colmat 1.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.00075 ± 0.00102841 (W 0.000869482) | - | 2.0598 ± 0.013962 (W 0.00559225) | - | 🔵 colmat 2.06× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.78149 ± 0.00440502 (W 0.00343678) | - | 11.8937 ± 0.145334 (W 0.0182748) | - | 🔵 colmat 2.06× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.506864 ± 0.000945653 (W 0.00233558) | 0.506653 ± 0.00492527 (W 0.00126567) | 0.599841 ± 0.00322768 (W 0.00111138) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 3.4013 ± 0.0332093 (W 0.00279659) | 3.40446 ± 0.0211111 (W 0.00392969) | 3.60342 ± 0.0399178 (W 0.004313) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 26.0689 ± 0.108127 (W 0.0110165) | 25.9757 ± 0.169373 (W 0.0440947) | 24.233 ± 0.321422 (W 0.0519601) | · | 🔴 colmat 1.08× slower than `lapack-openblas` |  |
| `qp3/n64/b1` | 0.086807 ± 0.000418438 (W 0.000772009) | 0.085817 ± 0.00123089 (W 9.86778e-05) | 0.109337 ± 0.000865332 (W 0.000195781) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 18.8873 ± 0.0473152 (W 0.0114208) | 18.9338 ± 0.0426419 (W 0.00883845) | 15.8678 ± 0.0348353 (W 0.00970992) | · | 🔴 colmat 1.19× slower than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 1.50313 ± 0.00455829 (W 0.00413541) | 1.50145 ± 0.00765193 (W 0.00272497) | 1.28762 ± 0.00743256 (W 0.00146958) | · | 🔴 colmat 1.17× slower than `lapack-openblas` |  |
| `qp3/256x128/b1` | 1.11496 ± 0.00349504 (W 0.00182816) | 1.11264 ± 0.00733587 (W 0.00147798) | 1.15134 ± 0.00338178 (W 0.0011165) | · | · |  |
| `qp3/512x256/b1` | 8.24328 ± 0.20443 (W 0.00935415) | 8.14472 ± 0.158562 (W 0.00920859) | 7.55547 ± 0.0806301 (W 0.0178541) | · | 🔴 colmat 1.09× slower than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.57897 ± 0.00829441 (W 0.00332784) | - | 3.77749 ± 0.0158764 (W 0.00749534) | - | 🔵 colmat 1.46× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.16894 ± 0.00784252 (W 0.00219803) | - | 4.24081 ± 0.0089348 (W 0.00499671) | - | 🔵 colmat 1.34× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 16.8231 ± 0.335677 (W 0.0397404) | - | 24.4929 ± 0.271466 (W 0.0326972) | - | 🔵 colmat 1.46× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 18.3549 ± 0.36183 (W 0.0249455) | - | 26.5991 ± 0.0933198 (W 0.0271489) | - | 🔵 colmat 1.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 112.041 ± 0.384995 (W 0.187785) | - | 154.56 ± 1.56505 (W 0.8766) | - | 🔵 colmat 1.38× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 119.662 ± 0.158494 (W 0.179108) | - | 167.337 ± 1.04794 (W 0.115028) | - | 🔵 colmat 1.40× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.511374 ± 0.00214074 (W 0.00146786) | - | 0.617 ± 0.00215362 (W 0.00116961) | - | 🔵 colmat 1.21× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.656869 ± 0.00169048 (W 0.00120185) | - | 0.748146 ± 0.00363115 (W 0.000706569) | - | 🔵 colmat 1.14× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 40.8356 ± 0.938312 (W 0.0722054) | - | 65.133 ± 0.373211 (W 0.2166) | - | 🔵 colmat 1.60× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 43.0289 ± 0.809914 (W 0.0311023) | - | 66.944 ± 0.139322 (W 0.0695383) | - | 🔵 colmat 1.56× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.71143 ± 0.016461 (W 0.00393743) | - | 5.269 ± 0.0112556 (W 0.00331592) | - | 🔵 colmat 1.94× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.84943 ± 0.01777 (W 0.00393475) | - | 5.40113 ± 0.00694134 (W 0.00856217) | - | 🔵 colmat 1.90× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.28499 ± 0.0124619 (W 0.00444723) | - | 7.02458 ± 0.0290496 (W 0.0149683) | - | 🔵 colmat 1.64× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.86343 ± 0.0060588 (W 0.00658239) | - | 7.43803 ± 0.0183808 (W 0.00583557) | - | 🔵 colmat 1.53× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 27.9836 ± 0.0519397 (W 0.0389038) | - | 42.2707 ± 0.343866 (W 0.0166085) | - | 🔵 colmat 1.51× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 30.0113 ± 0.506247 (W 0.039508) | - | 44.5711 ± 0.249366 (W 0.0567051) | - | 🔵 colmat 1.49× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.54592 ± 0.01825 (W 0.00540843) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.59132 ± 0.0180522 (W 0.0114996) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 48.3151 ± 0.401298 (W 0.0311525) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 49.0208 ± 0.229705 (W 0.0927739) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 337.76 ± 0.388654 (W 0.0973319) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 338.293 ± 1.56911 (W 0.556534) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.06887 ± 0.0043496 (W 0.000890463) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.07184 ± 0.00351947 (W 0.000695342) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 67.1787 ± 0.698954 (W 0.114817) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 68.0254 ± 0.741941 (W 0.0249816) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.93103 ± 0.00474047 (W 0.00251577) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.95824 ± 0.00483089 (W 0.00101708) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.11307 ± 0.0182837 (W 0.0044204) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.17702 ± 0.0328242 (W 0.00684284) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 56.8363 ± 0.383116 (W 0.192712) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 57.4847 ± 0.319697 (W 0.172023) | - | - | - | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `a8a9fbfc7bd5fbb4dddf4f041e9d6157944c5f19ff80eb44c3c903ab44973a54`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/upstream-faer --label evo2-ql-polar-openblas-j1936 --reps 5 --aa 3 --prime-ms 250 --threads 1 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T150849Z-evo2-ql-polar-openblas-j1936/`

**What was measured**

The `colmat QL/RQ, LQ, column-pivoted QR and polar (SVD, QDWH), with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-ql-polar.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2954547 kHz, mean 2975299.884 kHz, median 2977086.5 kHz; max 47 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 630 sample(s))
</details>

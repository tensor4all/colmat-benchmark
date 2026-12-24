# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T15:31:40.823869Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.79%, worst 23.70% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 21 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.25%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.199714 ± 0.000794852 (W 0.00119767) | 0.550173 ± 0.00241687 (W 0.00356255) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.250172 ± 0.00161583 (W 0.00168232) | 0.412327 ± 0.003601 (W 0.00182425) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.608681 ± 0.00115761 (W 0.00135612) | 2.209 ± 0.00785336 (W 0.0150804) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.920183 ± 0.00417205 (W 0.00429836) | 1.40932 ± 0.0105332 (W 0.00367093) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.35341 ± 0.0281434 (W 0.00555733) | 14.187 ± 0.0708381 (W 0.0590145) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.15687 ± 0.030821 (W 0.00867148) | 6.92987 ± 0.406573 (W 1.03066) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.049588 ± 0.000523737 (W 0.000433683) | 0.157285 ± 0.000624348 (W 0.000710232) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.045978 ± 0.0002255 (W 0.000172636) | 0.120346 ± 0.0019299 (W 0.000561223) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.4584 ± 0.00471618 (W 0.00465058) | 12.6207 ± 0.041711 (W 0.157038) | - | 🔵 colmat 5.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 3.2748 ± 0.0357693 (W 0.00538929) | 4.44665 ± 0.0990113 (W 0.0698444) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.449306 ± 0.00068661 (W 0.00222206) | 2.06223 ± 0.0866816 (W 0.0747116) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.650121 ± 0.00388293 (W 0.0029827) | 0.693179 ± 0.0238529 (W 0.0204568) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.33809 ± 0.000844334 (W 0.00114536) | 1.05021 ± 0.0020588 (W 0.00619558) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.451766 ± 0.00103365 (W 0.00209013) | 0.556043 ± 0.00450872 (W 0.00727164) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.27367 ± 0.00484018 (W 0.00263314) | 5.74821 ± 0.0543198 (W 0.0341126) | - | 🔵 colmat 4.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.74844 ± 0.00419484 (W 0.00258172) | 2.09174 ± 0.0270176 (W 0.0460307) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.193234 ± 0.00226147 (W 0.00160999) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.591601 ± 0.00118895 (W 0.00187874) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.88815 ± 0.00330712 (W 0.00583836) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.046558 ± 0.000426705 (W 0.000299617) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.18609 ± 0.00836344 (W 0.00527843) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.459656 ± 0.000580201 (W 0.000975602) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.33645 ± 0.00133742 (W 0.00179106) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.17415 ± 0.027473 (W 0.00297404) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.155205 ± 0.000190351 (W 0.00034897) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.518954 ± 0.00159676 (W 0.00139906) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 2.41195 ± 0.00697426 (W 0.00313146) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036999 ± 0.000624244 (W 5.47832e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.06716 ± 0.0016376 (W 0.0027218) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.143146 ± 0.000659227 (W 0.000210096) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.214134 ± 0.000509569 (W 0.00133401) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.765587 ± 0.00044238 (W 0.000666055) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.198164 ± 0.000321492 (W 0.00141394) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.604422 ± 0.00148454 (W 0.00167373) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.77698 ± 0.00512641 (W 0.005614) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.064218 ± 0.00012741 (W 0.000169204) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.15676 ± 0.00405693 (W 0.00479067) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.140245 ± 0.000749914 (W 0.000316603) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.232763 ± 0.000198578 (W 0.00102438) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.846113 ± 0.000545846 (W 0.00254509) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.213743 ± 0.00236644 (W 0.00155774) | 8.32048 ± 0.000928239 (W 0.00369664) | - | 🔵 colmat 38.93× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.875653 ± 0.000320052 (W 0.00378784) | 64.9004 ± 0.0626402 (W 0.061226) | - | 🔵 colmat 74.12× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 4.13516 ± 0.026038 (W 0.00429733) | 552.178 ± 20.979 (W 2.60557) | - | 🔵 colmat 133.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.048729 ± 0.000621796 (W 7.65003e-05) | 1.11614 ± 0.000557199 (W 0.00126459) | - | 🔵 colmat 22.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.86913 ± 0.00803269 (W 0.00376655) | 371.686 ± 0.868679 (W 0.41664) | - | 🔵 colmat 129.55× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.409948 ± 0.00316874 (W 0.00236484) | 24.5274 ± 0.0516708 (W 0.0484778) | - | 🔵 colmat 59.83× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.367099 ± 0.00150736 (W 0.00190175) | 20.3758 ± 0.0169236 (W 0.0238522) | - | 🔵 colmat 55.50× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.53986 ± 0.00789688 (W 0.00381292) | 159.898 ± 2.18302 (W 0.103384) | - | 🔵 colmat 103.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.97039 ± 0.00364257 (W 0.00239311) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39884 ± 0.00492841 (W 0.00442429) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.23216 ± 0.0159946 (W 0.00599184) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.7458 ± 0.00767835 (W 0.0120962) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 22.2209 ± 0.035885 (W 0.0191157) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 27.7008 ± 0.0337553 (W 0.0102903) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.251422 ± 0.00537808 (W 0.00107279) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.372658 ± 0.000283755 (W 0.000953551) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 7.79386 ± 0.0356661 (W 0.00909345) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 9.37086 ± 0.0470791 (W 0.00995197) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.751858 ± 0.00455722 (W 0.0037751) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.896923 ± 0.00546146 (W 0.00589586) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.33183 ± 0.0104492 (W 0.00438225) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.76864 ± 0.00173363 (W 0.00533351) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.97213 ± 0.113742 (W 0.0124832) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 7.56208 ± 0.178415 (W 0.00795571) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.39304 ± 0.00742765 (W 0.00622659) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.4105 ± 0.000878638 (W 0.00438764) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.37685 ± 0.013417 (W 0.0133223) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.40369 ± 0.00465713 (W 0.0141315) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 47.7386 ± 0.343004 (W 0.106944) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 46.5339 ± 0.73181 (W 0.027533) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.35357 ± 0.00146042 (W 0.00119962) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.359359 ± 0.00297616 (W 0.0018258) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 10.1525 ± 0.148011 (W 0.0126034) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 9.94993 ± 0.0368434 (W 0.0187945) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.821995 ± 0.00654921 (W 0.0045944) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.836944 ± 0.010014 (W 0.00309329) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.74586 ± 0.00837364 (W 0.00719077) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.77363 ± 0.00522418 (W 0.0029879) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 8.04822 ± 0.0681309 (W 0.0171355) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 7.99459 ± 0.0174919 (W 0.00954902) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.168845 ± 4.58258e-05 (W 0.000896774) | 0.3375 ± 0.00225003 (W 0.00155251) | 0.481215 ± 0.0011011 (W 0.00166575) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.235613 ± 0.000921159 (W 0.00138934) | 0.400327 ± 0.00376274 (W 0.00149594) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.559632 ± 0.00195865 (W 0.00134546) | 1.00823 ± 0.005167 (W 0.0033833) | 1.94003 ± 0.015631 (W 0.00450796) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.47× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 0.866043 ± 0.00179847 (W 0.00224754) | 1.30783 ± 0.0075661 (W 0.00502931) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.7417 ± 0.0072995 (W 0.00331234) | 3.64744 ± 0.00423464 (W 0.00985163) | 13.353 ± 0.0456847 (W 0.0334345) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 4.87× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 3.93481 ± 0.0150847 (W 0.00673933) | 4.57251 ± 0.558318 (W 0.0132829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.038309 ± 0.00047606 (W 0.000273675) | 0.114246 ± 0.000627309 (W 0.000990305) | 0.076638 ± 0.000365541 (W 0.000389608) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042179 ± 0.000258554 (W 0.000162672) | 0.117836 ± 0.000663044 (W 0.000652065) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.21805 ± 0.0147787 (W 0.00386936) | 3.21855 ± 0.0153025 (W 0.010198) | 6.77244 ± 0.0346842 (W 0.0139238) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-openblas` |  |
| `qr/1024x256/b1 [api-inclusive]` | 3.05865 ± 0.0222619 (W 0.00630604) | 3.49407 ± 0.0225541 (W 0.0832194) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.403918 ± 0.00299001 (W 0.00236152) | 0.610992 ± 0.003036 (W 0.00394157) | 0.888342 ± 0.00317409 (W 0.0026183) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.584212 ± 0.00192482 (W 0.00286119) | 0.679219 ± 0.0215762 (W 0.0183603) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.305191 ± 0.00159303 (W 0.00167198) | 0.503325 ± 0.00289542 (W 0.0024629) | 0.9463 ± 0.00435246 (W 0.00134523) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.425027 ± 0.00276596 (W 0.00186681) | 0.548974 ± 0.015248 (W 0.0126088) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.16172 ± 0.00465674 (W 0.00186091) | 1.7043 ± 0.00856281 (W 0.0047036) | 4.16469 ± 0.00854126 (W 0.00926056) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.63571 ± 0.00496863 (W 0.00285861) | 1.78589 ± 0.049267 (W 0.0403003) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.197214 ± 0.00101165 (W 0.00102583) | - | 0.472666 ± 0.00172694 (W 0.00156621) | - | 🔵 colmat 2.40× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.603831 ± 0.00192308 (W 0.00133964) | - | 1.6917 ± 0.00881219 (W 0.00291924) | - | 🔵 colmat 2.80× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 2.77466 ± 0.00520989 (W 0.0044122) | - | 10.845 ± 0.106503 (W 0.0125832) | - | 🔵 colmat 3.91× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063808 ± 0.000178979 (W 0.000142373) | - | 0.067817 ± 5.55908e-05 (W 8.47125e-05) | - | 🔵 colmat 1.06× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.65458 ± 0.00517725 (W 0.00466375) | - | 7.47501 ± 0.103635 (W 0.013893) | - | 🔵 colmat 2.82× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.589182 ± 0.000515821 (W 0.000856743) | - | 1.26629 ± 0.00378343 (W 0.00130659) | - | 🔵 colmat 2.15× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.35214 ± 0.000624073 (W 0.0013536) | - | 1.10466 ± 0.0104759 (W 0.00144582) | - | 🔵 colmat 3.14× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.32291 ± 0.00266507 (W 0.00304823) | - | 4.06447 ± 0.0298175 (W 0.00733808) | - | 🔵 colmat 3.07× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.226203 ± 0.000841843 (W 0.00429353) | - | 0.592571 ± 0.0130444 (W 0.00204313) | - | 🔵 colmat 2.62× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.560562 ± 0.00224716 (W 0.00283783) | - | 2.31335 ± 0.00536653 (W 0.00425395) | - | 🔵 colmat 4.13× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 3.04819 ± 0.052745 (W 0.00547697) | - | 15.5246 ± 0.174288 (W 0.0429297) | - | 🔵 colmat 5.09× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.074178 ± 0.000539861 (W 0.000695863) | - | 0.077388 ± 0.000413691 (W 0.000106298) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.18656 ± 0.010633 (W 0.00242173) | - | 5.12594 ± 0.0429483 (W 0.00860317) | - | 🔵 colmat 4.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.134016 ± 0.000365923 (W 0.000347601) | - | 0.709689 ± 0.000700022 (W 0.00150986) | - | 🔵 colmat 5.30× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.206084 ± 0.000750147 (W 0.00103318) | - | 0.946152 ± 0.00324446 (W 0.00225566) | - | 🔵 colmat 4.59× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.817775 ± 0.00661841 (W 0.00272353) | - | 3.62392 ± 0.0807405 (W 0.00631649) | - | 🔵 colmat 4.43× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.239263 ± 0.000396611 (W 0.0012213) | - | 0.565503 ± 0.00242488 (W 0.00182431) | - | 🔵 colmat 2.36× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.576622 ± 0.000974389 (W 0.00288805) | - | 2.33848 ± 0.00414857 (W 0.00371657) | - | 🔵 colmat 4.06× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 3.03211 ± 0.00804665 (W 0.00636015) | - | 18.3424 ± 1.78067 (W 0.0193576) | - | 🔵 colmat 6.05× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.076617 ± 0.000338468 (W 0.00101627) | - | 0.077718 ± 0.00049363 (W 0.000110929) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.30304 ± 0.00440273 (W 0.00596459) | - | 5.16164 ± 0.598695 (W 0.00649502) | - | 🔵 colmat 3.96× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.152706 ± 0.00124012 (W 0.00059921) | - | 0.692449 ± 0.00206694 (W 0.00142341) | - | 🔵 colmat 4.53× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.220523 ± 0.000282902 (W 0.00121312) | - | 0.894143 ± 0.00223226 (W 0.0035671) | - | 🔵 colmat 4.05× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.878754 ± 0.00123388 (W 0.00228697) | - | 3.76564 ± 0.0732304 (W 0.00469717) | - | 🔵 colmat 4.29× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.201204 ± 0.0031408 (W 0.00107958) | 0.248892 ± 0.000802988 (W 0.000962004) | 0.31914 ± 0.00146412 (W 0.00119255) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 0.829664 ± 0.0108392 (W 0.00208395) | 1.28336 ± 0.0034542 (W 0.00327616) | 1.53071 ± 0.00588418 (W 0.00295343) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 3.95761 ± 0.124627 (W 0.00641354) | 4.52331 ± 0.010046 (W 0.00741498) | 11.0835 ± 0.55313 (W 0.0467357) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.042608 ± 0.000327735 (W 9.93393e-05) | 0.048918 ± 0.000366866 (W 0.000256693) | 0.052498 ± 0.000376387 (W 0.00011504) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.71408 ± 0.00653787 (W 0.00653918) | 3.05176 ± 0.00567919 (W 0.0140317) | 6.7135 ± 0.0544165 (W 0.0128412) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 0.348999 ± 0.00194711 (W 0.001618) | 0.530324 ± 0.000439659 (W 0.0021671) | 0.737697 ± 0.00324707 (W 0.00182826) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.34183 ± 0.00850233 (W 0.00213954) | 0.514305 ± 0.000610394 (W 0.00268297) | 0.65699 ± 0.00197569 (W 0.00129146) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` |  |
| `qp3/512x256/b1` | 1.45292 ± 0.0120659 (W 0.00264096) | 1.87624 ± 0.00365943 (W 0.00609196) | 3.36237 ± 0.00139607 (W 0.00543343) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.95307 ± 0.00298445 (W 0.00384563) | - | 1.59302 ± 0.00687735 (W 0.00382115) | - | 🔵 colmat 1.67× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.38033 ± 0.0032195 (W 0.00327062) | - | 2.05716 ± 0.00571481 (W 0.00220071) | - | 🔵 colmat 1.49× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.13539 ± 0.00821015 (W 0.00419247) | - | 8.56648 ± 0.0327255 (W 0.00600519) | - | 🔵 colmat 2.07× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.66892 ± 0.012555 (W 0.0111624) | - | 10.2686 ± 0.136005 (W 0.0125138) | - | 🔵 colmat 1.81× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 20.1175 ± 0.0513674 (W 0.0144346) | - | 65.2698 ± 0.299427 (W 0.170591) | - | 🔵 colmat 3.24× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 25.8122 ± 0.0151188 (W 0.0275628) | - | 71.2825 ± 0.470696 (W 0.181925) | - | 🔵 colmat 2.76× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.250672 ± 0.000354085 (W 0.00111576) | - | 0.32006 ± 0.0016354 (W 0.00124495) | - | 🔵 colmat 1.28× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.369353 ± 0.000239166 (W 0.000898237) | - | 0.448537 ± 0.00127025 (W 0.0015738) | - | 🔵 colmat 1.21× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.66003 ± 0.0224727 (W 0.0121424) | - | 18.4939 ± 0.173079 (W 0.0296515) | - | 🔵 colmat 2.78× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 8.32746 ± 0.0841922 (W 0.0137158) | - | 20.7452 ± 0.356646 (W 0.0172033) | - | 🔵 colmat 2.49× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.705848 ± 0.00238504 (W 0.00341873) | - | 1.90302 ± 0.00710519 (W 0.00306872) | - | 🔵 colmat 2.70× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.839685 ± 0.00259908 (W 0.00306807) | - | 2.03849 ± 0.00377249 (W 0.00412491) | - | 🔵 colmat 2.43× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.30499 ± 0.00270926 (W 0.00194699) | - | 2.91831 ± 0.00768337 (W 0.00458823) | - | 🔵 colmat 2.24× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.74643 ± 0.00570526 (W 0.00449176) | - | 3.3685 ± 0.00273754 (W 0.00323667) | - | 🔵 colmat 1.93× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.44653 ± 0.0213965 (W 0.0109053) | - | 13.9329 ± 0.258722 (W 0.028791) | - | 🔵 colmat 2.56× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.98932 ± 0.0503507 (W 0.00865359) | - | 15.8107 ± 0.0258139 (W 0.0318636) | - | 🔵 colmat 2.26× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.38696 ± 0.00811275 (W 0.00380254) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.42929 ± 0.0022703 (W 0.00431674) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.56344 ± 0.0405101 (W 0.00713054) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.60403 ± 0.00771917 (W 0.00798953) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 49.8032 ± 0.952615 (W 0.0822449) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 49.4628 ± 1.44675 (W 0.0300538) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.351879 ± 0.00088113 (W 0.00153527) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.35475 ± 0.00295385 (W 0.00189149) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 10.0066 ± 0.939115 (W 0.0116699) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 9.93491 ± 0.0660986 (W 0.0152541) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.813256 ± 0.00327737 (W 0.00367784) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.814265 ± 0.00190351 (W 0.00162299) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.73951 ± 0.00505598 (W 0.00540036) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.76679 ± 0.00983547 (W 0.00828506) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 8.92406 ± 0.00976649 (W 0.0108386) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 8.81043 ± 0.114514 (W 0.0131515) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.434437 ± 0.00146816 (W 0.00177098) | 0.828626 ± 0.00356899 (W 0.00402498) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.560853 ± 0.00181069 (W 0.00293432) | 0.729518 ± 0.00511796 (W 0.00253021) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.53481 ± 0.0193737 (W 0.00399807) | 3.84167 ± 0.020926 (W 0.00831765) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.12394 ± 0.00454499 (W 0.00623504) | 2.9616 ± 0.020743 (W 0.0091247) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.27772 ± 0.0279981 (W 0.0220629) | 18.4128 ± 0.437461 (W 0.543136) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 10.4614 ± 0.0095309 (W 0.0167752) | 13.5374 ± 0.0734652 (W 0.308387) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.098388 ± 0.000355017 (W 0.000418665) | 0.247833 ± 0.00109768 (W 0.000981468) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.114117 ± 0.000822739 (W 0.00111072) | 0.211614 ± 0.00237502 (W 0.0020698) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.67193 ± 0.0292903 (W 0.00861539) | 20.9648 ± 0.061415 (W 0.330842) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 8.26906 ± 0.0190444 (W 0.0227317) | 11.6302 ± 0.041167 (W 0.0992236) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.911762 ± 0.00244184 (W 0.00360108) | 2.64323 ± 0.0451954 (W 0.0215555) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.35145 ± 0.00795012 (W 0.00658607) | 1.65641 ± 0.0212939 (W 0.0222195) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.770155 ± 0.00447206 (W 0.00250922) | 1.60095 ± 0.00827478 (W 0.00714934) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.01608 ± 0.002996 (W 0.00336055) | 1.26805 ± 0.00396289 (W 0.0131183) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.43142 ± 0.00715573 (W 0.00761612) | 9.68304 ± 0.012911 (W 0.0197033) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 4.21191 ± 0.0135435 (W 0.00652068) | 5.78844 ± 0.0260861 (W 0.033648) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.406617 ± 0.000660076 (W 0.00131613) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.34937 ± 0.0199933 (W 0.0037746) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 7.5948 ± 0.297507 (W 0.00725852) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.094398 ± 0.000652595 (W 0.000422575) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.52931 ± 0.0114156 (W 0.00623097) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.910972 ± 0.00716471 (W 0.0021483) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.741668 ± 0.00179523 (W 0.00148903) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.75739 ± 0.108919 (W 0.00520333) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.368079 ± 0.000879564 (W 0.00126249) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.27404 ± 0.00311456 (W 0.00284318) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.73095 ± 0.0554156 (W 0.0071706) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.100077 ± 0.00108565 (W 9.05539e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.17213 ± 0.026362 (W 0.00440482) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.377399 ± 0.00181618 (W 0.00134764) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.439967 ± 0.000605337 (W 0.0019554) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.02906 ± 0.00227962 (W 0.00395308) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.419088 ± 0.00223613 (W 0.00182901) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.49087 ± 0.00194068 (W 0.0030457) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 7.469 ± 0.00761008 (W 0.0087558) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.120437 ± 0.000191912 (W 0.000501499) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.36929 ± 0.0124988 (W 0.00789124) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.374049 ± 0.00260444 (W 0.00155582) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.489276 ± 0.00167036 (W 0.00447372) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.2544 ± 0.00426171 (W 0.00486854) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.349319 ± 0.00227827 (W 0.0008404) | 9.03422 ± 0.00576362 (W 0.00426193) | - | 🔵 colmat 25.86× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.51628 ± 0.00728412 (W 0.00321847) | 69.9985 ± 0.0442887 (W 0.166824) | - | 🔵 colmat 46.16× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 8.0698 ± 0.0344718 (W 0.0096475) | 531.439 ± 15.1568 (W 0.553783) | - | 🔵 colmat 65.86× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.090707 ± 0.000575065 (W 0.000370754) | 1.20369 ± 0.000421301 (W 0.00108148) | - | 🔵 colmat 13.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 6.1767 ± 0.0250868 (W 0.00818879) | 369.114 ± 0.839879 (W 0.938868) | - | 🔵 colmat 59.76× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.751617 ± 0.00542695 (W 0.00213231) | 26.2438 ± 0.173735 (W 0.194854) | - | 🔵 colmat 34.92× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.614671 ± 0.00350921 (W 0.00245753) | 22.1729 ± 0.0813092 (W 0.133534) | - | 🔵 colmat 36.07× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.90634 ± 0.00861845 (W 0.00320452) | 200.217 ± 0.861037 (W 3.62466) | - | 🔵 colmat 68.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.50402 ± 0.00259485 (W 0.00375208) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.92186 ± 0.00783704 (W 0.0039131) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.44791 ± 0.0157061 (W 0.0109869) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 8.96069 ± 0.025383 (W 0.0165951) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 41.923 ± 0.704607 (W 0.112226) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 46.9443 ± 0.400022 (W 0.130806) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.381438 ± 0.00144917 (W 0.0018231) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.492704 ± 0.00528554 (W 0.00193775) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 16.7338 ± 0.00542828 (W 0.0207824) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 18.268 ± 0.0797243 (W 0.0127197) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.48481 ± 0.0163424 (W 0.00254705) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.59367 ± 0.00361736 (W 0.00214398) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.32588 ± 0.01212 (W 0.00636326) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.7724 ± 0.0283682 (W 0.00898315) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.4519 ± 0.0239567 (W 0.017993) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.9299 ± 0.0103041 (W 0.00924562) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.06014 ± 0.0447993 (W 0.00809539) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.11228 ± 0.0261778 (W 0.00775649) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 15.9427 ± 0.0702832 (W 0.0101072) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 15.9666 ± 0.0960559 (W 0.0183396) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 102.591 ± 0.916678 (W 0.245245) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 102.734 ± 0.561188 (W 0.217517) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.773987 ± 0.00388632 (W 0.00215244) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.782487 ± 0.00348195 (W 0.00238157) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 24.5545 ± 0.605352 (W 0.0141719) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 24.5718 ± 0.467252 (W 0.0195483) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.81157 ± 0.0198666 (W 0.00302818) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.84762 ± 0.00590166 (W 0.00410928) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.87046 ± 0.00305026 (W 0.00576686) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.9104 ± 0.00810717 (W 0.00510694) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 22.4872 ± 1.35743 (W 0.0141077) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 20.1431 ± 0.173002 (W 0.0102142) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.398538 ± 0.00133771 (W 0.00129868) | 0.570424 ± 0.00450138 (W 0.00170691) | 0.844186 ± 0.00808046 (W 0.00172426) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.538924 ± 0.00244171 (W 0.00285582) | 0.709061 ± 0.00291511 (W 0.00167247) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.41627 ± 0.00279397 (W 0.00295123) | 2.05442 ± 0.00439128 (W 0.00354081) | 4.27947 ± 0.0137649 (W 0.0123709) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 2.06219 ± 0.000907533 (W 0.00309248) | 2.69281 ± 0.00431463 (W 0.00477894) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.89288 ± 0.0625403 (W 0.00318635) | 9.19444 ± 0.0345077 (W 0.0113619) | 20.8986 ± 0.23911 (W 0.00798673) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 10.1798 ± 0.0238451 (W 0.0114553) | 11.6154 ± 0.0130908 (W 0.0254644) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.087697 ± 0.000212361 (W 0.000238844) | 0.190184 ± 0.00201808 (W 0.00119236) | 0.163035 ± 7.55447e-05 (W 0.00175666) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.111217 ± 0.00168573 (W 0.00137499) | 0.210004 ± 0.00195358 (W 0.00219336) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.25111 ± 0.00675686 (W 0.0105057) | 7.76356 ± 0.0277549 (W 0.00706816) | 11.1173 ± 0.46199 (W 0.00793258) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 7.9992 ± 0.00995411 (W 0.00920198) | 9.67563 ± 0.0835008 (W 0.0915249) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.891092 ± 0.0139711 (W 0.00331247) | 1.18237 ± 0.00412383 (W 0.0020297) | 1.18078 ± 0.00243496 (W 0.00223385) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.28074 ± 0.00546023 (W 0.00510798) | 1.61935 ± 0.01003 (W 0.0162953) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.736968 ± 0.00370824 (W 0.00250801) | 0.96602 ± 0.00144403 (W 0.00223987) | 1.32448 ± 0.00503813 (W 0.00253376) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.976179 ± 0.0052868 (W 0.0019953) | 1.21526 ± 0.00776454 (W 0.00825823) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.05274 ± 0.0153812 (W 0.00684131) | 3.84366 ± 0.0182826 (W 0.00793146) | 6.61065 ± 0.129037 (W 0.0113645) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 4.06543 ± 0.00120145 (W 0.00745306) | 4.86162 ± 0.0333077 (W 0.0478245) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.419897 ± 0.00218753 (W 0.00144345) | - | 0.856433 ± 0.00295413 (W 0.00239396) | - | 🔵 colmat 2.04× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.49195 ± 0.000896059 (W 0.00343431) | - | 3.64145 ± 0.020928 (W 0.00618464) | - | 🔵 colmat 2.44× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 7.50021 ± 0.0150067 (W 0.0079757) | - | 17.0093 ± 0.0646698 (W 0.0164304) | - | 🔵 colmat 2.27× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.121356 ± 0.000583981 (W 0.000484573) | - | 0.152375 ± 0.000172143 (W 0.0011532) | - | 🔵 colmat 1.26× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 6.46343 ± 0.0156739 (W 0.00838204) | - | 9.26437 ± 0.00655653 (W 0.00845448) | - | 🔵 colmat 1.43× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.22636 ± 0.00269474 (W 0.00327483) | - | 0.882123 ± 0.00265425 (W 0.00300633) | - | 🔴 colmat 1.39× slower than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.855324 ± 0.00186069 (W 0.00339624) | - | 1.10474 ± 0.00157457 (W 0.00254844) | - | 🔵 colmat 1.29× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 3.14159 ± 0.00431048 (W 0.00468367) | - | 5.61987 ± 0.0558912 (W 0.00541472) | - | 🔵 colmat 1.79× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.370649 ± 0.00127377 (W 0.00274224) | - | 1.66458 ± 0.00711925 (W 0.00459458) | - | 🔵 colmat 4.49× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.34182 ± 0.00263777 (W 0.0031999) | - | 8.1083 ± 0.0329364 (W 0.0180106) | - | 🔵 colmat 6.04× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.01577 ± 0.0188647 (W 0.00603115) | - | 35.8326 ± 0.193025 (W 0.0544124) | - | 🔵 colmat 5.11× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.113196 ± 0.000214469 (W 0.000734893) | - | 0.160755 ± 0.000496421 (W 0.00123425) | - | 🔵 colmat 1.42× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.14842 ± 0.0342869 (W 0.00668025) | - | 12.0675 ± 1.14324 (W 0.0429413) | - | 🔵 colmat 3.83× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/1024x64/b1` | 0.347109 ± 0.000476494 (W 0.00176191) | - | 1.08229 ± 0.00274257 (W 0.00389057) | - | 🔵 colmat 3.12× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.435706 ± 0.000787503 (W 0.00181475) | - | 2.2776 ± 0.00868123 (W 0.00880052) | - | 🔵 colmat 5.23× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.10542 ± 0.0160684 (W 0.0027161) | - | 9.44938 ± 0.138862 (W 0.0166136) | - | 🔵 colmat 4.49× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.392547 ± 0.00167622 (W 0.00184897) | - | 1.62203 ± 0.00204109 (W 0.0072954) | - | 🔵 colmat 4.13× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.3248 ± 0.0123765 (W 0.00311716) | - | 7.98594 ± 0.0345942 (W 0.0136844) | - | 🔵 colmat 6.03× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 7.21569 ± 0.176042 (W 0.00668713) | - | 35.9252 ± 0.245578 (W 0.128292) | - | 🔵 colmat 4.98× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.118366 ± 0.000855005 (W 0.000614998) | - | 0.160344 ± 0.000445384 (W 0.000997578) | - | 🔵 colmat 1.35× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.35097 ± 0.0266997 (W 0.00538648) | - | 11.8411 ± 0.0789098 (W 0.0221814) | - | 🔵 colmat 3.53× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.374079 ± 0.00215808 (W 0.00253131) | - | 1.07225 ± 0.0108784 (W 0.00386299) | - | 🔵 colmat 2.87× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.448917 ± 0.00166599 (W 0.00169876) | - | 2.25145 ± 0.00364313 (W 0.0110562) | - | 🔵 colmat 5.02× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.14411 ± 0.0128101 (W 0.00799326) | - | 9.36212 ± 0.164605 (W 0.0154423) | - | 🔵 colmat 4.37× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.33676 ± 0.00359266 (W 0.00110667) | 0.522544 ± 0.00245024 (W 0.00115919) | 0.554603 ± 0.00258928 (W 0.00168596) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 1.44985 ± 0.010808 (W 0.00351461) | 2.72735 ± 0.0197533 (W 0.00785928) | 2.49844 ± 0.0128536 (W 0.00378215) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 7.95964 ± 0.0275855 (W 0.0137487) | 9.57335 ± 0.111459 (W 0.00797355) | 11.3691 ± 0.359294 (W 0.0144915) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.084557 ± 0.00107387 (W 0.000584199) | 0.093138 ± 0.000246002 (W 0.000302811) | 0.109057 ± 0.000945054 (W 9.74849e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 5.98263 ± 0.0210715 (W 0.00668872) | 6.98839 ± 0.0218411 (W 0.00985635) | 5.99578 ± 0.0219852 (W 0.0131858) | 🔵 colmat 1.17× faster than `faer` | · |  |
| `qp3/1024x64/b1` | 0.687308 ± 0.00244012 (W 0.00179946) | 1.22027 ± 0.00260978 (W 0.00249007) | 0.633851 ± 0.000265161 (W 0.00304889) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.572513 ± 0.00279683 (W 0.00131317) | 1.11724 ± 0.00533337 (W 0.00345099) | 0.719637 ± 0.00157306 (W 0.00277818) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `qp3/512x256/b1` | 2.80331 ± 0.00940057 (W 0.00193127) | 3.93383 ± 0.0137734 (W 0.00499922) | 3.59925 ± 0.0721037 (W 0.0047359) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.48193 ± 0.00147665 (W 0.00504675) | - | 3.11795 ± 0.00342599 (W 0.00879049) | - | 🔵 colmat 2.10× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.91139 ± 0.0101619 (W 0.00385856) | - | 3.59608 ± 0.00418384 (W 0.00616163) | - | 🔵 colmat 1.88× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.15761 ± 0.068124 (W 0.0166409) | - | 15.7302 ± 0.0480145 (W 0.0255022) | - | 🔵 colmat 2.20× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 8.54809 ± 0.00678964 (W 0.0107772) | - | 17.8337 ± 0.103139 (W 0.0426477) | - | 🔵 colmat 2.09× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 39.303 ± 0.294422 (W 0.105947) | - | 85.0836 ± 1.08031 (W 0.0844505) | - | 🔵 colmat 2.16× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 45.0752 ± 0.192243 (W 0.155779) | - | 93.9019 ± 0.978114 (W 0.678913) | - | 🔵 colmat 2.08× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.378669 ± 0.00110151 (W 0.00198312) | - | 0.573623 ± 0.000936209 (W 0.00145863) | - | 🔵 colmat 1.51× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.496505 ± 0.00153209 (W 0.00105876) | - | 0.715968 ± 0.00109738 (W 0.000943939) | - | 🔵 colmat 1.44× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.7335 ± 0.00365171 (W 0.0241913) | - | 32.8283 ± 0.27505 (W 0.0253222) | - | 🔵 colmat 2.23× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 16.3154 ± 0.0532645 (W 0.0137671) | - | 34.2591 ± 0.235716 (W 0.0653608) | - | 🔵 colmat 2.10× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.40921 ± 0.00350565 (W 0.00518062) | - | 3.073 ± 0.00565218 (W 0.00435573) | - | 🔵 colmat 2.18× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.52207 ± 0.0121047 (W 0.00425886) | - | 3.23477 ± 0.0139892 (W 0.0115654) | - | 🔵 colmat 2.13× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.30227 ± 0.00695584 (W 0.0024076) | - | 4.87029 ± 0.0147171 (W 0.00846786) | - | 🔵 colmat 2.12× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.72722 ± 0.00424276 (W 0.00442177) | - | 5.35689 ± 0.00429922 (W 0.00945969) | - | 🔵 colmat 1.96× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 10.492 ± 0.0159027 (W 0.0129558) | - | 24.3015 ± 0.284465 (W 0.0436088) | - | 🔵 colmat 2.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.0386 ± 0.0111981 (W 0.0144323) | - | 25.96 ± 0.215863 (W 0.0365991) | - | 🔵 colmat 2.16× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.08846 ± 0.00474251 (W 0.00538743) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.13278 ± 0.0108217 (W 0.00606691) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 16.6432 ± 0.0828167 (W 0.0180825) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 16.5874 ± 0.0108159 (W 0.0179981) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 106.716 ± 1.645 (W 0.0537108) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 107.624 ± 0.0706241 (W 0.156256) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.772176 ± 0.00399265 (W 0.00267319) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.782506 ± 0.00278646 (W 0.00329353) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 23.0046 ± 0.0462842 (W 0.0199665) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 23.0949 ± 0.452958 (W 0.0289062) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.75908 ± 0.00632402 (W 0.00341713) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.75107 ± 0.00407861 (W 0.00409717) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.93725 ± 0.00692407 (W 0.00535961) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.94523 ± 0.0204009 (W 0.00555643) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 20.6407 ± 0.668759 (W 0.015829) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.7661 ± 0.208151 (W 0.0459872) | - | - | - | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/upstream-faer --label evo2-ql-polar-openblas-j1937 --reps 5 --aa 3 --prime-ms 250 --threads 4 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T152108Z-evo2-ql-polar-openblas-j1937/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2962128.264 kHz, median 2971270.5 kHz; max 44.875 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 535 sample(s))  **WARNING: run0-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (11 sample(s) across 5 cell(s); recorded; run kept).**
</details>

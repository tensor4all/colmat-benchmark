# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T16:19:55.921920Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `aocl` 5.2.0, linked shared, kernel `blis=zen5, flame=avx512`, openmp threading, config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.84%, worst 201.95% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 34 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.28%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.200544 ± 0.000838684 (W 0.00194243) | 0.553222 ± 0.00187608 (W 0.00206406) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.251092 ± 0.00052176 (W 0.00153462) | 0.418847 ± 0.00381167 (W 0.00143142) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.613899 ± 0.00164504 (W 0.00274964) | 2.22407 ± 0.0031764 (W 0.00698967) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.93921 ± 0.00139073 (W 0.00232071) | 1.41525 ± 0.0150262 (W 0.00278454) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.37726 ± 0.0387342 (W 0.00817078) | 14.046 ± 0.128513 (W 0.0287742) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.18537 ± 0.0281236 (W 0.0115399) | 6.58145 ± 0.243279 (W 0.0155036) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.046018 ± 0.000299595 (W 0.000217339) | 0.157805 ± 0.000907157 (W 0.000968106) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046858 ± 0.000130564 (W 0.000200839) | 0.119725 ± 0.000897048 (W 0.000857198) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.51895 ± 0.00611231 (W 0.00621517) | 12.6178 ± 0.178715 (W 0.141978) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 3.3099 ± 0.00266982 (W 0.00770401) | 4.30316 ± 0.0748207 (W 0.0892557) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.456846 ± 0.00248898 (W 0.00255764) | 2.16016 ± 0.065619 (W 0.0976557) | - | 🔵 colmat 4.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.663157 ± 0.00118674 (W 0.00242793) | 0.861981 ± 0.107073 (W 0.0177281) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.338099 ± 0.000712201 (W 0.00120045) | 1.06364 ± 0.0129717 (W 0.00895012) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.458134 ± 0.00222209 (W 0.00214754) | 0.55642 ± 0.0105081 (W 0.0138102) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.29103 ± 0.00621319 (W 0.00256266) | 5.67836 ± 0.0609996 (W 0.0415981) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.77774 ± 0.00840698 (W 0.00407857) | 2.26218 ± 0.352985 (W 0.0453148) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.192344 ± 0.00187814 (W 0.00294911) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.595211 ± 0.00384938 (W 0.0026792) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.88557 ± 0.00906179 (W 0.00409508) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.046729 ± 0.00025064 (W 0.000415462) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.15648 ± 0.00396581 (W 0.00414847) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.481185 ± 0.00389456 (W 0.0021037) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.336679 ± 0.000705985 (W 0.00166643) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.21847 ± 0.00276504 (W 0.00213131) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.155055 ± 0.00149702 (W 0.000375633) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.517364 ± 0.001158 (W 0.00158504) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 2.41683 ± 0.00643856 (W 0.0059432) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037129 ± 0.000145717 (W 0.00013946) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.06958 ± 0.00259679 (W 0.00267587) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.141696 ± 0.000356904 (W 0.000270248) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.214213 ± 0.000822502 (W 0.000964925) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.768056 ± 0.000818018 (W 0.00184466) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.195684 ± 0.000356451 (W 0.00114773) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.598661 ± 0.00196226 (W 0.00185752) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.76461 ± 0.00560281 (W 0.00710153) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.063518 ± 0.000542248 (W 0.00019321) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.15076 ± 0.00390158 (W 0.0033611) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.138815 ± 0.00175526 (W 0.000410061) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.230472 ± 0.000920668 (W 0.00158301) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.844453 ± 0.00482512 (W 0.00187506) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.208342 ± 0.00128243 (W 0.00208932) | 8.32598 ± 0.00379218 (W 0.00574825) | - | 🔵 colmat 39.96× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.847432 ± 0.00890122 (W 0.00258997) | 64.9327 ± 0.0270214 (W 0.0825898) | - | 🔵 colmat 76.62× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 4.11978 ± 0.0175862 (W 0.00599109) | 560.652 ± 10.1676 (W 1.69679) | - | 🔵 colmat 136.09× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.050028 ± 0.000238517 (W 0.00013688) | 1.11315 ± 0.000337703 (W 0.00063172) | - | 🔵 colmat 22.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.86182 ± 0.00793666 (W 0.0102785) | 374.262 ± 0.741216 (W 0.666452) | - | 🔵 colmat 130.78× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.409356 ± 0.00149514 (W 0.00175069) | 24.5029 ± 0.0648448 (W 0.0551729) | - | 🔵 colmat 59.86× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.33077 ± 0.00710963 (W 0.0015238) | 20.3924 ± 0.0377659 (W 0.0325179) | - | 🔵 colmat 61.65× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.54795 ± 0.0112659 (W 0.00280714) | 163.836 ± 0.480682 (W 0.14379) | - | 🔵 colmat 105.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.977479 ± 0.0083496 (W 0.00281628) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.40948 ± 0.00158222 (W 0.00255554) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.26867 ± 0.0252594 (W 0.00780421) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.811 ± 0.0281855 (W 0.00735208) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 22.3047 ± 0.0158417 (W 0.022423) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 27.805 ± 0.0177986 (W 0.0115795) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.252302 ± 0.00547753 (W 0.000751725) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.375058 ± 0.00493089 (W 0.00122303) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 7.79599 ± 0.0464639 (W 0.0106711) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 9.5145 ± 0.0795778 (W 0.00931898) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.772156 ± 0.0117159 (W 0.00506744) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.897092 ± 0.0101508 (W 0.00642188) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.34188 ± 0.00648279 (W 0.00414204) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.78459 ± 0.00285341 (W 0.00389388) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.92748 ± 0.1103 (W 0.00716098) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 7.5523 ± 0.135775 (W 0.00911849) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.39051 ± 0.00888047 (W 0.00561584) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.4172 ± 0.00781764 (W 0.0059954) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.30869 ± 0.0203441 (W 0.0110707) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.42709 ± 0.0209873 (W 0.0117375) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 46.3692 ± 2.53711 (W 0.0372604) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=well]` | 45.5029 ± 0.0682419 (W 0.0275065) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.350098 ± 0.00172539 (W 0.00116151) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.359328 ± 0.000992635 (W 0.00217171) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 9.7538 ± 0.00624403 (W 0.0229959) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 9.8742 ± 0.0650286 (W 0.0147736) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.830764 ± 0.0019218 (W 0.00396422) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.840324 ± 0.00277639 (W 0.00233879) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.73623 ± 0.00506289 (W 0.00519346) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.76479 ± 0.00981121 (W 0.00483651) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 7.95456 ± 0.0370824 (W 0.0182038) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 8.06277 ± 0.0210934 (W 0.016332) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.169694 ± 0.000925986 (W 0.000748231) | 0.342919 ± 0.00522644 (W 0.00285579) | 0.472494 ± 0.00294732 (W 0.00416809) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.234902 ± 0.000975085 (W 0.00132304) | 0.403167 ± 0.00642462 (W 0.00255666) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.5584 ± 0.00174984 (W 0.00199212) | 1.00352 ± 0.00171556 (W 0.0031564) | 1.86175 ± 0.00589031 (W 0.00533703) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.868052 ± 0.00289772 (W 0.00277646) | 1.30459 ± 0.0027358 (W 0.0031771) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.73149 ± 0.00659413 (W 0.0040251) | 3.66214 ± 0.0135679 (W 0.00765177) | 11.4806 ± 0.0221455 (W 0.0223364) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.92214 ± 0.00256752 (W 0.00625464) | 4.85464 ± 0.196659 (W 0.0108117) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.038359 ± 0.00031 (W 0.000122961) | 0.112866 ± 0.000666784 (W 0.000336951) | 0.093667 ± 0.00137096 (W 0.00205913) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042079 ± 0.000166233 (W 0.000150696) | 0.116996 ± 0.000306649 (W 0.000503089) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.22578 ± 0.00178165 (W 0.00542716) | 3.24726 ± 0.00980511 (W 0.00672051) | 4.33091 ± 0.0165504 (W 0.00736602) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 3.06079 ± 0.0134773 (W 0.00585301) | 3.31734 ± 0.0913745 (W 0.0849188) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.408156 ± 0.00143318 (W 0.00160531) | 0.608218 ± 0.00285357 (W 0.00334098) | 0.749696 ± 0.00504843 (W 0.00412821) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.588859 ± 0.001474 (W 0.00323386) | 0.675959 ± 0.0972671 (W 0.0207807) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.30613 ± 0.000754845 (W 0.00072193) | 0.498003 ± 0.00388203 (W 0.00269475) | 0.652579 ± 0.00108826 (W 0.0112847) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 2.13× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.423204 ± 0.00338743 (W 0.00286318) | 0.527121 ± 0.0156057 (W 0.00936862) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.16695 ± 0.00177997 (W 0.00177789) | 1.69903 ± 0.00778504 (W 0.00392972) | 3.18121 ± 0.00569986 (W 0.00703879) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.64035 ± 0.00251348 (W 0.00479632) | 1.7715 ± 0.0042656 (W 0.0476126) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.195933 ± 0.000649415 (W 0.00151336) | - | 0.348439 ± 0.00279248 (W 0.00116119) | - | 🔵 colmat 1.78× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.600159 ± 0.00148166 (W 0.00155239) | - | 1.68537 ± 0.00340839 (W 0.00853677) | - | 🔵 colmat 2.81× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n512/b1` | 2.76823 ± 0.00514934 (W 0.00340973) | - | 9.90862 ± 0.00261005 (W 0.0206969) | - | 🔵 colmat 3.58× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063638 ± 0.000213042 (W 0.000958473) | - | 0.048518 ± 0.000181934 (W 9.87385e-05) | - | 🔴 colmat 1.31× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.66242 ± 0.0089923 (W 0.00611736) | - | 6.44962 ± 0.101394 (W 0.00831766) | - | 🔵 colmat 2.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.592832 ± 0.00323167 (W 0.00265636) | - | 0.842994 ± 0.00428104 (W 0.00768299) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.352657 ± 0.000264561 (W 0.00127908) | - | 0.876639 ± 0.00137875 (W 0.00461625) | - | 🔵 colmat 2.49× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.32034 ± 0.00104195 (W 0.00247106) | - | 3.62235 ± 0.0139961 (W 0.0087413) | - | 🔵 colmat 2.74× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.224623 ± 0.00162451 (W 0.00228491) | - | 0.586331 ± 0.00191778 (W 0.00277687) | - | 🔵 colmat 2.61× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.559892 ± 0.00102159 (W 0.00169871) | - | 2.52034 ± 0.0110559 (W 0.00674149) | - | 🔵 colmat 4.50× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 3.07532 ± 0.0260691 (W 0.00517162) | - | 14.7231 ± 0.0607606 (W 0.0264847) | - | 🔵 colmat 4.79× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.074188 ± 0.000255408 (W 0.000774889) | - | 0.059448 ± 0.00177588 (W 0.000231884) | - | 🔴 colmat 1.25× slower than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.18681 ± 0.00755322 (W 0.00441698) | - | 8.64757 ± 0.0368256 (W 0.0178772) | - | 🔵 colmat 7.29× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.133216 ± 0.00053563 (W 0.000241039) | - | 1.44927 ± 0.00832751 (W 0.00694915) | - | 🔵 colmat 10.88× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.205934 ± 0.00091003 (W 0.00181385) | - | 1.02316 ± 0.0049872 (W 0.00665511) | - | 🔵 colmat 4.97× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.820584 ± 0.00303062 (W 0.00403461) | - | 4.67836 ± 0.0321275 (W 0.0184579) | - | 🔵 colmat 5.70× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.239852 ± 0.00133871 (W 0.00278815) | - | 0.538841 ± 0.00235012 (W 0.00273231) | - | 🔵 colmat 2.25× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.580332 ± 0.00204561 (W 0.0030962) | - | 2.16206 ± 0.0133585 (W 0.00731669) | - | 🔵 colmat 3.73× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 3.01861 ± 0.00121796 (W 0.00575776) | - | 15.7317 ± 0.365344 (W 0.663082) | - | 🔵 colmat 5.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.077678 ± 0.000370158 (W 0.000307126) | - | 0.060828 ± 0.000843465 (W 0.000864425) | - | 🔴 colmat 1.28× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.29651 ± 0.00511067 (W 0.00314977) | - | 4.74817 ± 0.0437301 (W 0.0097338) | - | 🔵 colmat 3.66× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.152445 ± 0.000405599 (W 0.00120797) | - | 0.606411 ± 0.000699019 (W 0.0156997) | - | 🔵 colmat 3.98× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.220462 ± 0.0014985 (W 0.00128671) | - | 0.911098 ± 0.0160589 (W 0.0138646) | - | 🔵 colmat 4.13× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.880109 ± 0.00197189 (W 0.0026292) | - | 3.59316 ± 0.0901574 (W 0.0159841) | - | 🔵 colmat 4.08× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.200734 ± 0.00870468 (W 0.00167763) | 0.246083 ± 0.000777554 (W 0.000851018) | 0.228162 ± 0.00144236 (W 0.00106899) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` (marginal: spread 0.62 of the difference) | `!` between-start range over 5% |
| `qp3/n256/b1` | 0.826931 ± 0.0104249 (W 0.00157019) | 1.28587 ± 0.00288296 (W 0.00361946) | 1.31411 ± 0.0157331 (W 0.00682057) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `qp3/n512/b1` | 3.94429 ± 0.114202 (W 0.00594793) | 4.57371 ± 0.0249809 (W 0.0112981) | 11.3373 ± 0.537961 (W 0.0356471) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.041719 ± 0.000994817 (W 0.000133654) | 0.049748 ± 0.000194979 (W 0.000144576) | 0.039989 ± 0.000221962 (W 0.000116474) | 🔵 colmat 1.19× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.70162 ± 0.0205593 (W 0.00521497) | 3.06746 ± 0.00395724 (W 0.00433162) | 5.84301 ± 0.0279334 (W 0.00985667) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 0.3404 ± 0.00288887 (W 0.00165047) | 0.531454 ± 0.00188508 (W 0.00246936) | 0.438924 ± 0.00234856 (W 0.00517372) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.33301 ± 0.00709725 (W 0.0022488) | 0.512632 ± 0.00148178 (W 0.00166534) | 0.480785 ± 0.00215193 (W 0.00139329) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `qp3/512x256/b1` | 1.43634 ± 0.00338416 (W 0.00398338) | 1.88189 ± 0.0035335 (W 0.00354855) | 2.88902 ± 0.0368641 (W 0.00573722) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.959989 ± 0.00319709 (W 0.00277741) | - | 1.32815 ± 0.00610975 (W 0.00653545) | - | 🔵 colmat 1.38× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39385 ± 0.00237436 (W 0.00349509) | - | 1.68747 ± 0.00356859 (W 0.00587254) | - | 🔵 colmat 1.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.15904 ± 0.00763266 (W 0.01022) | - | 7.0401 ± 0.00714071 (W 0.017964) | - | 🔵 colmat 1.69× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.70387 ± 0.0108769 (W 0.00759656) | - | 8.25342 ± 0.0614344 (W 0.0150349) | - | 🔵 colmat 1.45× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 20.2842 ± 0.0780214 (W 0.0250692) | - | 53.4485 ± 0.421682 (W 0.140004) | - | 🔵 colmat 2.63× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 25.9356 ± 0.0148026 (W 0.0293057) | - | 58.8711 ± 3.00158 (W 0.671876) | - | 🔵 colmat 2.27× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.252671 ± 0.00193266 (W 0.00142795) | - | 0.326329 ± 0.00154806 (W 0.00185161) | - | 🔵 colmat 1.29× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.372958 ± 0.0008195 (W 0.00146377) | - | 0.439725 ± 0.000481463 (W 0.0036325) | - | 🔵 colmat 1.18× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.74352 ± 0.0441067 (W 0.0113954) | - | 13.0578 ± 0.20023 (W 0.0275519) | - | 🔵 colmat 1.94× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 8.42641 ± 0.0343837 (W 0.00489632) | - | 14.8866 ± 0.279109 (W 0.0341916) | - | 🔵 colmat 1.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.709248 ± 0.00267625 (W 0.00282795) | - | 1.23147 ± 0.0060216 (W 0.00670751) | - | 🔵 colmat 1.74× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.846001 ± 0.00137189 (W 0.00220298) | - | 1.35395 ± 0.00657011 (W 0.0046343) | - | 🔵 colmat 1.60× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.3117 ± 0.00184943 (W 0.00173758) | - | 2.05004 ± 0.00260482 (W 0.00749317) | - | 🔵 colmat 1.56× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.7562 ± 0.000239678 (W 0.00375443) | - | 2.41454 ± 0.00667277 (W 0.00772042) | - | 🔵 colmat 1.37× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.49888 ± 0.0205674 (W 0.00893461) | - | 10.3638 ± 0.028774 (W 0.02691) | - | 🔵 colmat 1.88× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 7.056 ± 0.0194728 (W 0.0099386) | - | 12.0688 ± 0.0189972 (W 0.0192328) | - | 🔵 colmat 1.71× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.3793 ± 0.00547975 (W 0.00299017) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.41367 ± 0.00812656 (W 0.00824768) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.52789 ± 0.0211736 (W 0.00890828) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.60586 ± 0.00672742 (W 0.00528513) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 49.8321 ± 1.14718 (W 0.0550753) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 49.4715 ± 0.155131 (W 0.0703462) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.351909 ± 0.00257174 (W 0.00204644) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.357519 ± 0.0029488 (W 0.00208867) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 9.8997 ± 0.0522684 (W 0.011262) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 10.0394 ± 0.0168863 (W 0.0159607) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.812061 ± 0.00239467 (W 0.00144142) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.816511 ± 0.0044495 (W 0.00312789) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.74219 ± 0.00434691 (W 0.00644059) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.76474 ± 0.00686438 (W 0.0021332) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 8.92323 ± 0.583383 (W 0.0132257) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 9.0542 ± 0.690035 (W 0.0140497) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.435494 ± 0.000351778 (W 0.00174142) | 0.823792 ± 0.0024006 (W 0.00203849) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.55715 ± 0.00303432 (W 0.00172243) | 0.732915 ± 0.00471346 (W 0.00221953) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.51724 ± 0.0124352 (W 0.00380219) | 3.75237 ± 0.0257931 (W 0.0158556) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.13989 ± 0.00685165 (W 0.0071545) | 2.97248 ± 0.0382822 (W 0.00878262) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.90985 ± 0.0365856 (W 0.0102851) | 19.3531 ± 1.18514 (W 0.0488775) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.5351 ± 0.0267789 (W 0.0117618) | 13.4638 ± 0.0542826 (W 0.0136795) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.097157 ± 0.000567133 (W 0.00033894) | 0.246142 ± 0.00125103 (W 0.00105949) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.116016 ± 0.000820325 (W 0.00121132) | 0.210273 ± 0.00103231 (W 0.00187608) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.69545 ± 0.42589 (W 0.0120801) | 20.894 ± 0.048896 (W 0.0697648) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 8.3102 ± 0.0103125 (W 0.00988147) | 11.5627 ± 0.118684 (W 0.0575797) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.937277 ± 0.000248406 (W 0.00218737) | 2.65033 ± 0.0219458 (W 0.0497302) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.3561 ± 0.010638 (W 0.0043413) | 1.68162 ± 0.00164456 (W 0.0167038) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.776806 ± 0.0023694 (W 0.00262439) | 1.58762 ± 0.0031008 (W 0.0081733) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.01925 ± 0.00367951 (W 0.00450795) | 1.25966 ± 0.0112986 (W 0.00985303) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.47877 ± 0.0144045 (W 0.00596585) | 9.70282 ± 0.0327654 (W 0.0289883) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 4.20793 ± 0.017034 (W 0.0115423) | 5.72044 ± 0.042243 (W 0.0358881) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.400496 ± 0.000404933 (W 0.00233385) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.37138 ± 0.0123152 (W 0.00396351) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 7.12425 ± 0.187844 (W 0.105037) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.096367 ± 0.000315331 (W 0.000584278) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.42875 ± 0.00840277 (W 0.00915946) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.928508 ± 0.00867395 (W 0.00235277) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.743867 ± 0.0053617 (W 0.00319142) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.69991 ± 0.00320581 (W 0.00533624) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.366977 ± 0.000902671 (W 0.00200123) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.28137 ± 0.00306745 (W 0.00422445) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.67539 ± 0.0286615 (W 0.00667336) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.098566 ± 0.00120036 (W 8.12785e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.17413 ± 0.00719854 (W 0.00591342) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.375278 ± 0.000960386 (W 0.00154184) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.438516 ± 0.00158726 (W 0.0016395) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.03941 ± 0.00579514 (W 0.00235621) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.418767 ± 0.000720142 (W 0.001572) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.50221 ± 0.00238666 (W 0.0022725) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 7.4787 ± 0.0194985 (W 0.0151415) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.121586 ± 0.000530031 (W 0.000413316) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.36179 ± 0.00192298 (W 0.00370004) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.375179 ± 0.00066969 (W 0.00134005) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.491705 ± 0.000488562 (W 0.00168524) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.24715 ± 0.0055781 (W 0.0067848) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.354939 ± 0.00320034 (W 0.000765149) | 8.97165 ± 0.00529962 (W 0.00603202) | - | 🔵 colmat 25.28× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.48232 ± 0.00720878 (W 0.0026715) | 72.4627 ± 1.58879 (W 1.18624) | - | 🔵 colmat 48.88× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 7.98807 ± 0.0204714 (W 0.00667099) | 591.34 ± 34.7599 (W 8.84901) | - | 🔵 colmat 74.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.091287 ± 0.0017205 (W 0.000756618) | 1.20056 ± 0.00109252 (W 0.000844348) | - | 🔵 colmat 13.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 5.49358 ± 0.0104208 (W 0.00711265) | 381.311 ± 7.47437 (W 7.28451) | - | 🔵 colmat 69.41× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.715695 ± 0.00147471 (W 0.00171212) | 26.707 ± 0.415294 (W 0.19297) | - | 🔵 colmat 37.32× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.604099 ± 0.00228707 (W 0.00226654) | 21.8695 ± 0.0923831 (W 0.0792192) | - | 🔵 colmat 36.20× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.88553 ± 0.00312741 (W 0.00411732) | 199.889 ± 4.6637 (W 0.399278) | - | 🔵 colmat 69.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.50187 ± 0.00573925 (W 0.00264948) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.94324 ± 0.0108632 (W 0.0029449) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.4982 ± 0.215245 (W 0.0220418) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 8.87489 ± 0.269597 (W 0.0264189) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 41.9076 ± 0.423228 (W 0.151887) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 46.8253 ± 0.219198 (W 0.148217) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.381078 ± 0.000245101 (W 0.00204857) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.496324 ± 0.000848562 (W 0.00166888) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 16.7464 ± 0.0084414 (W 0.0215024) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 18.2888 ± 0.0206386 (W 0.0199897) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.47859 ± 0.00954685 (W 0.00220012) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.59881 ± 0.00342076 (W 0.00295966) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.34951 ± 0.0228266 (W 0.00654414) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.77998 ± 0.0194035 (W 0.00397704) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.4788 ± 0.103382 (W 0.0196968) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.9989 ± 0.031111 (W 0.0217865) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.07444 ± 0.0152282 (W 0.00535359) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.12418 ± 0.00839926 (W 0.00575998) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 15.8797 ± 0.0079457 (W 0.00775997) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 15.9115 ± 0.0400527 (W 0.0158244) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 102.142 ± 1.30667 (W 0.0564446) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 102.587 ± 1.40821 (W 0.236525) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.774326 ± 0.00461325 (W 0.00182685) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.790976 ± 0.00335596 (W 0.00247758) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 24.3837 ± 0.0843853 (W 0.0204149) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 24.4782 ± 0.0638103 (W 0.0152505) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.81966 ± 0.0163759 (W 0.00396504) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.83346 ± 0.0227416 (W 0.00399457) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.89024 ± 0.0345691 (W 0.00539086) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.9381 ± 0.0219208 (W 0.007509) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 19.8553 ± 0.0865874 (W 0.0109145) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.973 ± 0.0755539 (W 0.00974729) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.399088 ± 0.00116914 (W 0.00124456) | 0.563452 ± 0.0045326 (W 0.00292637) | 0.671058 ± 0.0043716 (W 0.00300882) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.541842 ± 0.00318208 (W 0.00213754) | 0.699758 ± 0.0031881 (W 0.00218253) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.42246 ± 0.00455153 (W 0.00319447) | 2.04015 ± 0.00672902 (W 0.00244707) | 3.25521 ± 0.00207712 (W 0.00706851) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.05898 ± 0.00398044 (W 0.00300829) | 2.68447 ± 0.00662261 (W 0.0062391) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.85431 ± 0.0366615 (W 0.00861757) | 9.05355 ± 0.0563291 (W 0.00835387) | 15.2827 ± 0.779349 (W 0.0266569) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.2861 ± 0.0126451 (W 0.00976104) | 11.5647 ± 0.0669593 (W 0.0156022) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.089208 ± 0.00110864 (W 0.0011042) | 0.187434 ± 0.00163826 (W 0.000906647) | 0.153606 ± 0.00185738 (W 0.00231988) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.111896 ± 0.00152876 (W 0.00176239) | 0.209174 ± 0.00116814 (W 0.00140558) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.28478 ± 0.00798204 (W 0.00915135) | 7.67871 ± 0.00806131 (W 0.0117107) | 12.4822 ± 0.113727 (W 0.0198511) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 8.01906 ± 0.0206777 (W 0.00808452) | 9.57667 ± 0.0741407 (W 0.0765204) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.897099 ± 0.00556514 (W 0.00270995) | 1.16946 ± 0.00589252 (W 0.00250317) | 1.50368 ± 0.00848577 (W 0.00518168) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.28814 ± 0.00399857 (W 0.0047122) | 1.59611 ± 0.00342624 (W 0.0225897) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.737017 ± 0.00569012 (W 0.00169008) | 0.96092 ± 0.00165652 (W 0.00253263) | 1.38285 ± 0.00788714 (W 0.00372679) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.980836 ± 0.00505298 (W 0.00234439) | 1.21861 ± 0.0110294 (W 0.00854441) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.04398 ± 0.0127641 (W 0.0052153) | 3.76881 ± 0.0404726 (W 0.0145212) | 6.10446 ± 0.0273924 (W 0.0110182) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 4.0537 ± 0.0130218 (W 0.00571501) | 4.88651 ± 0.0703075 (W 0.0397048) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.418335 ± 0.000808072 (W 0.0021317) | - | 0.788022 ± 0.0031803 (W 0.00143141) | - | 🔵 colmat 1.88× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.50318 ± 0.00799065 (W 0.0023475) | - | 3.80328 ± 0.0179798 (W 0.00922576) | - | 🔵 colmat 2.53× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n512/b1` | 7.48073 ± 0.0235456 (W 0.0137836) | - | 17.1641 ± 0.102674 (W 0.019083) | - | 🔵 colmat 2.29× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.121856 ± 0.00053563 (W 0.00043671) | - | 0.115056 ± 0.00102603 (W 0.000979321) | - | 🔴 colmat 1.06× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 6.46924 ± 0.00834628 (W 0.0111285) | - | 14.4727 ± 0.0330734 (W 0.0206557) | - | 🔵 colmat 2.24× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.23511 ± 0.000633696 (W 0.00314396) | - | 1.81958 ± 0.0156818 (W 0.00830627) | - | 🔵 colmat 1.47× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.860883 ± 0.00248123 (W 0.00261023) | - | 1.76593 ± 0.0084332 (W 0.0027139) | - | 🔵 colmat 2.05× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 3.17833 ± 0.0169121 (W 0.00393434) | - | 7.09633 ± 0.0159068 (W 0.0187002) | - | 🔵 colmat 2.23× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.371809 ± 0.0038189 (W 0.00188861) | - | 1.06948 ± 0.00150133 (W 0.00234709) | - | 🔵 colmat 2.88× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.34284 ± 0.0171246 (W 0.0045168) | - | 6.4021 ± 0.0247746 (W 0.0145092) | - | 🔵 colmat 4.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.64846 ± 0.366887 (W 0.00614954) | - | 29.1876 ± 1.08957 (W 0.043971) | - | 🔵 colmat 3.82× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.113946 ± 0.00066335 (W 0.000516784) | - | 0.149286 ± 0.00160134 (W 0.000908844) | - | 🔵 colmat 1.31× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.14221 ± 0.00176166 (W 0.00577045) | - | 10.9645 ± 0.0880109 (W 0.0148974) | - | 🔵 colmat 3.49× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.346838 ± 0.000878155 (W 0.00110594) | - | 1.05465 ± 0.00755402 (W 0.00307887) | - | 🔵 colmat 3.04× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.438606 ± 0.00115892 (W 0.00175529) | - | 1.75384 ± 0.00886574 (W 0.00381927) | - | 🔵 colmat 4.00× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.12754 ± 0.00577985 (W 0.00562167) | - | 7.83292 ± 0.0728413 (W 0.00909218) | - | 🔵 colmat 3.68× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.391355 ± 0.00196007 (W 0.00190773) | - | 1.12395 ± 0.00409563 (W 0.00369344) | - | 🔵 colmat 2.87× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.33474 ± 0.0248114 (W 0.00417011) | - | 6.59825 ± 0.08215 (W 0.00943323) | - | 🔵 colmat 4.94× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 7.25001 ± 0.124004 (W 0.0131503) | - | 29.2156 ± 0.180743 (W 0.0442417) | - | 🔵 colmat 4.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.119656 ± 0.00034357 (W 0.000530169) | - | 0.150706 ± 0.00281299 (W 0.0012054) | - | 🔵 colmat 1.26× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.35237 ± 0.0255819 (W 0.00858836) | - | 11.2771 ± 3.24999 (W 0.021613) | - | 🔵 colmat 3.36× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.373518 ± 0.00127645 (W 0.00193527) | - | 1.09225 ± 0.00543196 (W 0.00442804) | - | 🔵 colmat 2.92× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.450605 ± 0.000906729 (W 0.00170221) | - | 1.79635 ± 0.00559057 (W 0.00587493) | - | 🔵 colmat 3.99× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.12935 ± 0.00502255 (W 0.00233095) | - | 7.93474 ± 9.25057 (W 0.0385371) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.335229 ± 0.00587771 (W 0.00105468) | 0.523931 ± 0.000162924 (W 0.00121054) | 0.499252 ± 0.0019938 (W 0.0018663) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `qp3/n256/b1` | 1.41547 ± 0.00262348 (W 0.00273597) | 2.70543 ± 0.00966576 (W 0.0101015) | 3.24074 ± 0.0227156 (W 0.00609372) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `qp3/n512/b1` | 7.834 ± 0.007433 (W 0.00826434) | 9.31086 ± 0.0451213 (W 0.0146215) | 21.7372 ± 0.10335 (W 0.0407548) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-aocl` |  |
| `qp3/n64/b1` | 0.085017 ± 0.000366652 (W 0.000834168) | 0.091616 ± 0.00121525 (W 0.000800362) | 0.092277 ± 0.000308248 (W 0.000175055) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 5.97707 ± 0.0095822 (W 0.00648383) | 6.84823 ± 0.323273 (W 0.00750523) | 13.2974 ± 0.11309 (W 0.803552) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.65 of the difference) | 🔵 colmat 2.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.681787 ± 0.00220152 (W 0.00195151) | 1.197 ± 0.00318677 (W 0.00350299) | 0.933078 ± 0.00817554 (W 0.00289284) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.568463 ± 0.00363227 (W 0.00179487) | 1.10972 ± 0.00519828 (W 0.00253884) | 0.973976 ± 0.00172765 (W 0.0021973) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-aocl` |  |
| `qp3/512x256/b1` | 2.78184 ± 0.00658326 (W 0.00490169) | 3.86219 ± 0.0148492 (W 0.00908267) | 6.40033 ± 0.068089 (W 0.0111555) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.47977 ± 0.00114502 (W 0.00285006) | - | 2.19537 ± 0.00603962 (W 0.0060859) | - | 🔵 colmat 1.48× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.91152 ± 0.00839357 (W 0.00341775) | - | 2.62124 ± 0.0100309 (W 0.0065968) | - | 🔵 colmat 1.37× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.19835 ± 0.082123 (W 0.0143197) | - | 12.1904 ± 0.110126 (W 0.0191625) | - | 🔵 colmat 1.69× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 8.72574 ± 0.026863 (W 0.0145102) | - | 13.6892 ± 0.0918118 (W 0.0174656) | - | 🔵 colmat 1.57× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 39.6968 ± 0.362327 (W 0.107919) | - | 71.1079 ± 2.66879 (W 0.755126) | - | 🔵 colmat 1.79× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 45.0219 ± 0.347893 (W 0.096765) | - | 73.5702 ± 1.96041 (W 1.72973) | - | 🔵 colmat 1.63× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.379548 ± 0.00109834 (W 0.00330237) | - | 0.491974 ± 0.00257502 (W 0.00169979) | - | 🔵 colmat 1.30× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.499814 ± 0.00196509 (W 0.00211163) | - | 0.5858 ± 0.00486595 (W 0.00215452) | - | 🔵 colmat 1.17× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.788 ± 0.0270055 (W 0.0308334) | - | 29.9615 ± 0.0895895 (W 0.0778936) | - | 🔵 colmat 2.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 16.3864 ± 0.0128607 (W 0.0434313) | - | 31.6145 ± 0.885017 (W 0.0418713) | - | 🔵 colmat 1.93× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.41016 ± 0.0111565 (W 0.00211447) | - | 2.41741 ± 0.0258483 (W 0.0082087) | - | 🔵 colmat 1.71× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.54819 ± 0.0135316 (W 0.0027819) | - | 2.56085 ± 0.0462952 (W 0.00885142) | - | 🔵 colmat 1.65× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.29648 ± 0.00419883 (W 0.00362689) | - | 4.13073 ± 0.01413 (W 0.497681) | - | 🔵 colmat 1.80× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.72444 ± 0.00127597 (W 0.00374405) | - | 4.55833 ± 1.11652 (W 0.0119171) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=ill]` | 10.5522 ± 0.0154674 (W 0.0260756) | - | 20.7041 ± 0.695538 (W 0.0425922) | - | 🔵 colmat 1.96× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 12.0925 ± 0.00282749 (W 0.0239788) | - | 22.1439 ± 0.220217 (W 2.95909) | - | 🔵 colmat 1.83× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.10161 ± 0.00761292 (W 0.00360108) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.11667 ± 0.00296461 (W 0.00369487) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 16.5882 ± 0.0626924 (W 0.011732) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 16.6576 ± 0.0690962 (W 0.0161805) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 106.652 ± 2.02195 (W 0.0964825) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 107.204 ± 2.31924 (W 0.13113) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.770195 ± 0.00421562 (W 0.00296275) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.779704 ± 0.00412043 (W 0.00313728) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 23.1666 ± 1.27739 (W 0.0283087) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 23.1647 ± 0.999026 (W 0.0315575) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.74954 ± 0.0141609 (W 0.00320455) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.7808 ± 0.0131354 (W 0.00593357) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.94252 ± 0.0477911 (W 0.00593271) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.96352 ± 0.0267923 (W 0.00765355) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 19.5448 ± 1.12019 (W 0.0144385) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.7206 ± 0.880211 (W 0.029647) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- measured binary SHA-256: `cfd592bd15c4794875189561ed21efcec08827e8ca0a71042774b966021d5876`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/upstream-faer --label evo2-ql-polar-aocl-j1941 --reps 5 --aa 3 --prime-ms 250 --threads 4 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T160943Z-evo2-ql-polar-aocl-j1941/`

**What was measured**

The `colmat QL/RQ, LQ, column-pivoted QR and polar (SVD, QDWH), with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-ql-polar.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-aocl` as built in this run: linked shared; aocl 5.2.0; kernel dispatched to `blis=zen5, flame=avx512`; openmp threading; config `AOCL-BLAS 5.2.0 Build 20251223; AOCL-LAPACK 5.2.0 Build 20251223, supports LAPACK 3.12.0; mapped=/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libaoclutils.so:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libblis-mt.so.5.2.0:/opt/AMD/aocl/5.2.0/gcc/lib_LP64/libflame.so:/usr/lib/x86_64-linux-gnu/libgomp.so.1.0.0`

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
  - 4T: min 2000000 kHz, mean 2936874.75 kHz, median 2968896.0 kHz; max 45.5 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 522 sample(s))  **WARNING: run0-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (27 sample(s) across 6 cell(s); recorded; run kept).**
</details>

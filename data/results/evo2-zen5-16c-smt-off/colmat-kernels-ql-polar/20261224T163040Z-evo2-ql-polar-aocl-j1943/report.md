# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T16:41:25.103047Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.62%, worst 21021.15% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 127 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.66%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.254971 ± 0.00525607 (W 0.00308826) | 1.09828 ± 0.0154062 (W 0.0138597) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.279491 ± 0.00128312 (W 0.0018298) | 0.972239 ± 0.0162132 (W 0.0095771) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.656079 ± 0.00433615 (W 0.00177305) | 3.82306 ± 0.125276 (W 0.433235) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.07582 ± 0.0077548 (W 0.00781261) | 3.00377 ± 0.099994 (W 0.0238443) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.31077 ± 0.0405143 (W 0.00700831) | 18.8038 ± 0.633671 (W 0.737439) | - | 🔵 colmat 8.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.72654 ± 0.013576 (W 0.0105786) | 11.1631 ± 0.882034 (W 1.49681) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.074588 ± 0.000537212 (W 0.00158073) | 0.32058 ± 0.00602772 (W 0.00646438) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.058708 ± 0.000104548 (W 0.000485263) | 0.289071 ± 35.0817 (W 0.00401943) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.2519 ± 0.00413489 (W 0.00916035) | 17.6685 ± 0.50063 (W 6.08327) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 3.2308 ± 0.010753 (W 0.00696407) | 8.03661 ± 0.0763848 (W 0.15043) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.628009 ± 0.0101274 (W 0.00868747) | 3.23371 ± 0.10756 (W 0.0991392) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.750146 ± 0.00483548 (W 0.00829962) | 1.39353 ± 0.0196576 (W 0.0116873) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.383717 ± 0.00939147 (W 0.00578902) | 1.90213 ± 0.0187309 (W 0.0149352) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.523333 ± 0.00681186 (W 0.00316378) | 1.3155 ± 0.0147262 (W 0.0265411) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.27105 ± 0.0097386 (W 0.00504059) | 8.06379 ± 0.249745 (W 0.077439) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.86428 ± 0.00893707 (W 0.00505986) | 4.50152 ± 0.465725 (W 0.97657) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.25558 ± 0.000664099 (W 0.00410164) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.698587 ± 0.0118651 (W 0.00247908) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.31405 ± 0.0111446 (W 0.0368324) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.065228 ± 0.000570993 (W 0.000776099) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.43472 ± 0.00614336 (W 0.0086058) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.708557 ± 0.0151258 (W 0.00763638) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.424056 ± 0.00987652 (W 0.00435861) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.3714 ± 0.00928267 (W 0.0112956) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.179794 ± 0.00115185 (W 0.00126273) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.584691 ± 0.00420169 (W 0.00220658) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.85386 ± 0.0127881 (W 0.00558869) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037099 ± 0.000353836 (W 8.16701e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.735946 ± 0.0037602 (W 0.00326375) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.126116 ± 0.000606218 (W 0.000970515) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.224373 ± 0.00225036 (W 0.00180625) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.627309 ± 0.00605066 (W 0.00259406) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.248752 ± 0.00179382 (W 0.00203202) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.636117 ± 0.00285759 (W 0.00190096) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.08403 ± 0.00582189 (W 0.00576504) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.082837 ± 0.000485788 (W 0.00163878) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.794883 ± 0.00520211 (W 0.00202162) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.129986 ± 0.000385357 (W 0.000932595) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.239202 ± 0.0035629 (W 0.00492917) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.662098 ± 0.000790473 (W 0.00253886) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.33778 ± 0.00296434 (W 0.00325434) | 8.75099 ± 0.0226023 (W 0.0450488) | - | 🔵 colmat 25.91× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.36932 ± 0.00788398 (W 0.00834712) | 66.5752 ± 0.0882903 (W 0.198897) | - | 🔵 colmat 48.62× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 4.49133 ± 0.0400836 (W 0.0320121) | 729.406 ± 343.985 (W 87.2614) | - | 🔵 colmat 162.40× faster than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.057508 ± 0.00117902 (W 0.000265104) | 1.14702 ± 0.0021781 (W 0.00237809) | - | 🔵 colmat 19.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.85081 ± 0.0260577 (W 0.0143851) | 530.754 ± 39.1566 (W 77.4143) | - | 🔵 colmat 186.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.655729 ± 0.00209199 (W 0.003757) | 33.6616 ± 18.1173 (W 15.766) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/256x128/b1` | 0.675248 ± 0.00261508 (W 0.00377227) | 20.9954 ± 7.20352 (W 8.73694) | - | 🔵 colmat 31.09× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/512x256/b1` | 2.10463 ± 0.0307615 (W 0.0374627) | 171.931 ± 1.31517 (W 9.03464) | - | 🔵 colmat 81.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.47718 ± 0.00217839 (W 0.00455054) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.90657 ± 0.00106092 (W 0.00617437) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.3034 ± 0.0202654 (W 0.0119619) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.10651 ± 0.0116217 (W 0.0146004) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 22.1126 ± 0.74986 (W 0.490454) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 28.7281 ± 0.651042 (W 0.122626) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.315099 ± 0.0003605 (W 0.00234936) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.441206 ± 0.00357213 (W 0.001685) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 8.56658 ± 0.353111 (W 0.382698) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 10.0719 ± 0.0162729 (W 0.0185167) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.937801 ± 0.000934166 (W 0.00400223) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.08066 ± 0.00930183 (W 0.00571537) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.91825 ± 0.00231383 (W 0.00425459) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.36396 ± 0.0065985 (W 0.00836889) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 6.86632 ± 0.190644 (W 0.00982905) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 8.96651 ± 0.0650615 (W 0.928882) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.13966 ± 0.0114878 (W 0.00755661) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.18974 ± 0.0112955 (W 0.00949535) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.95006 ± 0.0323655 (W 0.02787) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 8.12692 ± 0.0815339 (W 0.0724635) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 37.8769 ± 0.506703 (W 0.101094) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 38.1869 ± 0.378737 (W 0.187216) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.489364 ± 0.00551803 (W 0.00438972) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.498082 ± 0.00369141 (W 0.0035188) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 11.0656 ± 0.0786111 (W 0.0393875) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 11.4095 ± 0.0951344 (W 0.0260602) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.11512 ± 0.0231141 (W 0.00711953) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.09456 ± 0.0213086 (W 0.00582108) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.55559 ± 0.126277 (W 0.012482) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.63968 ± 0.0981266 (W 0.0104489) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=ill]` | 9.51907 ± 0.0523217 (W 0.0299546) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 9.80503 ± 0.405724 (W 0.049819) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.192264 ± 0.00240208 (W 0.00125443) | 0.848702 ± 0.0184204 (W 0.00928098) | 0.515633 ± 0.00148919 (W 0.00681452) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.276841 ± 0.00178572 (W 0.00179391) | 0.93755 ± 0.0102446 (W 0.00915592) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.60671 ± 0.00268912 (W 0.0027341) | 2.6313 ± 0.0149228 (W 0.315093) | 2.92437 ± 1.86686 (W 8.95696) | 🔵 colmat 4.34× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.01551 ± 0.00118403 (W 0.00518556) | 2.82706 ± 0.134848 (W 0.0807513) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.93611 ± 0.00367945 (W 0.005401) | 9.04665 ± 1.65643 (W 0.565221) | 59.4419 ± 6.74269 (W 57.5712) | 🔵 colmat 4.67× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.48488 ± 7.00756 (W 0.275761) | 9.30968 ± 1.03222 (W 0.360363) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.049618 ± 0.000422177 (W 0.000391347) | 0.28571 ± 0.00167767 (W 0.00488601) | 0.131666 ± 0.00371031 (W 0.00440365) | 🔵 colmat 5.76× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.057008 ± 0.000175594 (W 0.000486487) | 0.285901 ± 0.00567498 (W 0.00364895) | - | 🔵 colmat 5.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.91516 ± 0.0143614 (W 0.00790883) | 7.32137 ± 0.31723 (W 9.92895) | 6.94269 ± 0.0522166 (W 5.92157) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 2.98948 ± 0.0060228 (W 0.00963045) | 7.26185 ± 2.50864 (W 0.452488) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.449724 ± 0.00484353 (W 0.00408518) | 1.26602 ± 0.0222383 (W 0.133407) | 0.753735 ± 0.00890463 (W 0.0064551) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.691958 ± 0.00343535 (W 0.00400831) | 1.39751 ± 0.0883668 (W 0.508867) | - | 🔵 colmat 2.02× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.332539 ± 0.00288495 (W 0.00300735) | 1.25325 ± 0.0236657 (W 0.00958667) | 1.41644 ± 0.0456104 (W 0.0283019) | 🔵 colmat 3.77× faster than `faer` | 🔵 colmat 4.26× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.505614 ± 0.00116167 (W 0.00326636) | 1.38776 ± 0.0565539 (W 0.0302742) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.13282 ± 0.00439008 (W 0.00480804) | 3.82553 ± 1.08168 (W 0.508711) | 5.12984 ± 5.26375 (W 0.0942251) | 🔵 colmat 3.38× faster than `faer` (marginal: spread 0.71 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.7614 ± 0.00606791 (W 0.0512994) | 4.07878 ± 0.0906145 (W 0.0882106) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.249442 ± 0.00306018 (W 0.00228402) | - | 0.292541 ± 0.00199113 (W 0.00146147) | - | 🔵 colmat 1.17× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.633017 ± 0.00196714 (W 0.00232465) | - | 3.14044 ± 0.0674851 (W 3.63277) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here |
| `ql/n512/b1` | 2.0873 ± 0.00447133 (W 0.0035485) | - | 38.8583 ± 15.6453 (W 28.4225) | - | 🔵 colmat 18.62× faster than `lapack-aocl` (marginal: spread 0.83 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.083038 ± 0.000796097 (W 0.000568714) | - | 0.048698 ± 0.000915278 (W 0.000159735) | - | 🔴 colmat 1.71× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.46892 ± 0.0183248 (W 0.0172294) | - | 9.21867 ± 0.168343 (W 3.82244) | - | 🔵 colmat 3.73× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.650099 ± 0.00706989 (W 0.00147312) | - | 0.718317 ± 0.0011611 (W 0.00495175) | - | 🔵 colmat 1.10× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.376857 ± 0.000841291 (W 0.00225834) | - | 0.740505 ± 0.00117811 (W 0.00232252) | - | 🔵 colmat 1.96× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.30215 ± 0.00510099 (W 0.00233216) | - | 5.47744 ± 0.121158 (W 0.869145) | - | 🔵 colmat 4.21× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.362079 ± 0.00244467 (W 0.00333274) | - | 0.582101 ± 0.00330317 (W 0.00753509) | - | 🔵 colmat 1.61× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.759873 ± 0.0193478 (W 0.00302963) | - | 3.00719 ± 0.018635 (W 0.0197698) | - | 🔵 colmat 3.96× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.67269 ± 0.139421 (W 0.0253435) | - | 34.8565 ± 12.3686 (W 11.0223) | - | 🔵 colmat 13.04× faster than `lapack-aocl` (marginal: spread 0.77 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.112536 ± 0.00152027 (W 0.00156838) | - | 0.060618 ± 0.000754387 (W 0.000860657) | - | 🔴 colmat 1.86× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.900071 ± 0.0129052 (W 0.00277996) | - | 8.1041 ± 0.0958799 (W 0.0422935) | - | 🔵 colmat 9.00× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.133716 ± 0.000452869 (W 0.00139372) | - | 1.52874 ± 0.190694 (W 0.00501699) | - | 🔵 colmat 11.43× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/256x128/b1` | 0.266722 ± 0.00984776 (W 0.00252835) | - | 0.943239 ± 0.00515347 (W 0.0101997) | - | 🔵 colmat 3.54× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/512x256/b1` | 0.784965 ± 0.0110832 (W 0.00380755) | - | 4.926 ± 0.443375 (W 0.0361806) | - | 🔵 colmat 6.28× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.372678 ± 0.00294409 (W 0.00434737) | - | 0.491424 ± 0.00812733 (W 0.00198863) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.794992 ± 0.00200089 (W 0.00391093) | - | 3.3559 ± 0.0652831 (W 4.46604) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here |
| `rq/n512/b1` | 2.75409 ± 0.0124355 (W 0.011566) | - | 33.0408 ± 6.31612 (W 25.3885) | - | 🔵 colmat 12.00× faster than `lapack-aocl` (marginal: spread 0.84 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.113566 ± 0.00163502 (W 0.00148711) | - | 0.063978 ± 0.000676782 (W 0.000836212) | - | 🔴 colmat 1.78× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.08074 ± 0.0028819 (W 0.00534211) | - | 6.51299 ± 6.0298 (W 27.9435) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.152125 ± 0.000436157 (W 0.00126912) | - | 0.493983 ± 0.0119896 (W 0.00426371) | - | 🔵 colmat 3.25× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.282431 ± 0.00416494 (W 0.00187441) | - | 0.88301 ± 0.00369358 (W 0.0137864) | - | 🔵 colmat 3.13× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.843973 ± 0.00739689 (W 0.00524354) | - | 15.7119 ± 7.53734 (W 12.6385) | - | 🔵 colmat 18.62× faster than `lapack-aocl` (marginal: spread 0.99 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.31062 ± 0.00166483 (W 0.00259664) | 0.308759 ± 0.00101001 (W 0.00265475) | 0.228982 ± 0.00136986 (W 0.00101895) | · | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `qp3/n256/b1` | 1.33139 ± 0.00495604 (W 0.00868701) | 1.59256 ± 0.00535571 (W 0.00995045) | 1.31083 ± 0.0134719 (W 0.00531515) | 🔵 colmat 1.20× faster than `faer` | · |  |
| `qp3/n512/b1` | 4.24202 ± 0.0335693 (W 0.02102) | 5.17646 ± 0.00619726 (W 0.0323379) | 10.8029 ± 0.366296 (W 0.0605591) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.044599 ± 0.000134525 (W 7.9387e-05) | 0.079467 ± 0.00113197 (W 0.00144586) | 0.039828 ± 0.00030502 (W 0.000261716) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.67743 ± 0.0392495 (W 0.023665) | 3.47087 ± 0.0514957 (W 0.0373928) | 5.92426 ± 0.0343036 (W 0.0102317) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 0.553092 ± 0.00157116 (W 0.0066468) | 0.660129 ± 32.2159 (W 0.00862499) | 0.433256 ± 0.00501164 (W 0.00605058) | · | 🔴 colmat 1.28× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/256x128/b1` | 0.636729 ± 0.00341492 (W 0.00591392) | 0.58007 ± 0.001063 (W 0.00432694) | 0.486571 ± 0.00185778 (W 0.00221281) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` |  |
| `qp3/512x256/b1` | 1.91827 ± 0.0210329 (W 0.0072621) | 2.45057 ± 0.0799984 (W 0.0128825) | 2.86805 ± 0.0628583 (W 0.00471176) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.46797 ± 0.00690234 (W 0.00407899) | - | 1.91256 ± 0.0117112 (W 0.0158538) | - | 🔵 colmat 1.30× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.90316 ± 0.0136237 (W 0.00304334) | - | 2.42728 ± 2.31058 (W 12.7771) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=ill]` | 5.28635 ± 0.0123011 (W 0.0254318) | - | 8.09127 ± 9.1933 (W 0.567906) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 7.13004 ± 0.0122777 (W 0.0149963) | - | 36.3031 ± 27.9619 (W 19.3498) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 19.7104 ± 0.0771494 (W 0.203547) | - | 111.217 ± 58.5636 (W 24.351) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 26.0307 ± 0.0317469 (W 0.0588154) | - | 200.255 ± 93.4949 (W 31.1195) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.312809 ± 0.00532613 (W 0.00207395) | - | 0.711167 ± 0.0323614 (W 0.017201) | - | 🔵 colmat 2.27× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=well]` | 0.431865 ± 0.000832839 (W 0.00210739) | - | 0.903948 ± 3.15513 (W 0.189049) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 8.05819 ± 0.0193702 (W 0.0120945) | - | 14.6891 ± 1.75648 (W 4.14524) | - | 🔵 colmat 1.82× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 9.68213 ± 0.00103824 (W 0.0185699) | - | 22.1628 ± 17.6636 (W 10.239) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.902062 ± 0.00355688 (W 0.00351626) | - | 1.64007 ± 0.0333279 (W 1.74293) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.04 ± 0.00827219 (W 0.00345948) | - | 1.7653 ± 0.0217824 (W 0.0230553) | - | 🔵 colmat 1.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.91682 ± 0.0498253 (W 0.00514085) | - | 2.83134 ± 3.517 (W 2.64634) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/256x128/b1 [cond=well]` | 2.34194 ± 0.00957339 (W 0.00340614) | - | 3.33179 ± 0.963557 (W 2.61543) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=ill]` | 6.60056 ± 0.020883 (W 0.0616906) | - | 19.8009 ± 8.2789 (W 7.2613) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 8.51084 ± 0.0280501 (W 0.0134755) | - | 15.6333 ± 2.77831 (W 19.7827) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.15708 ± 0.00948541 (W 0.00756029) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.19614 ± 0.0482075 (W 0.011889) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.88809 ± 0.193349 (W 0.0209456) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 8.02031 ± 0.0690323 (W 0.0191895) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 40.5824 ± 0.463913 (W 1.42655) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 41.1161 ± 1.75646 (W 1.16569) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.489274 ± 0.00394207 (W 0.00270768) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.496664 ± 0.00244651 (W 0.0026302) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 10.9648 ± 0.132928 (W 0.0151153) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 12.0338 ± 0.730127 (W 0.0288556) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.03482 ± 0.00110731 (W 0.00505028) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.05686 ± 0.00354889 (W 0.00291375) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.5857 ± 0.0127617 (W 0.00934356) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.64476 ± 0.0122966 (W 0.014681) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 11.2515 ± 0.665008 (W 0.0409863) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 10.3657 ± 0.0868767 (W 0.124863) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.496053 ± 0.00687478 (W 0.00424476) | 1.41029 ± 0.0535849 (W 0.0262902) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.617048 ± 0.00266005 (W 0.0031993) | 1.3041 ± 0.0386801 (W 0.0150431) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.338 ± 0.00492293 (W 0.00371428) | 5.30394 ± 0.246123 (W 0.0369442) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.06615 ± 0.0126751 (W 0.00617183) | 4.85877 ± 0.624511 (W 0.364598) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.52729 ± 0.0477863 (W 0.00780999) | 21.8247 ± 1.02447 (W 0.443344) | - | 🔵 colmat 4.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.14072 ± 0.0267362 (W 0.0175474) | 22.569 ± 5.13867 (W 11.6863) | - | 🔵 colmat 3.16× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.123916 ± 0.000783518 (W 0.000998747) | 0.430666 ± 0.00579205 (W 0.00811523) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.138815 ± 0.000859771 (W 0.00153723) | 0.395597 ± 0.00756257 (W 0.00529458) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.50581 ± 0.00454726 (W 0.0385857) | 32.5945 ± 10.0492 (W 7.56064) | - | 🔵 colmat 7.23× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 6.25221 ± 0.0140855 (W 0.00983552) | 15.2873 ± 8.09753 (W 2.5592) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.988538 ± 0.00154446 (W 0.00560918) | 3.50927 ± 0.0155033 (W 1.24154) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.3634 ± 0.00880047 (W 0.00233821) | 1.90759 ± 0.0123441 (W 0.0175443) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.730778 ± 0.270994 (W 0.00465407) | 2.34857 ± 0.0308806 (W 0.0282364) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.99125 ± 0.00259111 (W 0.00687687) | 1.74063 ± 0.0503195 (W 0.0163039) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 2.4436 ± 0.0194156 (W 0.00491097) | 13.022 ± 0.483036 (W 1.76338) | - | 🔵 colmat 5.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.4768 ± 0.0116303 (W 0.0098148) | 6.85157 ± 0.746533 (W 0.34891) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.484585 ± 0.00256241 (W 0.00232109) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.29137 ± 0.00391254 (W 0.00328771) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.47729 ± 0.0389324 (W 0.0122098) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.122436 ± 0.00060575 (W 0.00125946) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.33705 ± 0.0114291 (W 0.0116777) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.06856 ± 0.0048991 (W 0.0936607) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.733426 ± 0.00441417 (W 0.00295675) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.42975 ± 0.0105279 (W 0.00579427) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.395851 ± 0.00462459 (W 0.00232473) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.12488 ± 0.00392999 (W 0.00199845) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.74508 ± 0.0194936 (W 0.00602199) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.10017 ± 0.000789956 (W 9.44309e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.53094 ± 0.00647782 (W 0.00407451) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.289191 ± 0.00267614 (W 0.00251227) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.433547 ± 0.00340492 (W 0.00218132) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.25163 ± 0.00245281 (W 0.00395544) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.4461 ± 0.00321914 (W 0.00198622) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.3125 ± 0.00434855 (W 0.00439937) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.3541 ± 0.0190335 (W 0.00476547) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.147385 ± 0.000559277 (W 0.000569062) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.6705 ± 0.000316203 (W 0.0182006) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.27767 ± 0.00137434 (W 0.0023172) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.479114 ± 0.00310162 (W 0.00164397) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.42868 ± 0.00382094 (W 0.00121063) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.593221 ± 0.00304503 (W 0.00304839) | 9.38585 ± 0.107109 (W 0.100693) | - | 🔵 colmat 15.82× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 2.02613 ± 0.0321696 (W 0.0121656) | 75.0791 ± 1.80175 (W 0.171382) | - | 🔵 colmat 37.06× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 6.77948 ± 0.0506033 (W 0.015227) | 702.562 ± 57.0789 (W 78.3096) | - | 🔵 colmat 103.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.126215 ± 0.00121535 (W 0.000859837) | 1.23266 ± 0.00155918 (W 0.00143737) | - | 🔵 colmat 9.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.64287 ± 0.0265435 (W 0.0113841) | 464.834 ± 25.5807 (W 25.4222) | - | 🔵 colmat 100.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.911982 ± 0.00839318 (W 0.00243562) | 27.8108 ± 13.8114 (W 0.211393) | - | 🔵 colmat 30.49× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/256x128/b1` | 1.03582 ± 0.00873346 (W 0.0118859) | 22.3693 ± 8.71317 (W 5.02902) | - | 🔵 colmat 21.60× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/512x256/b1` | 3.11631 ± 0.0397091 (W 0.0109785) | 257.74 ± 54.241 (W 60.1442) | - | 🔵 colmat 82.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.13282 ± 0.0324951 (W 0.00587323) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 2.70756 ± 0.00986951 (W 0.00712402) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 8.17644 ± 0.181006 (W 0.0973081) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 10.1213 ± 0.152594 (W 0.107387) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 33.4599 ± 0.11555 (W 0.0561266) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 38.9153 ± 0.0496037 (W 0.103252) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.507313 ± 0.0013668 (W 0.00271387) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.61899 ± 0.0030327 (W 0.00432411) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.6491 ± 1.74098 (W 0.344719) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 16.8601 ± 0.784091 (W 0.244242) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.61204 ± 0.011286 (W 0.00989043) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.72209 ± 0.00829769 (W 0.00697302) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 3.09918 ± 0.0106096 (W 0.00745075) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 3.53333 ± 0.00509269 (W 0.00765179) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.3545 ± 0.0129398 (W 0.0255822) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.4165 ± 0.458731 (W 0.0664976) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.83612 ± 0.0157484 (W 0.0129869) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.89696 ± 0.00614657 (W 0.0124912) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.631 ± 0.0818378 (W 0.696324) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.6255 ± 0.0501538 (W 0.0309952) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 63.1653 ± 0.144312 (W 0.216837) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 63.4623 ± 0.544512 (W 0.332271) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.20006 ± 0.00659779 (W 0.00458664) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.21611 ± 0.00859044 (W 0.00246956) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 20.6337 ± 0.701332 (W 0.106285) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.1673 ± 0.0266486 (W 0.0242177) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.28095 ± 0.00539005 (W 0.00427875) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.33118 ± 0.00431022 (W 0.00817131) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.5312 ± 0.0102608 (W 0.0137264) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.62432 ± 0.0052819 (W 0.0109779) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 17.7324 ± 1.2444 (W 0.0414305) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.7853 ± 0.0274048 (W 0.0538969) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.418935 ± 0.0031688 (W 0.00207763) | 1.12349 ± 0.0068233 (W 0.0127033) | 1.07696 ± 0.0327519 (W 0.0230661) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.620099 ± 0.00170561 (W 0.00325887) | 1.29126 ± 0.0143543 (W 0.0259291) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.21571 ± 0.0100495 (W 0.00500247) | 3.56764 ± 0.0453854 (W 0.0582904) | 4.39413 ± 0.627714 (W 0.123647) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.01991 ± 0.0106761 (W 0.00802297) | 4.56154 ± 0.0866962 (W 1.90067) | - | 🔵 colmat 2.26× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.00926 ± 0.0269459 (W 0.343217) | 17.268 ± 10.0365 (W 5.60406) | 39.5455 ± 15.1124 (W 16.1467) | · | 🔵 colmat 9.86× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n512/b1 [api-inclusive]` | 6.93767 ± 0.110726 (W 0.0308282) | 17.6619 ± 11.0711 (W 7.11517) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.100177 ± 0.000336502 (W 0.000786905) | 0.351449 ± 0.00394933 (W 0.00366754) | 0.340558 ± 0.00543475 (W 0.00553098) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 3.40× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.141085 ± 0.000610686 (W 0.00190611) | 0.390386 ± 0.000719419 (W 0.00473355) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 3.81801 ± 0.00931695 (W 0.00915006) | 10.414 ± 0.198475 (W 0.8609) | 11.5446 ± 0.263571 (W 0.126064) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 5.99538 ± 0.0096932 (W 0.0131237) | 13.3931 ± 1.46578 (W 3.17722) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.804175 ± 0.00177833 (W 0.00976527) | 1.76216 ± 0.0261743 (W 0.0180187) | 1.52664 ± 0.0114068 (W 0.0156348) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.3132 ± 0.00411507 (W 0.00586849) | 1.95877 ± 0.0160236 (W 0.00690792) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.639099 ± 0.00244225 (W 0.00512935) | 1.60261 ± 0.0539957 (W 0.0118228) | 1.64439 ± 13.8708 (W 1.65937) | 🔵 colmat 2.51× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.96293 ± 0.000819219 (W 0.0070512) | 1.72996 ± 0.0107571 (W 0.013092) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.11372 ± 0.0143353 (W 0.00605099) | 6.48444 ± 3.84314 (W 5.52497) | 6.597 ± 0.0928094 (W 0.432167) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 3.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.37057 ± 0.0188076 (W 0.0137405) | 6.44106 ± 6.81458 (W 0.296231) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.443321 ± 0.00348447 (W 0.00174103) | - | 0.681618 ± 0.00357807 (W 0.00212101) | - | 🔵 colmat 1.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.31481 ± 0.00496086 (W 0.00387636) | - | 6.30556 ± 13.665 (W 7.45272) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n512/b1` | 4.3451 ± 0.0019221 (W 0.00537392) | - | 21.6158 ± 2.57575 (W 6.78859) | - | 🔵 colmat 4.97× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.146735 ± 0.000847368 (W 0.0012002) | - | 0.112886 ± 0.000542006 (W 0.000177917) | - | 🔴 colmat 1.30× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.66731 ± 0.08605 (W 0.00565274) | - | 16.7776 ± 1.67464 (W 6.89063) | - | 🔵 colmat 3.59× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 1.18606 ± 0.00131226 (W 0.0094242) | - | 1.58607 ± 0.00368043 (W 0.00796303) | - | 🔵 colmat 1.34× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.775196 ± 0.00384594 (W 0.0027522) | - | 1.51921 ± 0.00360197 (W 0.00166162) | - | 🔵 colmat 1.96× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.51857 ± 0.00500788 (W 0.00431545) | - | 8.57756 ± 0.162087 (W 1.01287) | - | 🔵 colmat 3.41× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.478331 ± 0.00283302 (W 0.00213527) | - | 1.09092 ± 0.00917706 (W 0.00296831) | - | 🔵 colmat 2.28× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.33501 ± 0.0078463 (W 0.00541797) | - | 7.69785 ± 0.0930963 (W 0.362256) | - | 🔵 colmat 5.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.66645 ± 0.0745519 (W 0.0124207) | - | 32.743 ± 10.4042 (W 12.4641) | - | 🔵 colmat 7.02× faster than `lapack-aocl` (marginal: spread 0.65 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.1699 ± 0.00109001 (W 0.00213826) | - | 0.15462 ± 0.00143018 (W 0.000882683) | - | 🔴 colmat 1.10× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.84661 ± 0.0670267 (W 0.0124542) | - | 11.9744 ± 1.90018 (W 0.746242) | - | 🔵 colmat 6.48× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/1024x64/b1` | 0.277101 ± 0.00497574 (W 0.00138805) | - | 1.04647 ± 0.0125137 (W 0.00233549) | - | 🔵 colmat 3.78× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.471015 ± 0.00283415 (W 0.00210288) | - | 1.77381 ± 0.0052296 (W 0.00517174) | - | 🔵 colmat 3.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.51009 ± 0.0142424 (W 0.00406336) | - | 9.58547 ± 0.907623 (W 0.576017) | - | 🔵 colmat 6.35× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.509751 ± 0.00470418 (W 0.00298217) | - | 1.03671 ± 0.0109901 (W 0.00420691) | - | 🔵 colmat 2.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.37068 ± 0.00233725 (W 0.00245024) | - | 7.92909 ± 0.559119 (W 0.948598) | - | 🔵 colmat 5.78× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n512/b1` | 4.90887 ± 0.00918893 (W 0.00622344) | - | 35.4154 ± 3.00677 (W 17.6022) | - | 🔵 colmat 7.21× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.168844 ± 0.00195088 (W 0.00137356) | - | 0.15667 ± 0.000864335 (W 0.00105871) | - | 🔴 colmat 1.08× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.96624 ± 0.0702877 (W 0.0192369) | - | 12.1177 ± 0.162347 (W 0.582778) | - | 🔵 colmat 6.16× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.294141 ± 0.00127602 (W 0.00178931) | - | 0.90895 ± 0.00502195 (W 0.00348902) | - | 🔵 colmat 3.09× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.488375 ± 0.00626046 (W 0.00222351) | - | 1.61968 ± 0.00884986 (W 0.00394889) | - | 🔵 colmat 3.32× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.54715 ± 0.0147464 (W 0.00532961) | - | 9.03905 ± 0.180689 (W 1.37493) | - | 🔵 colmat 5.84× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.566352 ± 0.0095799 (W 0.00494694) | 0.579341 ± 0.00249165 (W 0.00427103) | 0.507834 ± 0.00583062 (W 0.00147761) | · | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `qp3/n256/b1` | 1.985 ± 0.0327882 (W 0.0146469) | 2.99845 ± 0.00808708 (W 0.00855939) | 3.67452 ± 0.940624 (W 0.00887794) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` (marginal: spread 0.97 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/n512/b1` | 6.49684 ± 0.0681848 (W 0.0120577) | 8.7758 ± 0.263292 (W 0.123065) | 23.706 ± 0.695563 (W 1.54381) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.110626 ± 0.00125831 (W 0.000821864) | 0.121766 ± 0.00133422 (W 0.00219094) | 0.093157 ± 0.000453578 (W 0.000171697) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.28822 ± 0.019368 (W 0.0122832) | 5.93963 ± 0.0519473 (W 0.0260596) | 14.3262 ± 14.0757 (W 7.46665) | 🔵 colmat 1.39× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/1024x64/b1` | 0.791974 ± 0.00937086 (W 0.00333119) | 1.30697 ± 0.00234764 (W 0.00895791) | 0.92468 ± 0.00476943 (W 0.00421153) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.931729 ± 0.00298976 (W 0.00587901) | 1.16963 ± 0.0028968 (W 0.00485467) | 0.975421 ± 0.00710762 (W 0.00147302) | 🔵 colmat 1.26× faster than `faer` | · |  |
| `qp3/512x256/b1` | 2.89814 ± 0.0278058 (W 0.00918987) | 4.12948 ± 0.064514 (W 0.014934) | 7.18025 ± 8.44129 (W 0.0834281) | 🔵 colmat 1.42× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.1429 ± 0.00595273 (W 0.0117257) | - | 4.2564 ± 1.53437 (W 13.3131) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n128/b1 [cond=well]` | 2.74988 ± 0.00293348 (W 0.00944723) | - | 15.4641 ± 8.28427 (W 13.0141) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=ill]` | 8.32503 ± 0.249375 (W 0.0234374) | - | 14.5237 ± 3.49617 (W 9.28292) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 10.0139 ± 0.0290154 (W 0.0203486) | - | 18.965 ± 2.46638 (W 12.1828) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 31.6457 ± 0.0962594 (W 0.213063) | - | 66.9322 ± 9.67639 (W 14.7492) | - | 🔵 colmat 2.12× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 36.8845 ± 0.162801 (W 0.0717639) | - | 95.4799 ± 10.5711 (W 31.0612) | - | 🔵 colmat 2.59× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.502824 ± 0.00173304 (W 0.00311585) | - | 0.729185 ± 0.0139086 (W 0.0285538) | - | 🔵 colmat 1.45× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.619849 ± 0.00251089 (W 0.00344549) | - | 0.862181 ± 1.37311 (W 0.0287104) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.7763 ± 0.0525122 (W 0.0265428) | - | 97.2184 ± 39.2388 (W 57.7458) | - | 🔵 colmat 7.06× faster than `lapack-aocl` (marginal: spread 0.85 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 15.1545 ± 0.0251926 (W 0.0317358) | - | 98.8938 ± 32.502 (W 41.8226) | - | 🔵 colmat 6.53× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.63312 ± 0.00283795 (W 0.00536319) | - | 2.3658 ± 0.00874809 (W 0.0106446) | - | 🔵 colmat 1.45× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.75651 ± 0.0119574 (W 0.00730284) | - | 4.16976 ± 2.00514 (W 10.813) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/256x128/b1 [cond=ill]` | 3.10591 ± 0.00810568 (W 0.0133368) | - | 11.3739 ± 4.09224 (W 9.9738) | - | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/256x128/b1 [cond=well]` | 3.51715 ± 0.0231024 (W 0.00775114) | - | 8.69638 ± 8.33396 (W 13.8605) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=ill]` | 11.2496 ± 0.0435164 (W 0.0398943) | - | 30.8366 ± 2.02273 (W 19.4019) | - | 🔵 colmat 2.74× faster than `lapack-aocl` (marginal: spread 0.99 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 12.6672 ± 0.0425717 (W 0.0201939) | - | 45.9103 ± 38.5918 (W 26.9158) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.76883 ± 0.0479719 (W 0.0111544) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.89352 ± 0.270196 (W 0.0820499) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.6294 ± 0.309596 (W 0.0504236) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.6636 ± 0.0753443 (W 0.135308) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 64.2699 ± 0.105738 (W 0.197234) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 65.0495 ± 0.258315 (W 0.118135) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.19317 ± 0.00345207 (W 0.0044408) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.20848 ± 0.0132098 (W 0.00840722) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 18.9817 ± 1.47726 (W 1.30872) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 19.9398 ± 3.26423 (W 0.0382886) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.29739 ± 0.0495187 (W 0.00532241) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.30877 ± 0.0393026 (W 0.0108769) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.59034 ± 0.0109293 (W 0.0120969) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.67829 ± 0.0243025 (W 0.0216609) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 18.5779 ± 1.23134 (W 0.0243461) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.038 ± 0.788415 (W 0.0251561) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/upstream-faer --label evo2-ql-polar-aocl-j1943 --reps 5 --aa 3 --prime-ms 250 --threads 16 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T163040Z-evo2-ql-polar-aocl-j1943/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2925027.968 kHz, median 2971150.0 kHz; max 51.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 551 sample(s))  **WARNING: run0-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (71 sample(s) across 6 cell(s); recorded; run kept).**
</details>

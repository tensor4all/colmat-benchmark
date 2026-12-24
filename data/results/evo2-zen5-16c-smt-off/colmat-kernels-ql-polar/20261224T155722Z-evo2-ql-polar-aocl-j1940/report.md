# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T16:09:32.604207Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.73%, worst 17.96% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 26 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.19%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.250992 ± 0.000673375 (W 0.0010581) | 0.433317 ± 0.00493415 (W 0.000566183) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.284171 ± 0.000644418 (W 0.00106898) | 0.339659 ± 0.00174543 (W 0.00403219) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.37197 ± 0.00699836 (W 0.00581436) | 2.26864 ± 0.0113309 (W 0.00598192) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.54889 ± 0.0101703 (W 0.00257473) | 1.64037 ± 0.0196639 (W 0.0026056) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.88071 ± 0.0544242 (W 0.0151702) | 19.6899 ± 0.128868 (W 0.0116489) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 8.94411 ± 0.140747 (W 0.0106291) | 10.7019 ± 0.0252724 (W 0.0109842) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.067838 ± 0.0003418 (W 0.000625063) | 0.108917 ± 0.000220878 (W 0.00118509) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.048799 ± 7.10422e-05 (W 0.000206008) | 0.073158 ± 0.000281177 (W 0.000228813) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.39901 ± 0.0191595 (W 0.0162211) | 13.5434 ± 0.0723581 (W 0.016195) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.69521 ± 0.0142614 (W 0.00745271) | 7.81407 ± 0.0190535 (W 0.00537737) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.723557 ± 0.00364927 (W 0.00193224) | 1.37938 ± 0.00488023 (W 0.00412758) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.844681 ± 0.00407818 (W 0.00195974) | 0.937101 ± 0.00290545 (W 0.0134173) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.551513 ± 0.00468704 (W 0.0019021) | 0.894932 ± 0.00336097 (W 0.00213787) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.612971 ± 0.0021698 (W 0.00192416) | 0.667999 ± 0.001245 (W 0.00131254) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.24995 ± 0.0881428 (W 0.00385963) | 5.7053 ± 0.248836 (W 0.00441819) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.33032 ± 0.0113581 (W 0.00432058) | 3.97575 ± 0.111219 (W 0.00866672) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.257071 ± 0.0015127 (W 0.000971118) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.2414 ± 0.00247687 (W 0.00278543) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 8.43948 ± 0.3923 (W 0.00908687) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.069758 ± 0.000281704 (W 0.000175043) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.41051 ± 0.0152964 (W 0.00468098) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.741446 ± 0.00181157 (W 0.00279959) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.513614 ± 0.00133268 (W 0.00205676) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.64004 ± 0.00637204 (W 0.00472088) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.180344 ± 0.00151962 (W 0.000898012) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.03298 ± 0.00526316 (W 0.000808457) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.16575 ± 0.0790876 (W 0.00231493) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037299 ± 7.14866e-05 (W 0.000106274) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 2.89303 ± 0.00694163 (W 0.00229052) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.30157 ± 0.000779817 (W 0.00142284) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.3211 ± 0.000485644 (W 0.00101594) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.63416 ± 0.0129654 (W 0.0023259) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.241312 ± 0.00109134 (W 0.00075921) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.11004 ± 0.000417901 (W 0.00127842) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 6.63689 ± 0.0141646 (W 0.00525581) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.062968 ± 0.000225965 (W 0.000221292) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 2.94564 ± 0.00312119 (W 0.00280702) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.303849 ± 0.000451524 (W 0.000992406) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.336019 ± 0.000526906 (W 0.00134363) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.70325 ± 0.0055816 (W 0.00371898) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.267572 ± 0.00162005 (W 0.0010491) | 8.2835 ± 0.0153498 (W 0.00415162) | - | 🔵 colmat 30.96× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.70353 ± 0.00186479 (W 0.0021941) | 64.8029 ± 0.130515 (W 0.0412699) | - | 🔵 colmat 38.04× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 12.7165 ± 0.0317404 (W 0.00979831) | 553.401 ± 11.2555 (W 2.69829) | - | 🔵 colmat 43.52× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.051858 ± 0.000253654 (W 0.000553564) | 1.10307 ± 0.00347534 (W 0.000454805) | - | 🔵 colmat 21.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 8.69747 ± 0.0170869 (W 0.00679592) | 377.883 ± 1.14941 (W 0.280239) | - | 🔵 colmat 43.45× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.791126 ± 0.00142865 (W 0.0023492) | 24.4289 ± 0.00597541 (W 0.014425) | - | 🔵 colmat 30.88× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.58092 ± 0.0195298 (W 0.00118326) | 20.4458 ± 0.0355735 (W 0.00929777) | - | 🔵 colmat 35.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/512x256/b1` | 3.95035 ± 0.0070171 (W 0.00327879) | 160.727 ± 0.273642 (W 0.0528513) | - | 🔵 colmat 40.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.37399 ± 0.00777943 (W 0.00503351) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.96213 ± 0.0041416 (W 0.00369089) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.5956 ± 0.0500667 (W 0.00465375) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.68076 ± 0.0168026 (W 0.00733274) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 54.3069 ± 2.14869 (W 0.758796) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 59.9018 ± 2.57525 (W 0.102319) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.309119 ± 0.0028108 (W 0.00063783) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.460906 ± 0.00165117 (W 0.00116187) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 15.8028 ± 0.0508354 (W 0.0160254) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 18.0441 ± 0.0274822 (W 0.011466) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.08196 ± 0.00749045 (W 0.00441643) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.23647 ± 0.00261592 (W 0.00524653) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.92202 ± 0.00273781 (W 0.00465518) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.51797 ± 0.00539186 (W 0.0055965) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.2856 ± 0.00521256 (W 0.00730304) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.3487 ± 0.0239435 (W 0.00917494) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.10291 ± 0.0154563 (W 0.00816206) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.1123 ± 0.007926 (W 0.00440359) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.8109 ± 0.0871858 (W 0.00795467) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.8872 ± 0.243715 (W 0.0166748) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 129.433 ± 1.90968 (W 0.946228) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 128.402 ± 1.46322 (W 0.839843) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.364388 ± 0.00110383 (W 0.00107363) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.366228 ± 0.000900689 (W 0.00106479) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 22.7566 ± 0.758622 (W 0.012791) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.6656 ± 0.832457 (W 0.0397796) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.04768 ± 0.0022859 (W 0.00325981) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.041 ± 0.00246121 (W 0.00388173) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.61372 ± 0.00986505 (W 0.00307092) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.61698 ± 0.0129711 (W 0.00824345) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 18.6005 ± 0.497159 (W 0.0269463) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 18.5306 ± 0.420991 (W 0.0165804) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.213672 ± 0.00201258 (W 0.000841939) | 0.268981 ± 0.00109162 (W 0.000851164) | 0.674129 ± 0.0056364 (W 0.00423655) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.267042 ± 0.00046289 (W 0.00123596) | 0.32168 ± 0.00252383 (W 0.00149702) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.1984 ± 0.0047196 (W 0.000965628) | 1.24441 ± 0.00696382 (W 0.00184108) | 3.28268 ± 0.0179516 (W 0.00707236) | · | 🔵 colmat 2.74× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.47243 ± 0.00783262 (W 0.00258477) | 1.5326 ± 0.00260913 (W 0.00324811) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.74548 ± 0.010668 (W 0.00421374) | 7.62982 ± 0.169534 (W 0.0051572) | 20.6297 ± 0.0949749 (W 0.0260017) | · | 🔵 colmat 2.66× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.59955 ± 0.0201673 (W 0.0121897) | 8.69257 ± 0.0122418 (W 0.0172583) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.041358 ± 0.000396851 (W 0.000593312) | 0.068347 ± 0.000336299 (W 0.000157823) | 0.080528 ± 0.0003295 (W 0.000933833) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.044429 ± 0.000155027 (W 0.000100585) | 0.071268 ± 0.000342101 (W 0.000116363) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 5.73354 ± 0.023504 (W 0.0107625) | 5.94911 ± 0.0100174 (W 0.00228066) | 9.14937 ± 0.0516115 (W 0.0136594) | · | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.41565 ± 0.0351206 (W 0.0101792) | 6.84972 ± 0.00670133 (W 0.010837) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.615458 ± 0.00860466 (W 0.00181865) | 0.673319 ± 0.00504843 (W 0.00247028) | 0.85458 ± 0.000852311 (W 0.00350528) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.778533 ± 0.00864948 (W 0.00325038) | 0.882832 ± 0.00656285 (W 0.00272596) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.472785 ± 0.000937248 (W 0.00165101) | 0.499194 ± 0.000387952 (W 0.00191133) | 0.96598 ± 0.00384185 (W 0.00106696) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.577082 ± 0.00224603 (W 0.00198231) | 0.63352 ± 0.00248758 (W 0.0019301) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.8031 ± 0.030996 (W 0.00660534) | 2.88123 ± 0.0408192 (W 0.00790642) | 5.75295 ± 0.0581827 (W 0.0051923) | · | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 3.18541 ± 0.0113259 (W 0.00474784) | 3.40448 ± 0.0133375 (W 0.00341309) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.240193 ± 0.00103318 (W 0.00116947) | - | 0.30153 ± 0.00215537 (W 0.00132832) | - | 🔵 colmat 1.26× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.1095 ± 0.00145794 (W 0.00149711) | - | 1.71295 ± 0.00674276 (W 0.0058359) | - | 🔵 colmat 1.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n512/b1` | 6.64868 ± 0.015544 (W 0.00483229) | - | 12.6567 ± 0.0461175 (W 0.0143316) | - | 🔵 colmat 1.90× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063148 ± 0.000263091 (W 0.000155403) | - | 0.048078 ± 0.000295466 (W 0.000140386) | - | 🔴 colmat 1.31× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.20962 ± 0.0533407 (W 0.00411027) | - | 7.37449 ± 0.0162883 (W 0.0190745) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.760916 ± 0.00120698 (W 0.0013513) | - | 0.724307 ± 0.0020297 (W 0.00430016) | - | · | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.475945 ± 0.00257503 (W 0.00126779) | - | 0.742967 ± 0.00135237 (W 0.0017703) | - | 🔵 colmat 1.56× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.51838 ± 0.00848736 (W 0.00323117) | - | 3.89135 ± 0.02931 (W 0.011851) | - | 🔵 colmat 1.55× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.223953 ± 0.00096412 (W 0.000965323) | - | 0.806865 ± 0.00667364 (W 0.00247234) | - | 🔵 colmat 3.60× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.10346 ± 0.00323102 (W 0.00185774) | - | 3.80264 ± 0.0140639 (W 0.00573948) | - | 🔵 colmat 3.45× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.49879 ± 0.0134291 (W 0.0128013) | - | 23.3336 ± 0.0608923 (W 0.0352593) | - | 🔵 colmat 3.11× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.061898 ± 0.000132288 (W 0.000214056) | - | 0.061318 ± 0.000235443 (W 0.000123111) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.01444 ± 0.00726667 (W 0.00510655) | - | 17.4665 ± 0.143477 (W 0.0335814) | - | 🔵 colmat 5.79× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.31423 ± 0.00331232 (W 0.00165216) | - | 1.47661 ± 0.0189771 (W 0.00669711) | - | 🔵 colmat 4.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.319259 ± 0.00159499 (W 0.0016598) | - | 1.81327 ± 0.00749148 (W 0.00396994) | - | 🔵 colmat 5.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.76509 ± 0.0404224 (W 0.00337136) | - | 8.44468 ± 0.022364 (W 0.0102877) | - | 🔵 colmat 4.78× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.256142 ± 0.00140808 (W 0.000941185) | - | 0.452715 ± 0.00038022 (W 0.00175957) | - | 🔵 colmat 1.77× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.17551 ± 0.00399571 (W 0.0023563) | - | 2.18346 ± 0.0130907 (W 0.00639145) | - | 🔵 colmat 1.86× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 7.99055 ± 0.0180111 (W 0.014669) | - | 17.7897 ± 0.180856 (W 0.04869) | - | 🔵 colmat 2.23× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.069428 ± 0.000479479 (W 0.000221518) | - | 0.063398 ± 0.000518556 (W 0.000971715) | - | 🔴 colmat 1.10× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.37988 ± 0.00577194 (W 0.00721266) | - | 5.35758 ± 0.0283423 (W 0.0212945) | - | 🔵 colmat 1.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.356269 ± 0.00155979 (W 0.00109289) | - | 0.494794 ± 0.00425604 (W 0.00371529) | - | 🔵 colmat 1.39× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.350189 ± 0.00129582 (W 0.00130721) | - | 0.718885 ± 0.00279425 (W 0.00208117) | - | 🔵 colmat 2.05× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.92659 ± 0.00381347 (W 0.00394485) | - | 3.52328 ± 0.0042379 (W 0.00542159) | - | 🔵 colmat 1.83× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.227813 ± 0.00199422 (W 0.000708297) | 0.224892 ± 0.000669751 (W 0.000730252) | 0.226322 ± 0.0013895 (W 0.00111167) | · | · |  |
| `qp3/n256/b1` | 1.53614 ± 0.0136268 (W 0.00113767) | 1.5262 ± 0.00402194 (W 0.00168773) | 1.32515 ± 0.00715937 (W 0.00675426) | · | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `qp3/n512/b1` | 12.087 ± 0.120625 (W 0.00846242) | 12.1108 ± 0.0572221 (W 0.0100763) | 12.112 ± 0.0432068 (W 0.0280428) | · | · |  |
| `qp3/n64/b1` | 0.044109 ± 0.000453468 (W 0.000145256) | 0.042729 ± 0.000334215 (W 8.52719e-05) | 0.039708 ± 0.000171485 (W 0.000110536) | · | 🔴 colmat 1.11× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 8.02872 ± 0.0171993 (W 0.00961651) | 8.01205 ± 0.0171456 (W 0.00749495) | 6.06358 ± 0.0330659 (W 0.0131063) | · | 🔴 colmat 1.32× slower than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 0.63327 ± 0.00379408 (W 0.00158639) | 0.629901 ± 0.00112458 (W 0.00118502) | 0.439017 ± 0.00375275 (W 0.00376264) | · | 🔴 colmat 1.44× slower than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.501524 ± 0.00149606 (W 0.00142265) | 0.497735 ± 0.00183843 (W 0.00104385) | 0.486575 ± 0.00347851 (W 0.00141141) | · | · |  |
| `qp3/512x256/b1` | 3.62931 ± 0.0457629 (W 0.00226543) | 3.64022 ± 0.0212101 (W 0.0040708) | 2.94566 ± 0.00735615 (W 0.00511609) | · | 🔴 colmat 1.23× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.36268 ± 0.00961167 (W 0.0043426) | - | 1.51081 ± 0.00779793 (W 0.00390237) | - | 🔵 colmat 1.11× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.93924 ± 0.0100289 (W 0.00534327) | - | 1.88194 ± 0.00526161 (W 0.0055355) | - | · | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.47633 ± 0.0252514 (W 0.00646698) | - | 8.95213 ± 0.0365165 (W 0.012235) | - | 🔵 colmat 1.20× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 9.62469 ± 0.00996182 (W 0.00468225) | - | 10.1833 ± 0.00995738 (W 0.017729) | - | 🔵 colmat 1.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 50.416 ± 0.459456 (W 0.407938) | - | 74.6386 ± 0.455554 (W 0.313527) | - | 🔵 colmat 1.48× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 57.9322 ± 0.18764 (W 0.0484566) | - | 82.2637 ± 1.30416 (W 0.389668) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.31109 ± 0.00148776 (W 0.00188977) | - | 0.32587 ± 0.00261262 (W 0.00124985) | - | · | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.460225 ± 0.0022699 (W 0.0011325) | - | 0.444287 ± 0.00191756 (W 0.00120512) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.42 ± 0.0585046 (W 0.0163217) | - | 23.2213 ± 1.05582 (W 0.0912977) | - | 🔵 colmat 1.61× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 16.5385 ± 0.033328 (W 0.010184) | - | 22.479 ± 0.0798046 (W 0.0336403) | - | 🔵 colmat 1.36× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.02331 ± 0.00622405 (W 0.00342595) | - | 1.47381 ± 0.020093 (W 0.00774495) | - | 🔵 colmat 1.44× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.17962 ± 0.00859255 (W 0.00396186) | - | 1.57643 ± 0.0278852 (W 0.00519386) | - | 🔵 colmat 1.34× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.90561 ± 0.0104526 (W 0.00749168) | - | 2.65647 ± 0.00641999 (W 0.00368189) | - | 🔵 colmat 1.39× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.5147 ± 0.00454527 (W 0.00403863) | - | 3.04884 ± 0.0072745 (W 0.00331392) | - | 🔵 colmat 1.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 10.6593 ± 0.0332694 (W 0.0155407) | - | 17.3964 ± 0.753268 (W 0.0244964) | - | 🔵 colmat 1.63× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 12.768 ± 0.0260273 (W 0.0297949) | - | 18.8958 ± 0.909892 (W 0.0284434) | - | 🔵 colmat 1.48× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.09916 ± 0.00813374 (W 0.00590442) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.11484 ± 0.00708363 (W 0.00559704) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 15.1837 ± 0.0766693 (W 0.0351496) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.8294 ± 0.112811 (W 0.00868877) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 128.093 ± 0.101074 (W 0.582016) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 127.57 ± 1.83565 (W 0.596297) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.366068 ± 0.00247653 (W 0.000888391) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.367188 ± 0.00221143 (W 0.00105152) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 23.3507 ± 0.178863 (W 0.0260224) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 22.8244 ± 0.875525 (W 0.020408) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.02143 ± 0.00374419 (W 0.00211555) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.01307 ± 0.00229127 (W 0.00225958) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.62324 ± 0.00554131 (W 0.00444355) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.62829 ± 0.0103569 (W 0.00465603) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 20.1815 ± 1.04854 (W 0.0120526) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.8895 ± 0.815568 (W 0.0113802) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.671279 ± 0.00250509 (W 0.00120423) | 0.94811 ± 0.00773821 (W 0.00206674) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.800755 ± 0.00206946 (W 0.00116648) | 0.88905 ± 0.000263795 (W 0.00163036) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.28781 ± 0.0174104 (W 0.0127983) | 5.6056 ± 0.0250521 (W 0.00312236) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.8002 ± 0.0265801 (W 0.00447816) | 5.11885 ± 0.233648 (W 0.00414204) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 27.5013 ± 0.057477 (W 0.0341807) | 34.5082 ± 2.77931 (W 0.0273396) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 28.2868 ± 0.0906776 (W 0.0123222) | 30.4449 ± 0.102929 (W 0.043606) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156174 ± 0.000566569 (W 0.000977154) | 0.225973 ± 0.000699414 (W 0.000803635) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.144306 ± 0.000567601 (W 0.00173613) | 0.191644 ± 0.00172531 (W 0.00187496) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 21.3189 ± 0.057961 (W 0.041164) | 32.758 ± 0.0359975 (W 0.0251597) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 21.7318 ± 0.0336492 (W 0.0106976) | 23.8794 ± 0.061307 (W 0.00873324) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.96623 ± 0.0118508 (W 0.00148511) | 2.87559 ± 0.00463273 (W 0.00721282) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 2.30082 ± 0.0138108 (W 0.0033869) | 2.43504 ± 0.00829256 (W 0.00244267) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.60641 ± 0.00284776 (W 0.00185534) | 2.061 ± 0.0161931 (W 0.00324693) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.77918 ± 0.00514884 (W 0.00567097) | 1.86776 ± 0.00964765 (W 0.00313129) | - | · | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 10.6966 ± 0.528848 (W 0.00510396) | 14.884 ± 1.52735 (W 0.0186218) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 10.3144 ± 0.0232792 (W 0.0143504) | 11.3586 ± 0.0294319 (W 0.00469153) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.62069 ± 0.00107592 (W 0.00141316) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 3.65324 ± 0.0210117 (W 0.00208222) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 22.7178 ± 0.0106316 (W 0.209951) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.145345 ± 0.000808097 (W 0.000766438) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.4413 ± 0.0210425 (W 0.222889) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.85193 ± 0.00628748 (W 0.00307639) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.38199 ± 0.00771482 (W 0.00194573) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.76004 ± 0.384571 (W 0.00454312) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.569182 ± 0.00396749 (W 0.00127862) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 3.44796 ± 0.00384715 (W 0.00298349) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 21.2122 ± 0.0878581 (W 0.00506465) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.100057 ± 0.000197315 (W 0.00093904) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.87501 ± 0.0256084 (W 0.0119952) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.04239 ± 0.0045132 (W 0.00185104) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.985089 ± 0.00222614 (W 0.000999475) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.68768 ± 0.00828452 (W 0.00727738) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.657069 ± 0.00246965 (W 0.00131333) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 3.64741 ± 0.00891379 (W 0.00293585) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 22.0661 ± 0.0589787 (W 0.00660403) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.152035 ± 0.000473019 (W 0.000183494) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.0308 ± 0.0240404 (W 0.00412227) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.0577 ± 0.00233397 (W 0.00183384) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.04127 ± 0.00216896 (W 0.000931566) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.76769 ± 0.0190033 (W 0.00395539) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.554293 ± 0.0020792 (W 0.00244985) | 8.93649 ± 0.0281844 (W 0.00457833) | - | 🔵 colmat 16.12× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 3.64948 ± 0.0385888 (W 0.00554084) | 69.9111 ± 1.19386 (W 0.0772963) | - | 🔵 colmat 19.16× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 24.4184 ± 0.210959 (W 0.273515) | 628.3 ± 47.4774 (W 0.819573) | - | 🔵 colmat 25.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.099017 ± 0.000525877 (W 0.000191761) | 1.19154 ± 0.00241386 (W 0.00147183) | - | 🔵 colmat 12.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 17.1662 ± 0.00292909 (W 0.0295509) | 380.649 ± 1.17983 (W 0.139887) | - | 🔵 colmat 22.17× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 1.69002 ± 0.0147103 (W 0.00976185) | 26.4549 ± 0.208173 (W 0.0357989) | - | 🔵 colmat 15.65× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 1.20646 ± 0.00266115 (W 0.00361373) | 22.0008 ± 0.012125 (W 0.0212608) | - | 🔵 colmat 18.24× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 7.91591 ± 0.0439107 (W 0.0121179) | 204.616 ± 0.640555 (W 0.104378) | - | 🔵 colmat 25.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.62789 ± 0.005217 (W 0.00750311) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.19989 ± 0.00619673 (W 0.00287885) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 16.8961 ± 0.697678 (W 0.064751) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 18.9901 ± 0.441378 (W 0.094403) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 115.398 ± 1.09345 (W 0.359122) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 122.73 ± 0.161383 (W 0.243534) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.516494 ± 0.00188658 (W 0.00165353) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.657489 ± 0.0156478 (W 0.00140601) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 43.1488 ± 0.0594554 (W 0.0854033) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 45.3025 ± 0.354798 (W 0.0856823) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.79758 ± 0.00589583 (W 0.00657006) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.94032 ± 0.00823026 (W 0.00311083) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.34083 ± 0.00661804 (W 0.00871357) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.92193 ± 0.0140548 (W 0.002972) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 29.6574 ± 0.900304 (W 0.0913062) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 31.683 ± 0.826358 (W 0.135124) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.52741 ± 0.017819 (W 0.00500665) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.54416 ± 0.0149073 (W 0.00596689) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 47.8698 ± 0.949741 (W 0.0880957) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 48.4239 ± 0.622654 (W 0.113133) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 333.369 ± 0.623764 (W 0.142184) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 333.657 ± 0.666187 (W 0.122054) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.06242 ± 0.0015799 (W 0.000866676) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.06602 ± 0.00286002 (W 0.00106146) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 69.5683 ± 0.300368 (W 0.105512) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 69.1013 ± 0.741767 (W 0.0950172) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 3.01388 ± 0.0119376 (W 0.00556507) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 3.00656 ± 0.016668 (W 0.00275381) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.04439 ± 0.0108463 (W 0.00331526) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.0425 ± 0.00155724 (W 0.00520429) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 57.3519 ± 1.41275 (W 0.109286) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 57.2967 ± 0.226257 (W 0.0920364) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.659919 ± 0.00120858 (W 0.0012354) | 0.739677 ± 0.00124739 (W 0.00126001) | 1.05179 ± 0.00149207 (W 0.00268617) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.784785 ± 0.00282514 (W 0.00126712) | 0.864443 ± 0.00389904 (W 0.00119033) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.12241 ± 0.0212636 (W 0.0023163) | 4.23769 ± 0.00522065 (W 0.00912928) | 6.73486 ± 0.0153738 (W 0.00769431) | · | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.70859 ± 0.0235428 (W 0.00520479) | 4.8088 ± 0.0259302 (W 0.00301672) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9193 ± 0.0557818 (W 0.0250683) | 26.3287 ± 0.086242 (W 0.00970332) | 39.4776 ± 0.123777 (W 0.0429138) | · | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 27.9956 ± 0.089459 (W 0.0162895) | 28.5377 ± 0.103741 (W 0.0194704) | - | · | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.120486 ± 0.000760197 (W 8.74769e-05) | 0.171414 ± 0.000619088 (W 0.00100261) | 0.200974 ± 0.000802151 (W 0.00108626) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.139975 ± 0.000765136 (W 0.00155829) | 0.190564 ± 0.000784921 (W 0.00181831) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 19.9334 ± 0.060422 (W 0.00607351) | 20.2735 ± 0.0220006 (W 0.0100449) | 27.0116 ± 0.257506 (W 0.0862505) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 21.4011 ± 0.0397754 (W 0.0190981) | 21.9249 ± 0.0738253 (W 0.0129046) | - | · | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.85688 ± 0.0168653 (W 0.00136459) | 1.93803 ± 0.0150489 (W 0.00260617) | 2.20319 ± 0.0130043 (W 0.00318119) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.22719 ± 0.0152041 (W 0.00211752) | 2.34371 ± 0.0159441 (W 0.00370478) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 1.52117 ± 0.0056713 (W 0.00488261) | 1.57434 ± 0.00463555 (W 0.00110443) | 2.19266 ± 0.0130865 (W 0.00431326) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 1.73689 ± 0.00306722 (W 0.00193675) | 1.82994 ± 0.0039842 (W 0.00313199) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 9.28145 ± 0.0252432 (W 0.00608068) | 9.46656 ± 0.0416327 (W 0.00393762) | 13.3142 ± 0.0702278 (W 0.0218459) | · | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 10.201 ± 0.0305797 (W 0.00475946) | 10.4699 ± 0.0275319 (W 0.00896247) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.659559 ± 0.00224345 (W 0.0015986) | - | 0.681209 ± 0.00439534 (W 0.00209221) | - | · | `*` one row has no measurement here |
| `ql/n256/b1` | 3.62968 ± 0.00512628 (W 0.0022086) | - | 4.846 ± 0.0156209 (W 0.0047504) | - | 🔵 colmat 1.34× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n512/b1` | 22.0439 ± 0.0410381 (W 0.0104639) | - | 30.2772 ± 0.0898165 (W 0.0273163) | - | 🔵 colmat 1.37× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.151985 ± 0.000690667 (W 0.000618023) | - | 0.114876 ± 0.00065039 (W 0.000454073) | - | 🔴 colmat 1.32× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 16.6124 ± 0.0589487 (W 0.0186757) | - | 20.7526 ± 0.354693 (W 0.0744922) | - | 🔵 colmat 1.25× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 2.04858 ± 0.00409077 (W 0.00191195) | - | 1.6258 ± 0.0306785 (W 0.0045605) | - | 🔴 colmat 1.26× slower than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 1.44663 ± 0.00553399 (W 0.00234176) | - | 1.53203 ± 0.024903 (W 0.0054736) | - | 🔵 colmat 1.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 7.90075 ± 0.0188701 (W 0.0051613) | - | 9.81036 ± 0.00539959 (W 0.00708403) | - | 🔵 colmat 1.24× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.577382 ± 0.00197095 (W 0.00143371) | - | 1.07405 ± 0.00367384 (W 0.00469197) | - | 🔵 colmat 1.86× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 3.51296 ± 0.0642183 (W 0.0572407) | - | 7.55414 ± 0.111445 (W 0.0610328) | - | 🔵 colmat 2.15× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 21.8637 ± 0.0314333 (W 0.0210034) | - | 41.6612 ± 0.936391 (W 0.0597373) | - | 🔵 colmat 1.91× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.134536 ± 0.000933881 (W 0.000818415) | - | 0.156525 ± 0.00123117 (W 0.00101548) | - | 🔵 colmat 1.16× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 9.81879 ± 0.0484478 (W 0.00757846) | - | 15.593 ± 0.0730713 (W 0.0200211) | - | 🔵 colmat 1.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 1.01703 ± 0.00554179 (W 0.00114388) | - | 1.0608 ± 0.00697916 (W 0.0040877) | - | · | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.97644 ± 0.00623165 (W 0.00187132) | - | 1.77063 ± 0.00640272 (W 0.00749813) | - | 🔵 colmat 1.81× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 5.53927 ± 0.00883133 (W 0.00498869) | - | 10.252 ± 0.0999178 (W 0.0192097) | - | 🔵 colmat 1.85× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.61931 ± 0.00306102 (W 0.00191637) | - | 1.03393 ± 0.0112141 (W 0.00440115) | - | 🔵 colmat 1.67× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 3.5345 ± 0.00940291 (W 0.00408195) | - | 7.53045 ± 0.0128133 (W 0.0134414) | - | 🔵 colmat 2.13× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 22.4593 ± 0.0451061 (W 0.0131865) | - | 41.6868 ± 0.232611 (W 0.153407) | - | 🔵 colmat 1.86× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.145816 ± 0.000547294 (W 0.000982309) | - | 0.162655 ± 0.00168964 (W 0.00119479) | - | 🔵 colmat 1.12× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 10.3748 ± 0.0106397 (W 0.011237) | - | 15.2791 ± 0.103325 (W 0.0128998) | - | 🔵 colmat 1.47× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 1.09551 ± 0.00295751 (W 0.00166955) | - | 0.924921 ± 0.0082954 (W 0.00207333) | - | 🔴 colmat 1.18× slower than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 1.0034 ± 0.000740203 (W 0.00108976) | - | 1.62282 ± 0.0101241 (W 0.00638975) | - | 🔵 colmat 1.62× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 5.78064 ± 0.00877271 (W 0.00276334) | - | 9.90648 ± 0.139867 (W 0.0109428) | - | 🔵 colmat 1.71× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.507694 ± 0.00188305 (W 0.00309108) | 0.502767 ± 0.00213829 (W 0.00111036) | 0.508764 ± 0.00199408 (W 0.00164509) | · | · |  |
| `qp3/n256/b1` | 3.42627 ± 0.0457913 (W 0.00221933) | 3.37691 ± 0.0507752 (W 0.00330087) | 3.51502 ± 0.0159603 (W 0.00832873) | · | · |  |
| `qp3/n512/b1` | 26.1606 ± 0.0415856 (W 0.0129494) | 25.9618 ± 0.102274 (W 0.0180225) | 24.2459 ± 0.0647931 (W 0.014413) | · | 🔴 colmat 1.08× slower than `lapack-aocl` |  |
| `qp3/n64/b1` | 0.087118 ± 0.000178998 (W 0.000753872) | 0.085517 ± 0.000114849 (W 0.000769443) | 0.092947 ± 0.000312143 (W 0.000247302) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 18.9342 ± 0.00860475 (W 0.0145726) | 18.7832 ± 0.0240596 (W 0.0158569) | 14.3913 ± 0.0793011 (W 0.0119148) | · | 🔴 colmat 1.32× slower than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 1.50313 ± 0.0069107 (W 0.00227786) | 1.4764 ± 0.00163494 (W 0.00545607) | 0.91856 ± 0.0199939 (W 0.00451068) | · | 🔴 colmat 1.64× slower than `lapack-aocl` |  |
| `qp3/256x128/b1` | 1.11333 ± 0.00353323 (W 0.00261539) | 1.10155 ± 0.074098 (W 0.00133767) | 0.97279 ± 0.00130038 (W 0.00110745) | · | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/512x256/b1` | 8.13357 ± 0.0832734 (W 0.00721842) | 7.9399 ± 0.27687 (W 0.0369556) | 7.01726 ± 0.148949 (W 0.00527751) | · | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.59474 ± 0.00561404 (W 0.00430707) | - | 3.10262 ± 0.00490495 (W 0.00553826) | - | 🔵 colmat 1.20× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 3.17594 ± 0.00438588 (W 0.00492965) | - | 3.51471 ± 0.00965564 (W 0.00291046) | - | 🔵 colmat 1.11× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 16.5865 ± 0.428006 (W 0.0942847) | - | 20.8321 ± 0.0435849 (W 0.023692) | - | 🔵 colmat 1.26× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 19.2228 ± 0.457703 (W 0.0799564) | - | 23.4783 ± 0.610797 (W 0.0214633) | - | 🔵 colmat 1.22× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=ill]` | 113.669 ± 0.400762 (W 0.257661) | - | 138.647 ± 0.20615 (W 0.120894) | - | 🔵 colmat 1.22× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 121.174 ± 0.456588 (W 0.302736) | - | 152.185 ± 2.93252 (W 1.41741) | - | 🔵 colmat 1.26× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.513164 ± 0.000869253 (W 0.00143451) | - | 0.503076 ± 0.000580733 (W 0.00179022) | - | · | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.661929 ± 0.00170532 (W 0.00129809) | - | 0.63738 ± 0.00319981 (W 0.00162397) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 41.2367 ± 0.557652 (W 0.124661) | - | 55.1845 ± 0.271332 (W 0.0809475) | - | 🔵 colmat 1.34× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 43.5313 ± 0.19283 (W 0.16294) | - | 57.4851 ± 0.251626 (W 0.122972) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 2.70672 ± 0.0134892 (W 0.00246472) | - | 3.14361 ± 0.0150245 (W 0.00761963) | - | 🔵 colmat 1.16× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 2.86255 ± 0.012921 (W 0.00350291) | - | 3.21076 ± 0.0106332 (W 0.00508707) | - | 🔵 colmat 1.12× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 4.30488 ± 0.0124514 (W 0.00534555) | - | 5.62393 ± 0.010077 (W 0.00616506) | - | 🔵 colmat 1.31× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 4.88999 ± 0.016632 (W 0.00388371) | - | 6.0703 ± 0.0208582 (W 0.00960452) | - | 🔵 colmat 1.24× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 27.3137 ± 0.493125 (W 0.0895228) | - | 36.092 ± 0.120423 (W 0.0246146) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 30.1923 ± 0.624396 (W 0.0974026) | - | 38.1758 ± 0.68727 (W 0.0921744) | - | 🔵 colmat 1.26× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 6.57796 ± 0.0143901 (W 0.00753424) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 6.57686 ± 0.0221823 (W 0.010023) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 48.5547 ± 0.0865878 (W 0.0768569) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 48.5987 ± 0.356242 (W 0.257626) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 337.251 ± 0.514017 (W 0.14935) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 337.279 ± 0.374646 (W 0.4878) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.06588 ± 0.00248025 (W 0.000564499) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.06784 ± 0.00356606 (W 0.00201519) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 68.2623 ± 0.641646 (W 0.245816) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 67.5972 ± 0.287034 (W 0.0633788) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.95993 ± 0.00723768 (W 0.00278971) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.94853 ± 0.00704606 (W 0.00233564) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 8.10504 ± 0.0201154 (W 0.00469081) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 8.09543 ± 0.0158672 (W 0.00501247) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 56.9164 ± 0.128474 (W 0.247701) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 57.4543 ± 0.655332 (W 0.109555) | - | - | - | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/upstream-faer --label evo2-ql-polar-aocl-j1940 --reps 5 --aa 3 --prime-ms 250 --threads 1 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T155722Z-evo2-ql-polar-aocl-j1940/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2955798 kHz, mean 2975347.708 kHz, median 2975971.0 kHz; max 46 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 633 sample(s))
</details>

# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T16:29:59.152654Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.90%, worst 2034.00% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 29 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.192224 ± 0.000956887 (W 0.00142978) | 0.629461 ± 0.00354319 (W 0.00438171) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.242413 ± 0.00159765 (W 0.00131989) | 0.501355 ± 0.00381184 (W 0.00335848) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.537603 ± 0.002323 (W 0.00282898) | 2.46662 ± 0.00985798 (W 0.0146511) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.872223 ± 0.0031109 (W 0.00234191) | 1.47896 ± 13.8375 (W 0.106138) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.19026 ± 0.0142852 (W 0.0058792) | 14.1102 ± 0.093793 (W 0.383092) | - | 🔵 colmat 6.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.26803 ± 0.00508452 (W 0.00427283) | 6.32001 ± 27.7894 (W 0.288765) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.046298 ± 0.00047606 (W 0.000215586) | 0.184255 ± 0.0032255 (W 0.00175111) | - | 🔵 colmat 3.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046338 ± 0.0003005 (W 0.000162063) | 0.147776 ± 0.000305369 (W 0.000708158) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.04495 ± 0.0180645 (W 0.00515379) | 12.8311 ± 0.133411 (W 0.120981) | - | 🔵 colmat 6.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 2.90803 ± 0.00973127 (W 0.00557498) | 4.80588 ± 0.578904 (W 0.102616) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.433686 ± 4.56107e-05 (W 0.00228465) | 2.21572 ± 0.0726792 (W 0.0721296) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.62471 ± 0.00322307 (W 0.00244684) | 0.770806 ± 0.0165097 (W 0.0177112) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.30356 ± 0.00145666 (W 0.00104678) | 1.15985 ± 0.00755312 (W 0.0102643) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.437826 ± 0.00219721 (W 0.00255999) | 0.65583 ± 0.00706341 (W 0.00511771) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.0668 ± 0.00653745 (W 0.00266899) | 5.99825 ± 0.163045 (W 0.0333921) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.60831 ± 0.010863 (W 0.00363426) | 2.40205 ± 0.0549024 (W 0.0101033) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.191745 ± 0.00140153 (W 0.00166288) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.532384 ± 0.00301225 (W 0.00210224) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 1.96815 ± 0.00262397 (W 0.0061738) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.048988 ± 0.000361078 (W 0.000498349) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 1.92138 ± 0.00683438 (W 0.00717219) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.443846 ± 0.00122453 (W 0.00279799) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.30866 ± 0.000882968 (W 0.00206921) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.05135 ± 0.00441676 (W 0.00344577) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.149326 ± 0.000693996 (W 0.000261227) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.470635 ± 0.000329055 (W 0.00191755) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.6127 ± 0.00558076 (W 0.00342891) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037509 ± 0.000401539 (W 9.46266e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.65783 ± 0.00142977 (W 0.00196738) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.119837 ± 0.000939851 (W 0.000482317) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.180875 ± 0.000278083 (W 0.00111506) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.499055 ± 0.00283536 (W 0.00206099) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.18847 ± 0.000827723 (W 0.00089422) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.553763 ± 0.00196063 (W 0.00186831) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 1.97357 ± 0.00300064 (W 0.00266461) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.063628 ± 0.000109124 (W 0.000421545) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.708226 ± 0.00115149 (W 0.00179385) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.116127 ± 0.000221811 (W 0.00067975) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.199394 ± 0.000593818 (W 0.000926806) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.58578 ± 0.00430198 (W 0.00166196) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.210733 ± 0.00435169 (W 0.00118186) | 8.3864 ± 0.00751858 (W 0.00644525) | - | 🔵 colmat 39.80× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.734937 ± 0.00592692 (W 0.00132167) | 65.2522 ± 0.0745681 (W 0.122519) | - | 🔵 colmat 88.79× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 2.95722 ± 0.0156517 (W 0.00623302) | 538.788 ± 13.0881 (W 5.24496) | - | 🔵 colmat 182.19× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.050329 ± 0.00034051 (W 0.000204556) | 1.12414 ± 0.00192858 (W 0.00365122) | - | 🔵 colmat 22.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.01658 ± 0.00625028 (W 0.00777738) | 375.17 ± 2.35187 (W 8.99913) | - | 🔵 colmat 186.04× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.374238 ± 0.00159533 (W 0.00145411) | 24.6042 ± 0.0849726 (W 0.0688101) | - | 🔵 colmat 65.74× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.350599 ± 0.00116201 (W 0.0015271) | 20.5266 ± 0.0230026 (W 0.0185767) | - | 🔵 colmat 58.55× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.13553 ± 0.00274771 (W 0.0027128) | 165.846 ± 2.73796 (W 0.488392) | - | 🔵 colmat 146.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.97974 ± 0.00173675 (W 0.0039274) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.42404 ± 0.00718175 (W 0.00322885) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.85494 ± 0.00677237 (W 0.00676584) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.35689 ± 0.0172866 (W 0.00563698) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 18.425 ± 0.0355645 (W 0.0377538) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 23.8753 ± 0.0401161 (W 0.0225243) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.254742 ± 0.00122404 (W 0.00123447) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.377678 ± 0.00197194 (W 0.00122793) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.78992 ± 0.0498683 (W 0.00531814) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 8.43818 ± 0.112808 (W 0.0116301) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.712388 ± 0.00186328 (W 0.00462872) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.844503 ± 0.00286234 (W 0.00374948) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.31073 ± 0.00365262 (W 0.00262761) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.75194 ± 0.00237879 (W 0.00370861) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.229 ± 0.0136733 (W 0.00484967) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.80604 ± 0.0202916 (W 0.0100934) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.33791 ± 0.00299053 (W 0.0040406) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.37468 ± 0.00864579 (W 0.00691925) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.36102 ± 0.0333324 (W 0.0111028) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.45559 ± 0.0376194 (W 0.00734309) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 33.5105 ± 0.104782 (W 0.0273838) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 33.8592 ± 0.108181 (W 0.0393988) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.355979 ± 0.00284995 (W 0.00127025) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.362219 ± 0.00172296 (W 0.00163943) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 8.37875 ± 0.020032 (W 0.0270934) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.49673 ± 0.00973658 (W 0.0125184) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.821155 ± 0.00418449 (W 0.00221058) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.826805 ± 0.00460302 (W 0.00255067) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.67447 ± 0.0115507 (W 0.00705833) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.71633 ± 0.00896963 (W 0.00523574) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 6.80572 ± 0.0337708 (W 0.00606076) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 6.97146 ± 0.00484346 (W 0.00982941) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.156796 ± 0.000952978 (W 0.000335318) | 0.423397 ± 0.00759322 (W 0.00242263) | 0.517094 ± 0.000491884 (W 0.00655805) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.225673 ± 0.000916861 (W 0.00121758) | 0.496115 ± 0.00719804 (W 0.00313924) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.488465 ± 0.000803181 (W 0.001668) | 1.2578 ± 0.0157137 (W 0.00716729) | 1.88785 ± 0.00361223 (W 0.0114063) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.802345 ± 0.00392357 (W 0.00302848) | 1.3261 ± 5.09759 (W 0.0146907) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.77367 ± 0.00341426 (W 0.0018462) | 4.13288 ± 0.0209763 (W 0.01615) | 10.2394 ± 1.13081 (W 0.0854331) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 5.77× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.01966 ± 0.0165294 (W 0.00268233) | 4.57264 ± 0.156129 (W 0.319076) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.038159 ± 0.000402534 (W 0.000264957) | 0.141766 ± 0.00293066 (W 0.000929092) | 0.129036 ± 0.00445985 (W 0.00487504) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.042189 ± 0.000220878 (W 0.000178264) | 0.149875 ± 0.00284771 (W 0.00171859) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.76994 ± 0.000491079 (W 0.0021257) | 3.69756 ± 0.0167904 (W 0.0132538) | 3.87552 ± 0.0163991 (W 0.0224753) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 2.64896 ± 0.00735503 (W 0.00286168) | 3.79879 ± 0.0209708 (W 0.070249) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.361159 ± 0.00192127 (W 0.00159888) | 0.685988 ± 0.00682413 (W 0.00880767) | 0.755535 ± 8.87232 (W 0.00783611) | 🔵 colmat 1.90× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.561232 ± 0.00411337 (W 0.0039895) | 0.704348 ± 0.0209606 (W 0.0233441) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.278831 ± 0.00156366 (W 0.000887395) | 0.610651 ± 0.00658346 (W 0.00390868) | 0.717336 ± 0.00726649 (W 0.0109667) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.403688 ± 0.00122496 (W 0.00278836) | 0.629861 ± 0.00490894 (W 0.0120374) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 0.97274 ± 0.00554158 (W 0.00198543) | 1.9929 ± 0.0272976 (W 0.0107372) | 2.99626 ± 0.0350852 (W 0.426656) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.46116 ± 0.000658889 (W 0.00402103) | 2.06427 ± 0.00976224 (W 0.0347064) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.189214 ± 0.000992791 (W 0.000823438) | - | 0.347409 ± 0.0020854 (W 0.00129985) | - | 🔵 colmat 1.84× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.552063 ± 0.00129776 (W 0.0021798) | - | 1.77334 ± 0.0139395 (W 0.0262203) | - | 🔵 colmat 3.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n512/b1` | 1.9703 ± 0.00317177 (W 0.00157969) | - | 9.80741 ± 0.854339 (W 0.440267) | - | 🔵 colmat 4.98× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.064158 ± 0.000353412 (W 0.000465317) | - | 0.048418 ± 0.000498237 (W 0.000116676) | - | 🔴 colmat 1.33× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.34456 ± 0.0097085 (W 0.0030676) | - | 6.25177 ± 0.0522012 (W 0.0268213) | - | 🔵 colmat 2.67× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.556903 ± 0.0011789 (W 0.00205917) | - | 0.843212 ± 0.00077566 (W 0.00707943) | - | 🔵 colmat 1.51× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.332909 ± 0.00274295 (W 0.000840476) | - | 0.87468 ± 0.00349762 (W 0.00339244) | - | 🔵 colmat 2.63× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.19619 ± 0.00190137 (W 0.00480669) | - | 3.66453 ± 0.0217206 (W 0.0297772) | - | 🔵 colmat 3.06× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.237832 ± 0.00164649 (W 0.00330948) | - | 0.576862 ± 0.0049266 (W 0.00497133) | - | 🔵 colmat 2.43× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.517374 ± 0.0039363 (W 0.00316714) | - | 2.41785 ± 0.017008 (W 0.011837) | - | 🔵 colmat 4.67× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.06095 ± 0.0118234 (W 0.00414561) | - | 13.8521 ± 0.100744 (W 0.0188105) | - | 🔵 colmat 6.72× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.078887 ± 0.000225589 (W 0.000758363) | - | 0.058778 ± 0.00110034 (W 0.000139833) | - | 🔴 colmat 1.34× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.742227 ± 0.00307684 (W 0.00355052) | - | 7.467 ± 0.0463953 (W 0.0274557) | - | 🔵 colmat 10.06× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.104996 ± 0.00162562 (W 0.0011625) | - | 1.46885 ± 0.0267543 (W 0.00325061) | - | 🔵 colmat 13.99× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.179845 ± 0.00116686 (W 0.000745473) | - | 0.942159 ± 0.0119453 (W 0.0107056) | - | 🔵 colmat 5.24× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.564163 ± 0.000565003 (W 0.00168) | - | 4.27371 ± 0.0549072 (W 0.0198693) | - | 🔵 colmat 7.58× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.247183 ± 0.000537502 (W 0.00337841) | - | 0.524784 ± 0.00707404 (W 0.00247851) | - | 🔵 colmat 2.12× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.537683 ± 0.00138868 (W 0.00200844) | - | 2.24604 ± 0.0053954 (W 0.0104201) | - | 🔵 colmat 4.18× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 2.03928 ± 0.000860159 (W 0.00631585) | - | 16.7457 ± 0.0302682 (W 0.435187) | - | 🔵 colmat 8.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.082066 ± 0.000703307 (W 0.000553778) | - | 0.059088 ± 0.00104075 (W 0.000142373) | - | 🔴 colmat 1.39× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.818475 ± 0.00246844 (W 0.00148856) | - | 4.2437 ± 0.216082 (W 0.00978177) | - | 🔵 colmat 5.18× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.116096 ± 0.000275741 (W 0.000706843) | - | 0.497644 ± 0.0049145 (W 0.00320333) | - | 🔵 colmat 4.29× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.188313 ± 0.00176817 (W 0.00193177) | - | 0.912532 ± 0.0138317 (W 0.00844167) | - | 🔵 colmat 4.85× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.584422 ± 0.00178165 (W 0.0025154) | - | 3.41879 ± 0.0359641 (W 0.0119243) | - | 🔵 colmat 5.85× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.204853 ± 0.00199412 (W 0.00108989) | 0.255768 ± 0.000295948 (W 0.00089787) | 0.231043 ± 0.00129607 (W 0.000990994) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `qp3/n256/b1` | 0.745173 ± 0.00564557 (W 0.0033133) | 1.25878 ± 0.000375734 (W 0.00329269) | 1.30339 ± 0.00339214 (W 0.00505103) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qp3/n512/b1` | 2.86671 ± 0.0279394 (W 0.00495858) | 3.56905 ± 0.0158501 (W 0.00670207) | 10.6528 ± 0.580912 (W 0.0124735) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 3.72× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/n64/b1` | 0.043129 ± 0.000837459 (W 0.000222585) | 0.053519 ± 0.000669485 (W 0.000525168) | 0.040198 ± 0.000302253 (W 7.64081e-05) | 🔵 colmat 1.24× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 1.91148 ± 0.00433905 (W 0.00504433) | 2.35914 ± 0.0049763 (W 0.00778932) | 5.77868 ± 0.0283338 (W 0.0129634) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 0.32029 ± 0.00238608 (W 0.00151732) | 0.523184 ± 0.000669901 (W 0.00190513) | 0.436207 ± 0.00192697 (W 0.0021679) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.33389 ± 0.00128016 (W 0.00204837) | 0.518334 ± 0.00195775 (W 0.00142086) | 0.488534 ± 0.0156535 (W 0.00112559) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qp3/512x256/b1` | 1.14442 ± 0.00384621 (W 0.00355465) | 1.64981 ± 0.0036631 (W 0.00388233) | 2.8382 ± 0.0294646 (W 0.00426771) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.96197 ± 0.00281287 (W 0.00223077) | - | 1.36595 ± 0.00672462 (W 0.00915912) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39751 ± 0.000831643 (W 0.00335097) | - | 1.7284 ± 0.00719712 (W 0.0105311) | - | 🔵 colmat 1.24× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.78005 ± 0.00453091 (W 0.012828) | - | 6.71847 ± 0.0733032 (W 0.0270815) | - | 🔵 colmat 1.78× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.29459 ± 0.00708188 (W 0.00749303) | - | 7.92437 ± 0.0803017 (W 0.0289514) | - | 🔵 colmat 1.50× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 16.3375 ± 0.0341955 (W 0.0302015) | - | 45.8673 ± 0.131442 (W 0.109832) | - | 🔵 colmat 2.81× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 21.8789 ± 0.0310018 (W 0.0299585) | - | 53.5675 ± 0.132753 (W 0.307701) | - | 🔵 colmat 2.45× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.251932 ± 0.00396899 (W 0.00097925) | - | 0.357839 ± 0.00704388 (W 0.00819209) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.374232 ± 0.00212789 (W 0.000800357) | - | 0.474975 ± 0.00450183 (W 0.00562496) | - | 🔵 colmat 1.27× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 5.78012 ± 0.00969795 (W 0.0057274) | - | 11.7369 ± 0.0840802 (W 0.0194459) | - | 🔵 colmat 2.03× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 7.36403 ± 0.0158489 (W 0.00543783) | - | 13.6214 ± 0.13178 (W 0.0346394) | - | 🔵 colmat 1.85× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.663339 ± 0.000933047 (W 0.00205879) | - | 1.21775 ± 0.0101638 (W 0.00846008) | - | 🔵 colmat 1.84× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.790615 ± 0.00415822 (W 0.00242943) | - | 1.34402 ± 0.00252582 (W 0.00428063) | - | 🔵 colmat 1.70× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.28807 ± 0.00783658 (W 0.00309307) | - | 2.05268 ± 0.00958936 (W 0.00861469) | - | 🔵 colmat 1.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.73427 ± 0.00528047 (W 0.00495723) | - | 2.42399 ± 0.00711396 (W 0.00775766) | - | 🔵 colmat 1.40× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 4.86827 ± 0.0188938 (W 0.0112923) | - | 9.775 ± 0.063304 (W 0.0172106) | - | 🔵 colmat 2.01× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.43387 ± 0.00629819 (W 0.0161859) | - | 11.5898 ± 0.00542652 (W 0.0115803) | - | 🔵 colmat 1.80× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.34058 ± 0.00410028 (W 0.00490454) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.3783 ± 0.00680218 (W 0.00637105) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.50178 ± 0.0337976 (W 0.0106605) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.59308 ± 0.0222199 (W 0.012781) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 37.9285 ± 0.0614645 (W 0.0248093) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 38.2394 ± 0.200257 (W 0.0373581) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.354129 ± 0.00175158 (W 0.00112937) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.360319 ± 0.000983901 (W 0.00121563) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 8.49474 ± 0.0771467 (W 0.0247613) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.54061 ± 0.0587896 (W 0.0109553) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.775425 ± 0.00516972 (W 0.00215238) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.783285 ± 0.00202502 (W 0.00255958) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.67377 ± 0.000892144 (W 0.00626714) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.70768 ± 0.00647018 (W 0.00547304) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 7.73163 ± 0.0342535 (W 0.0139639) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 7.77852 ± 0.0502001 (W 0.0127285) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.369759 ± 0.0016792 (W 0.00181331) | 0.890492 ± 0.0046062 (W 0.00377779) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.509684 ± 0.0013155 (W 0.00217159) | 0.798395 ± 0.00368742 (W 0.00237214) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.18348 ± 0.0024556 (W 0.00212508) | 3.87605 ± 0.0136282 (W 0.0475303) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.83741 ± 0.00236832 (W 0.00623411) | 2.54849 ± 0.100497 (W 0.0136332) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.04163 ± 0.0315141 (W 0.00703894) | 16.3232 ± 0.208455 (W 0.0810147) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.16047 ± 0.0270502 (W 0.0201475) | 10.492 ± 13.9915 (W 1.19945) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.093467 ± 0.00142711 (W 0.000357533) | 0.271601 ± 0.00075351 (W 0.00380707) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.118787 ± 0.00102427 (W 0.0012051) | 0.241133 ± 0.00144669 (W 0.00243684) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.76851 ± 0.00849162 (W 0.00441139) | 20.3168 ± 0.111777 (W 0.0670905) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.38058 ± 0.0106013 (W 0.0153083) | 11.4204 ± 2.032 (W 0.893838) | - | 🔵 colmat 1.79× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.788207 ± 0.000965927 (W 0.0027234) | 2.69809 ± 0.0512589 (W 0.026291) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.20229 ± 0.00155705 (W 0.00401438) | 1.31917 ± 0.0194306 (W 0.0319626) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.622652 ± 0.002656 (W 0.0022159) | 1.64163 ± 0.00216598 (W 0.0144454) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.883583 ± 0.00304758 (W 0.00224306) | 1.1102 ± 0.0132139 (W 0.019012) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.52716 ± 0.00402063 (W 0.00596047) | 9.58664 ± 0.0651467 (W 0.0241434) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 3.37454 ± 0.0034259 (W 0.00717642) | 4.79532 ± 0.538425 (W 0.369328) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.367209 ± 0.00117236 (W 0.00182415) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.13949 ± 0.00375974 (W 0.00207287) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.40818 ± 0.113186 (W 0.00639467) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.095407 ± 0.00106978 (W 0.000748512) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.42007 ± 0.136979 (W 0.0132024) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 0.804125 ± 0.00101434 (W 0.00302244) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.60421 ± 0.00388835 (W 0.00147355) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.28643 ± 0.00439022 (W 0.0050251) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.32449 ± 0.000872233 (W 0.00143342) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.06023 ± 0.00156309 (W 0.00220098) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.9045 ± 0.0212258 (W 0.00760105) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.099447 ± 0.00122034 (W 9.31665e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.72123 ± 0.00501399 (W 0.00136146) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.268321 ± 0.00095472 (W 0.000916221) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.382888 ± 0.00126012 (W 0.00145152) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.13583 ± 0.0033072 (W 0.00147555) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.380868 ± 0.00129212 (W 0.00152067) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.27857 ± 0.00270508 (W 0.00233314) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.72531 ± 0.00512878 (W 0.00945338) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.121006 ± 0.000273191 (W 0.000958356) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.79613 ± 0.00717628 (W 0.00457423) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.258682 ± 0.00115006 (W 0.00185749) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.442097 ± 0.00175898 (W 0.00139578) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.36296 ± 0.00358275 (W 0.00431454) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.33404 ± 0.00160053 (W 0.00123451) | 9.00757 ± 0.00498166 (W 0.00806215) | - | 🔵 colmat 26.97× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.17431 ± 0.009582 (W 0.00286194) | 70.1647 ± 0.167507 (W 0.0471054) | - | 🔵 colmat 59.75× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 5.14721 ± 0.0137245 (W 0.00697889) | 601.825 ± 17.4681 (W 7.30984) | - | 🔵 colmat 116.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.094567 ± 0.000253574 (W 0.000411886) | 1.21205 ± 0.00234612 (W 0.00143123) | - | 🔵 colmat 12.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.92708 ± 0.0123383 (W 0.00816872) | 369.454 ± 0.865574 (W 0.822715) | - | 🔵 colmat 94.08× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.623151 ± 0.0052785 (W 0.00202826) | 26.414 ± 0.337588 (W 0.162726) | - | 🔵 colmat 42.39× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.539823 ± 0.000912435 (W 0.00178924) | 21.8935 ± 0.0111453 (W 0.0856233) | - | 🔵 colmat 40.56× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.0791 ± 0.0091593 (W 0.0049093) | 201.571 ± 6.05216 (W 0.700227) | - | 🔵 colmat 96.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.40173 ± 0.0126409 (W 0.00236027) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.82719 ± 0.000935505 (W 0.00422708) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 6.14281 ± 0.0466587 (W 0.0117009) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.66345 ± 0.14871 (W 0.0110115) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 29.8004 ± 0.0449948 (W 0.0759732) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 35.488 ± 0.110414 (W 0.0751265) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.378289 ± 0.00081224 (W 0.00195136) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.491704 ± 0.0010746 (W 0.00213454) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.0879 ± 0.0221794 (W 0.0160924) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 14.6205 ± 0.0404442 (W 0.0125372) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.27965 ± 0.00572007 (W 0.00533658) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.3968 ± 0.00567086 (W 0.00317556) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.07961 ± 0.0063652 (W 0.00583181) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.50152 ± 0.00766534 (W 0.00187528) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 9.29865 ± 0.0933346 (W 0.021027) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 10.7824 ± 0.048274 (W 0.0268234) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.70131 ± 0.00851622 (W 0.00430247) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.751 ± 0.00260738 (W 0.0070257) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 11.8027 ± 0.0858861 (W 0.00867827) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 11.9268 ± 0.0505378 (W 0.0141364) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 66.8795 ± 1.26961 (W 0.541226) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 68.1006 ± 1.03982 (W 0.489574) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.756705 ± 0.00183673 (W 0.0027464) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.771334 ± 0.00345194 (W 0.00355784) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 18.9106 ± 0.142386 (W 0.0227676) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 18.6674 ± 0.109925 (W 0.017588) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.64283 ± 0.00386783 (W 0.00270006) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.6538 ± 0.0095288 (W 0.00263452) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.3759 ± 0.0054313 (W 0.00477458) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.42254 ± 0.00663999 (W 0.0078784) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 15.333 ± 0.229396 (W 0.018273) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 15.2824 ± 0.161029 (W 0.0233337) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.342599 ± 0.000113578 (W 0.00131377) | 0.63205 ± 0.00108086 (W 0.00135961) | 0.63243 ± 0.00256656 (W 0.00534148) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.494185 ± 0.00323226 (W 0.00207701) | 0.774056 ± 0.00570973 (W 0.00242589) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.11265 ± 0.00409831 (W 0.00161365) | 2.17232 ± 0.00621294 (W 0.0110618) | 2.83493 ± 0.00763425 (W 0.0131321) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.76727 ± 0.00544893 (W 0.00409945) | 2.26787 ± 0.30325 (W 0.262952) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.44414 ± 0.00907871 (W 0.00882885) | 8.2083 ± 0.0579498 (W 0.0675926) | 11.9532 ± 0.0365484 (W 0.0732947) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.91388 ± 0.038511 (W 0.00639544) | 10.1 ± 0.118451 (W 1.28146) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.085857 ± 0.000604144 (W 0.000127398) | 0.215334 ± 0.00172308 (W 0.00158674) | 0.159195 ± 0.00161066 (W 0.00407469) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.114336 ± 0.000538609 (W 0.0011248) | 0.237612 ± 0.000770078 (W 0.00198498) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.34877 ± 0.0072006 (W 0.0079679) | 7.42779 ± 0.0315514 (W 0.0626755) | 9.97152 ± 0.028009 (W 0.0200895) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.11411 ± 0.0293219 (W 0.0121128) | 9.16952 ± 0.819711 (W 0.554185) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.726637 ± 0.00318249 (W 0.00242207) | 1.20209 ± 0.0056568 (W 0.00580365) | 1.36477 ± 0.0108696 (W 0.00763959) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.13945 ± 0.00450321 (W 0.00416844) | 1.26013 ± 0.0326743 (W 0.0218015) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.600873 ± 0.000552233 (W 0.00202728) | 1.02405 ± 0.0073667 (W 0.0069732) | 1.26839 ± 0.00774842 (W 0.00473626) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-aocl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.847683 ± 0.00523373 (W 0.0035305) | 1.06213 ± 0.0110051 (W 0.0123357) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.20572 ± 0.00373698 (W 0.00397628) | 3.79328 ± 0.017096 (W 0.0191476) | 5.04093 ± 0.00882857 (W 0.010483) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `qr/512x256/b1 [api-inclusive]` | 3.23789 ± 0.00441224 (W 0.00426672) | 3.92055 ± 0.00887234 (W 0.023378) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.378738 ± 0.000486929 (W 0.00102702) | - | 0.777305 ± 0.0307726 (W 0.000972918) | - | 🔵 colmat 2.05× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n256/b1` | 1.28143 ± 0.00201326 (W 0.00185362) | - | 3.89679 ± 0.118073 (W 0.341425) | - | 🔵 colmat 3.04× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n512/b1` | 4.71849 ± 0.00509242 (W 0.00700748) | - | 15.9245 ± 0.119346 (W 0.443472) | - | 🔵 colmat 3.37× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.120327 ± 0.000779427 (W 0.000405443) | - | 0.112266 ± 0.0011609 (W 0.000807605) | - | 🔴 colmat 1.07× slower than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.19872 ± 0.00837575 (W 0.0112381) | - | 13.5727 ± 0.0202035 (W 0.439709) | - | 🔵 colmat 2.61× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.09963 ± 0.00153424 (W 0.00120205) | - | 1.8173 ± 0.013574 (W 0.00427191) | - | 🔵 colmat 1.65× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.730299 ± 0.00108442 (W 0.00162601) | - | 1.76644 ± 0.00863276 (W 0.0017636) | - | 🔵 colmat 2.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.61544 ± 0.00350201 (W 0.00442708) | - | 7.00078 ± 0.2554 (W 0.0233058) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.339199 ± 0.000262945 (W 0.00125508) | - | 1.08925 ± 0.00463924 (W 0.003816) | - | 🔵 colmat 3.21× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.12098 ± 0.0068258 (W 0.00314274) | - | 6.7088 ± 0.0680592 (W 0.0266363) | - | 🔵 colmat 5.98× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.48209 ± 0.0115028 (W 0.00500792) | - | 29.6936 ± 0.441651 (W 0.477903) | - | 🔵 colmat 6.62× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.114156 ± 0.000230723 (W 0.000760827) | - | 0.150985 ± 0.00170884 (W 0.00040472) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.83466 ± 0.00889546 (W 0.00527754) | - | 10.5342 ± 0.0851747 (W 0.0180609) | - | 🔵 colmat 5.74× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.232453 ± 0.00134348 (W 0.000870781) | - | 1.0565 ± 0.0241519 (W 0.00580963) | - | 🔵 colmat 4.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.373138 ± 0.000823396 (W 0.00157635) | - | 1.76496 ± 0.00789373 (W 0.00547422) | - | 🔵 colmat 4.73× faster than `lapack-aocl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.2036 ± 0.00364897 (W 0.00369488) | - | 7.83372 ± 0.0822147 (W 0.0201969) | - | 🔵 colmat 6.51× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.361828 ± 0.000392148 (W 0.00235933) | - | 1.11662 ± 0.00327978 (W 0.00345742) | - | 🔵 colmat 3.09× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.12393 ± 0.00498405 (W 0.00235061) | - | 6.66434 ± 0.0766577 (W 0.0197402) | - | 🔵 colmat 5.93× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n512/b1` | 4.52004 ± 0.0193044 (W 0.0086291) | - | 29.7684 ± 0.182515 (W 0.0432226) | - | 🔵 colmat 6.59× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.121256 ± 0.00102442 (W 0.00075341) | - | 0.150835 ± 0.0024893 (W 0.000273599) | - | 🔵 colmat 1.24× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.9199 ± 0.027531 (W 0.00428434) | - | 10.7469 ± 0.123048 (W 0.0315582) | - | 🔵 colmat 5.60× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.251042 ± 0.000218998 (W 0.00113401) | - | 1.0799 ± 0.0138631 (W 0.00222901) | - | 🔵 colmat 4.30× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.378578 ± 0.00112942 (W 0.000841053) | - | 1.79461 ± 0.00904337 (W 0.00264984) | - | 🔵 colmat 4.74× faster than `lapack-aocl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.24491 ± 0.00656141 (W 0.00170386) | - | 8.04318 ± 0.0328106 (W 0.038815) | - | 🔵 colmat 6.46× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.31675 ± 0.00210673 (W 0.00151492) | 0.528643 ± 0.00258894 (W 0.00131511) | 0.504735 ± 0.00375086 (W 0.00142556) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `qp3/n256/b1` | 1.15683 ± 0.0119072 (W 0.0037953) | 2.64193 ± 0.0229541 (W 0.00722888) | 3.18527 ± 0.0202346 (W 0.00972652) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-aocl` |  |
| `qp3/n512/b1` | 4.99734 ± 0.0251903 (W 0.014234) | 6.81369 ± 0.0100818 (W 0.00817038) | 20.3658 ± 1.51888 (W 0.697586) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 4.08× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/n64/b1` | 0.086677 ± 0.000619435 (W 0.000553045) | 0.096187 ± 0.000277308 (W 0.000936456) | 0.094627 ± 0.00061403 (W 0.000246467) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.80801 ± 0.00671353 (W 0.00466128) | 4.90835 ± 0.0178794 (W 0.00662161) | 13.153 ± 0.104886 (W 0.0882395) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-aocl` |  |
| `qp3/1024x64/b1` | 0.566751 ± 0.00246463 (W 0.00181475) | 1.1619 ± 0.00336793 (W 0.00194943) | 0.937431 ± 0.00618241 (W 0.00377983) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `qp3/256x128/b1` | 0.509114 ± 0.00372021 (W 0.00145595) | 1.11052 ± 0.00127107 (W 0.00230114) | 0.97464 ± 0.00348 (W 0.00121205) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `qp3/512x256/b1` | 1.9952 ± 0.0108284 (W 0.00217083) | 3.27104 ± 0.0175632 (W 0.00301718) | 6.24609 ± 0.12202 (W 0.00465243) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 3.13× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.37427 ± 0.00144578 (W 0.00292252) | - | 2.15409 ± 0.00898334 (W 0.0136215) | - | 🔵 colmat 1.57× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.80617 ± 0.00461843 (W 0.00298363) | - | 2.55729 ± 0.0111531 (W 0.00864757) | - | 🔵 colmat 1.42× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.88952 ± 0.0372855 (W 0.00845779) | - | 11.1442 ± 0.0467236 (W 0.0359622) | - | 🔵 colmat 1.89× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.41406 ± 0.0204947 (W 0.0192309) | - | 12.8625 ± 0.0604868 (W 0.0378223) | - | 🔵 colmat 1.73× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 28.4642 ± 0.31018 (W 0.0624912) | - | 56.3938 ± 1.39877 (W 9.77823) | - | 🔵 colmat 1.98× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 33.3274 ± 0.0471862 (W 0.0579461) | - | 84.7591 ± 15.6478 (W 16.7063) | - | 🔵 colmat 2.54× faster than `lapack-aocl` (marginal: spread 0.61 of the difference) | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.378468 ± 0.00158203 (W 0.00145527) | - | 0.493075 ± 0.00229471 (W 0.00218953) | - | 🔵 colmat 1.30× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.496844 ± 0.00147886 (W 0.00141144) | - | 0.595811 ± 0.00356189 (W 0.00263312) | - | 🔵 colmat 1.20× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 11.1924 ± 0.0236786 (W 0.0199231) | - | 26.3083 ± 0.30342 (W 0.0936284) | - | 🔵 colmat 2.35× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 12.7437 ± 0.0191928 (W 0.0165718) | - | 27.796 ± 0.102757 (W 1.22684) | - | 🔵 colmat 2.18× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.21702 ± 0.00196671 (W 0.00331537) | - | 2.30129 ± 0.0418533 (W 0.00451862) | - | 🔵 colmat 1.89× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.32823 ± 0.00201206 (W 0.00257127) | - | 2.52698 ± 0.0387009 (W 0.00483878) | - | 🔵 colmat 1.90× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.03825 ± 0.00675487 (W 0.00361988) | - | 3.89668 ± 0.0274253 (W 0.00994572) | - | 🔵 colmat 1.91× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.46923 ± 0.010867 (W 0.00385032) | - | 4.34493 ± 0.00949569 (W 0.0135481) | - | 🔵 colmat 1.76× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 8.34571 ± 0.0102592 (W 0.0200726) | - | 18.6988 ± 0.0822185 (W 0.0415842) | - | 🔵 colmat 2.24× faster than `lapack-aocl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 9.86081 ± 0.0103807 (W 0.0157582) | - | 20.2685 ± 0.066312 (W 0.0220901) | - | 🔵 colmat 2.06× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.708 ± 0.030616 (W 0.00677307) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.74136 ± 0.0239216 (W 0.00630784) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 12.3457 ± 0.0133839 (W 0.0163435) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 12.3553 ± 0.156747 (W 0.0162577) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 70.1103 ± 1.78569 (W 0.31656) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 69.4788 ± 0.890925 (W 0.0830293) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.746277 ± 0.0029249 (W 0.0025908) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.757817 ± 0.00226956 (W 0.00182908) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 16.9633 ± 0.107117 (W 0.0177758) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 17.0242 ± 0.022059 (W 0.0176833) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.58239 ± 0.000928613 (W 0.003944) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.58976 ± 0.00227437 (W 0.00380533) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.43821 ± 0.00511904 (W 0.00657601) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.46266 ± 0.0485937 (W 0.00711819) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 14.6842 ± 0.0791752 (W 0.0173873) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 14.6124 ± 0.0844166 (W 0.0207717) | - | - | - | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-aocl/extern/upstream-faer --label evo2-ql-polar-aocl-j1942 --reps 5 --aa 3 --prime-ms 250 --threads 8 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T162006Z-evo2-ql-polar-aocl-j1942/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2929073.391 kHz, median 2968489.5 kHz; max 49.5 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 507 sample(s))  **WARNING: run0-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (33 sample(s) across 6 cell(s); recorded; run kept).**
</details>

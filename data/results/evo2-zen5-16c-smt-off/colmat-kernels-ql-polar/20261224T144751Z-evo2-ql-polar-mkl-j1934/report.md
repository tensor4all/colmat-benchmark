# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T14:57:50.870584Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.84%, worst 510.72% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 38 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.193874 ± 0.00105 (W 0.00133374) | 0.63202 ± 0.0102711 (W 0.00344852) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.241102 ± 0.000623327 (W 0.000861231) | 0.512254 ± 0.00491609 (W 0.0016075) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.535894 ± 0.00101048 (W 0.00149269) | 2.45595 ± 0.0152811 (W 0.00677235) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.871053 ± 0.00160667 (W 0.0038821) | 1.42945 ± 0.0522443 (W 0.00619651) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.20971 ± 0.00590297 (W 0.00440063) | 14.1089 ± 0.132063 (W 0.0688244) | - | 🔵 colmat 6.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.24916 ± 0.023233 (W 0.0104458) | 10.6197 ± 9.29011 (W 10.8964) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.050739 ± 0.000163147 (W 0.000845259) | 0.185324 ± 0.000404562 (W 0.0015758) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046619 ± 0.000135758 (W 0.00019364) | 0.151255 ± 0.0013207 (W 0.00186296) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.03476 ± 0.0528809 (W 0.00342175) | 12.724 ± 0.0427184 (W 0.263181) | - | 🔵 colmat 6.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 2.90422 ± 0.0168337 (W 0.00415637) | 4.89288 ± 3.95936 (W 0.114208) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.434096 ± 0.00171631 (W 0.00300845) | 2.13192 ± 0.0548601 (W 0.0661969) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.617601 ± 0.00196887 (W 0.0050463) | 0.763577 ± 0.0152105 (W 0.0189173) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.30495 ± 0.000394056 (W 0.00179869) | 1.17009 ± 0.00778522 (W 0.00831398) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.431027 ± 0.000992287 (W 0.00161668) | 0.664929 ± 0.00568811 (W 0.0108422) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.06688 ± 0.00168939 (W 0.00229291) | 6.00094 ± 0.0574906 (W 0.0434946) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.58536 ± 0.0111195 (W 0.00685209) | 2.37723 ± 0.116582 (W 0.0330903) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.194514 ± 0.00222728 (W 0.00174692) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.532913 ± 0.00163389 (W 0.00314267) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 1.97588 ± 0.00114768 (W 0.00399336) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.046479 ± 0.000251973 (W 0.000388351) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 1.85259 ± 0.00789469 (W 0.00695474) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.424617 ± 0.00108752 (W 0.00336519) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.308891 ± 0.00219473 (W 0.000935778) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.04038 ± 0.00473694 (W 0.00357896) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.149456 ± 0.000473181 (W 0.000890905) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.470395 ± 0.000625806 (W 0.00164742) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.62211 ± 0.00872918 (W 0.00502444) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036479 ± 5.67186e-05 (W 0.000162044) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.66029 ± 0.00207667 (W 0.00304342) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.119236 ± 0.00132719 (W 0.000743466) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.178945 ± 0.00201857 (W 0.001178) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.502735 ± 0.00175613 (W 0.00189217) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.188314 ± 0.0010416 (W 0.000833876) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.554943 ± 0.00191651 (W 0.00192812) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 1.99202 ± 0.00282686 (W 0.00386186) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.064058 ± 0.000252389 (W 0.000222104) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.709717 ± 0.00186861 (W 0.0029885) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.116096 ± 0.000248697 (W 0.000522178) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.198364 ± 0.000145717 (W 0.00107197) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.587691 ± 0.0009154 (W 0.00139315) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.203504 ± 0.00183554 (W 0.00145165) | 8.36929 ± 0.0185 (W 0.0101815) | - | 🔵 colmat 41.13× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.742127 ± 0.00346717 (W 0.00375992) | 65.1234 ± 0.109162 (W 0.0477431) | - | 🔵 colmat 87.75× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 2.98425 ± 0.00174047 (W 0.00303795) | 556.304 ± 24.9938 (W 1.93473) | - | 🔵 colmat 186.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.048218 ± 0.000121985 (W 0.000227436) | 1.12389 ± 0.000469184 (W 0.00189043) | - | 🔵 colmat 23.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.04995 ± 0.00688374 (W 0.00376274) | 379.453 ± 5.05928 (W 0.311685) | - | 🔵 colmat 185.10× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.376248 ± 0.000870695 (W 0.00270561) | 24.4558 ± 0.04296 (W 0.0375555) | - | 🔵 colmat 65.00× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.342589 ± 0.0017422 (W 0.0011805) | 20.4171 ± 0.0182441 (W 0.0126043) | - | 🔵 colmat 59.60× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.22311 ± 0.0081985 (W 0.00349888) | 162.879 ± 1.49651 (W 0.617773) | - | 🔵 colmat 133.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.97586 ± 0.00589813 (W 0.00422266) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.41134 ± 0.00126707 (W 0.00214952) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.82047 ± 0.0152032 (W 0.00588313) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.37459 ± 0.0193326 (W 0.00947191) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 18.3808 ± 0.0419428 (W 0.0409499) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 23.8885 ± 0.09443 (W 0.021287) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.253642 ± 0.00939578 (W 0.00104106) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=well]` | 0.377169 ± 0.00146127 (W 0.00132635) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.78354 ± 0.015794 (W 0.0137175) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 8.54854 ± 0.374058 (W 0.0117354) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.721187 ± 0.00968342 (W 0.00474701) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.852924 ± 0.00374419 (W 0.0064407) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.31082 ± 0.0026387 (W 0.00278514) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.75127 ± 0.0186692 (W 0.00347585) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.28979 ± 0.124619 (W 0.0145958) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.78363 ± 0.140227 (W 0.00988024) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.3397 ± 0.00682379 (W 0.00267465) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.37758 ± 0.00710981 (W 0.00392587) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.37516 ± 0.0287068 (W 0.00699317) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.47401 ± 0.0175132 (W 0.00855652) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 33.5037 ± 0.101053 (W 0.0350805) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 33.8947 ± 0.199005 (W 0.0449589) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.352009 ± 0.00435086 (W 0.00152388) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.361349 ± 0.00403527 (W 0.000974443) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 8.36005 ± 0.0571349 (W 0.0108895) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.44447 ± 0.0237057 (W 0.00916806) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.803774 ± 0.0128006 (W 0.00402275) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.819974 ± 0.00971986 (W 0.00251351) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.68787 ± 0.00823283 (W 0.00429183) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.71981 ± 0.00877409 (W 0.00395778) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 6.85197 ± 0.0274113 (W 0.00928503) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 6.9228 ± 0.030437 (W 0.00891413) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.156976 ± 0.00103773 (W 0.000818615) | 0.428397 ± 0.0075265 (W 0.0022279) | 0.154195 ± 0.000234009 (W 0.0017562) | 🔵 colmat 2.73× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.228142 ± 0.00106532 (W 0.00111766) | 0.500285 ± 0.00756329 (W 0.00276118) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.487076 ± 0.0015794 (W 0.00160296) | 1.2548 ± 0.00264132 (W 0.00957127) | 0.654659 ± 0.00119625 (W 0.00262147) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.802224 ± 0.00134542 (W 0.00305077) | 1.31491 ± 0.00383278 (W 0.00407433) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.78377 ± 0.00496313 (W 0.0023243) | 4.1419 ± 0.0475925 (W 0.0206506) | 3.45194 ± 0.00593714 (W 0.0102414) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.00574 ± 0.0102316 (W 0.0045079) | 4.23837 ± 0.0501603 (W 0.337717) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.038389 ± 0.000271036 (W 0.00023774) | 0.141606 ± 0.000746659 (W 0.00122099) | 0.056358 ± 0.000296704 (W 0.000226844) | 🔵 colmat 3.69× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042339 ± 0.000115902 (W 0.000248444) | 0.149495 ± 0.000902792 (W 0.00109721) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.78858 ± 0.0040971 (W 0.00358334) | 3.7109 ± 0.0100677 (W 0.0179477) | 2.61305 ± 0.00429912 (W 0.010918) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 2.65403 ± 0.00684533 (W 0.0066537) | 3.8763 ± 0.152131 (W 0.294564) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.363068 ± 0.000140001 (W 0.00153422) | 0.682719 ± 0.00415146 (W 0.00258713) | 0.312391 ± 0.00113561 (W 0.00157066) | 🔵 colmat 1.88× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.551173 ± 0.00324771 (W 0.00361108) | 0.714548 ± 0.0164297 (W 0.0225368) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.279052 ± 0.000871091 (W 0.00164541) | 0.619621 ± 0.0137676 (W 0.00311895) | 0.246223 ± 0.0010459 (W 0.000996466) | 🔵 colmat 2.22× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.401928 ± 0.00199906 (W 0.00226788) | 0.64163 ± 0.0136549 (W 0.011781) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 0.97042 ± 0.000814144 (W 0.00252031) | 2.00008 ± 0.00301537 (W 0.0140776) | 1.37071 ± 0.00132666 (W 0.00463222) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-mkl` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.47854 ± 0.0107274 (W 0.00277076) | 2.12361 ± 0.0336831 (W 0.0696312) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.188584 ± 0.00101088 (W 0.00139759) | - | 0.424847 ± 0.00130439 (W 0.00397787) | - | 🔵 colmat 2.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.556183 ± 0.00174888 (W 0.00265558) | - | 1.79652 ± 0.0123521 (W 0.00523803) | - | 🔵 colmat 3.23× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 1.98471 ± 0.00479758 (W 0.00194771) | - | 10.4575 ± 0.0595578 (W 0.0164518) | - | 🔵 colmat 5.27× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063658 ± 0.000179258 (W 0.000255832) | - | 0.122806 ± 0.000867525 (W 0.0010696) | - | 🔵 colmat 1.93× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.40458 ± 0.0127474 (W 0.0046693) | - | 5.39031 ± 0.142663 (W 0.00862383) | - | 🔵 colmat 2.24× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 0.563082 ± 0.00213011 (W 0.00202457) | - | 0.791096 ± 0.00382521 (W 0.00358243) | - | 🔵 colmat 1.40× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.33159 ± 0.0011711 (W 0.00161504) | - | 0.678838 ± 0.00760588 (W 0.00354871) | - | 🔵 colmat 2.05× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.20522 ± 0.00335783 (W 0.002478) | - | 3.26916 ± 0.00639084 (W 0.00827465) | - | 🔵 colmat 2.71× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.236043 ± 0.00125285 (W 0.00247593) | - | 0.443536 ± 0.00238109 (W 0.00254082) | - | 🔵 colmat 1.88× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.517844 ± 0.00153494 (W 0.00191314) | - | 1.51099 ± 0.0116535 (W 0.00654156) | - | 🔵 colmat 2.92× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.05067 ± 0.0183638 (W 0.00505418) | - | 5.77658 ± 0.0527889 (W 0.0123014) | - | 🔵 colmat 2.82× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.074848 ± 0.000425665 (W 0.00072038) | - | 0.129456 ± 0.000379781 (W 0.00128292) | - | 🔵 colmat 1.73× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.731638 ± 0.00373873 (W 0.00124436) | - | 2.29159 ± 0.00891663 (W 0.00495662) | - | 🔵 colmat 3.13× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.104316 ± 0.000590238 (W 0.000790501) | - | 0.30787 ± 0.00217525 (W 0.0016629) | - | 🔵 colmat 2.95× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.179185 ± 0.000363704 (W 0.00136366) | - | 0.538363 ± 0.00328969 (W 0.00379479) | - | 🔵 colmat 3.00× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.561313 ± 0.00296746 (W 0.00227187) | - | 1.90114 ± 0.0104991 (W 0.00718215) | - | 🔵 colmat 3.39× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.244972 ± 0.0042106 (W 0.00353523) | - | 0.395477 ± 0.00175841 (W 0.00359421) | - | 🔵 colmat 1.61× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.538084 ± 0.000924067 (W 0.00186308) | - | 1.57863 ± 0.00869924 (W 0.00630241) | - | 🔵 colmat 2.93× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 2.04418 ± 0.00437978 (W 0.00329886) | - | 12.2207 ± 0.94941 (W 0.0293317) | - | 🔵 colmat 5.98× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.078918 ± 0.000441464 (W 0.00111298) | - | 0.123686 ± 8.18535e-05 (W 0.00150488) | - | 🔵 colmat 1.57× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.815385 ± 0.00033866 (W 0.00199997) | - | 2.95256 ± 0.0478996 (W 0.00476418) | - | 🔵 colmat 3.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.115756 ± 0.000447102 (W 0.000434954) | - | 0.402037 ± 0.00151027 (W 0.00269219) | - | 🔵 colmat 3.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.189304 ± 0.00122973 (W 0.00184086) | - | 0.509214 ± 0.00217145 (W 0.00299215) | - | 🔵 colmat 2.69× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.583221 ± 0.00177447 (W 0.00219938) | - | 2.49759 ± 0.0218533 (W 0.00847744) | - | 🔵 colmat 4.28× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.205413 ± 0.00219668 (W 0.00155156) | 0.260092 ± 0.00103737 (W 0.00109705) | 0.285951 ± 0.00113734 (W 0.00102358) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-mkl` |  |
| `qp3/n256/b1` | 0.756187 ± 0.00446853 (W 0.00326114) | 1.27333 ± 0.00213565 (W 0.00499217) | 1.58691 ± 0.0436011 (W 0.00313328) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 2.88678 ± 0.0185065 (W 0.00712477) | 3.77553 ± 0.0219029 (W 0.010612) | 12.4983 ± 0.176256 (W 0.012677) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 4.33× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.044559 ± 0.000346458 (W 0.000127978) | 0.055439 ± 0.0001005 (W 0.000704536) | 0.053599 ± 0.000142397 (W 0.000100231) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 1.92753 ± 0.00189967 (W 0.00297064) | 2.45422 ± 0.0124433 (W 0.00558273) | 6.75728 ± 0.0384829 (W 0.0052601) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 0.324929 ± 0.000809401 (W 0.00146214) | 0.531723 ± 0.00203139 (W 0.00185459) | 0.565732 ± 0.00338349 (W 0.00136919) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.335579 ± 0.00263032 (W 0.00223014) | 0.520083 ± 0.000877348 (W 0.0021765) | 0.521713 ± 0.00102142 (W 0.00163301) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 1.15973 ± 0.00146439 (W 0.00335525) | 1.70987 ± 0.00224134 (W 0.00460196) | 3.41503 ± 0.0586059 (W 0.0045438) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.95723 ± 0.00230825 (W 0.0031234) | - | 1.31448 ± 0.00516961 (W 0.00496696) | - | 🔵 colmat 1.37× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39125 ± 0.00157068 (W 0.00368578) | - | 1.74102 ± 0.00547238 (W 0.00440374) | - | 🔵 colmat 1.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.7438 ± 0.00690223 (W 0.00361032) | - | 6.93876 ± 0.03564 (W 0.00623178) | - | 🔵 colmat 1.85× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.26186 ± 0.00793821 (W 0.012137) | - | 8.44783 ± 0.0853392 (W 0.0163362) | - | 🔵 colmat 1.61× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 16.3151 ± 0.0422164 (W 0.0286503) | - | 35.2618 ± 1.38767 (W 0.109679) | - | 🔵 colmat 2.16× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 21.8366 ± 0.0122093 (W 0.0227671) | - | 42.279 ± 0.430445 (W 0.0319595) | - | 🔵 colmat 1.94× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.250912 ± 0.00558624 (W 0.000636626) | - | 0.32832 ± 0.00183608 (W 0.00139541) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.373219 ± 0.000939424 (W 0.00161984) | - | 0.457546 ± 0.00120426 (W 0.00128796) | - | 🔵 colmat 1.23× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 5.77741 ± 0.0396798 (W 0.011385) | - | 11.631 ± 0.042601 (W 0.0315278) | - | 🔵 colmat 2.01× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 7.40762 ± 0.0313649 (W 0.012133) | - | 13.2487 ± 0.00680687 (W 0.0261637) | - | 🔵 colmat 1.79× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.664289 ± 0.00184605 (W 0.00240354) | - | 0.97635 ± 0.00355144 (W 0.00293187) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.793965 ± 0.000650528 (W 0.00214501) | - | 1.10289 ± 0.00117474 (W 0.00207416) | - | 🔵 colmat 1.39× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.2783 ± 0.00265076 (W 0.00233019) | - | 1.88846 ± 0.00761052 (W 0.00622018) | - | 🔵 colmat 1.48× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.7343 ± 0.00538487 (W 0.00384686) | - | 2.31484 ± 0.00640069 (W 0.005906) | - | 🔵 colmat 1.33× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 4.8373 ± 0.00374272 (W 0.00669283) | - | 9.73784 ± 0.107473 (W 0.0139252) | - | 🔵 colmat 2.01× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.41272 ± 0.0170586 (W 0.00892696) | - | 11.3114 ± 0.292669 (W 0.0141823) | - | 🔵 colmat 1.76× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.34352 ± 0.0121605 (W 0.00625004) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.37675 ± 0.0128026 (W 0.00595883) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.54004 ± 0.0284192 (W 0.00719333) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.58224 ± 0.0170602 (W 0.00522534) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 38.0469 ± 0.0372995 (W 0.0403735) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 38.2828 ± 0.0754825 (W 0.0468316) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.35175 ± 0.00176729 (W 0.00118999) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.360338 ± 0.00100251 (W 0.00201971) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 8.56524 ± 0.539089 (W 0.0110349) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.63742 ± 1.08031 (W 0.020493) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.783076 ± 0.00275409 (W 0.00209898) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.790475 ± 0.00170625 (W 0.00278426) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.67464 ± 0.00937763 (W 0.00435252) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.7192 ± 0.00989078 (W 0.0062681) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 8.69706 ± 0.743498 (W 0.0132954) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 7.69839 ± 0.482038 (W 0.0175463) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.372259 ± 0.00112364 (W 0.00154022) | 0.881303 ± 0.0106795 (W 0.00308102) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.511253 ± 0.00322517 (W 0.00185954) | 0.805075 ± 0.00463683 (W 0.00261944) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.19393 ± 0.00616688 (W 0.00379368) | 3.94394 ± 0.0268043 (W 0.0172533) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.83687 ± 0.00660928 (W 0.00365108) | 2.51229 ± 0.209896 (W 0.0120784) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.94948 ± 0.0247813 (W 0.00889307) | 16.6065 ± 0.996912 (W 0.0489053) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.22827 ± 0.014076 (W 0.0129997) | 20.8761 ± 19.1836 (W 7.24904) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.097357 ± 0.00057761 (W 0.000357561) | 0.270162 ± 0.000945156 (W 0.00290358) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.115137 ± 0.00169221 (W 0.00132653) | 0.244913 ± 0.0020254 (W 0.00192834) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.96309 ± 0.144174 (W 0.0108089) | 20.6304 ± 0.166612 (W 0.136266) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 6.39239 ± 0.00790249 (W 0.0106476) | 11.3185 ± 17.8148 (W 0.600458) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.780125 ± 0.0117698 (W 0.00354959) | 2.7039 ± 0.817028 (W 0.0553588) | - | 🔵 colmat 3.47× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.20204 ± 0.00588772 (W 0.00419115) | 1.30457 ± 3.40624 (W 0.0962283) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.616061 ± 0.00151849 (W 0.00220857) | 1.6441 ± 0.0123585 (W 0.0126432) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.876023 ± 0.00385202 (W 0.00318895) | 1.114 ± 0.014604 (W 0.0124533) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.48382 ± 0.0307943 (W 0.0034069) | 9.87044 ± 0.199231 (W 0.0417021) | - | 🔵 colmat 3.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 3.37559 ± 0.0145522 (W 0.00703273) | 4.83793 ± 0.0630189 (W 0.285422) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.364068 ± 0.000655027 (W 0.00197848) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.13818 ± 0.00311711 (W 0.00337858) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.24328 ± 0.13496 (W 0.00599108) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.093948 ± 0.000357687 (W 0.00045391) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.37134 ± 0.106848 (W 0.00861216) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.781865 ± 0.00173298 (W 0.00286789) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.593112 ± 0.000736791 (W 0.00225689) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.2818 ± 0.00819385 (W 0.00511388) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.326801 ± 0.0018157 (W 0.00129777) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.05269 ± 0.00437195 (W 0.0032392) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.88675 ± 0.00235327 (W 0.00477669) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.099447 ± 0.000433978 (W 9.15423e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.72116 ± 0.0106054 (W 0.00416128) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.270402 ± 0.00186433 (W 0.0011053) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.380618 ± 0.00117758 (W 0.00137708) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.1256 ± 0.00144195 (W 0.00223842) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.361648 ± 0.00203224 (W 0.00206346) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.20334 ± 0.0035052 (W 0.00264675) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.43591 ± 0.00890627 (W 0.00728647) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.116717 ± 0.00035144 (W 0.000438023) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.77429 ± 0.00373032 (W 0.00454776) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.250662 ± 0.00109779 (W 0.00146673) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.418687 ± 0.00137932 (W 0.00166234) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.2853 ± 0.000560833 (W 0.0020392) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.32482 ± 0.00177399 (W 0.00178651) | 9.04697 ± 0.00763573 (W 0.00472126) | - | 🔵 colmat 27.85× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.19269 ± 0.00346155 (W 0.00203331) | 72.6116 ± 1.65103 (W 0.180989) | - | 🔵 colmat 60.88× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 5.12825 ± 0.0197046 (W 0.00465367) | 583.433 ± 33.9529 (W 3.65378) | - | 🔵 colmat 113.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.092047 ± 0.000750755 (W 0.000446338) | 1.21473 ± 0.00192814 (W 0.00206023) | - | 🔵 colmat 13.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.86864 ± 0.0023466 (W 0.00523704) | 369.02 ± 0.826443 (W 0.731062) | - | 🔵 colmat 95.39× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.606612 ± 0.00164792 (W 0.0010256) | 26.6281 ± 0.284595 (W 0.0274033) | - | 🔵 colmat 43.90× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.533163 ± 0.00106687 (W 0.00207329) | 22.02 ± 0.0472869 (W 0.0065589) | - | 🔵 colmat 41.30× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.04113 ± 0.00604011 (W 0.00346675) | 200.706 ± 0.891758 (W 0.523266) | - | 🔵 colmat 98.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.37718 ± 0.00525855 (W 0.00239051) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.79575 ± 0.00290167 (W 0.00296181) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 6.13938 ± 0.146307 (W 0.00902114) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.60056 ± 0.125236 (W 0.00782839) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 29.98 ± 0.541621 (W 0.0354495) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 35.377 ± 0.131006 (W 0.0456396) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.376957 ± 0.00238786 (W 0.00138602) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.490493 ± 0.0153501 (W 0.00245859) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.051 ± 0.0278587 (W 0.0190614) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 14.5923 ± 0.028509 (W 0.0132362) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.26367 ± 0.00400649 (W 0.00257358) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.37956 ± 0.00345882 (W 0.00346195) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.06027 ± 0.00883842 (W 0.00466513) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.48851 ± 0.018747 (W 0.00641446) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 9.18633 ± 0.0349259 (W 0.0125508) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 10.7397 ± 0.0424422 (W 0.0169156) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.68226 ± 0.0178421 (W 0.00504293) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.72584 ± 0.0117799 (W 0.00557726) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 11.6112 ± 0.0181485 (W 0.00897675) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 11.9094 ± 0.0885093 (W 0.0189862) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 65.4612 ± 0.763788 (W 0.111784) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 65.3855 ± 0.148709 (W 0.100105) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.751826 ± 0.00271027 (W 0.00280507) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.773096 ± 0.000587736 (W 0.00183869) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 18.627 ± 1.02527 (W 0.0241674) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 18.9633 ± 1.82216 (W 0.032864) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.6741 ± 0.012161 (W 0.00388627) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.65061 ± 0.0256039 (W 0.00336297) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.35139 ± 0.00609075 (W 0.00764101) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.40359 ± 0.00757062 (W 0.00457794) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 15.0487 ± 0.146337 (W 0.0266646) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 15.3357 ± 0.154541 (W 0.019726) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.34322 ± 0.00294544 (W 0.00171386) | 0.632049 ± 0.0101764 (W 0.00219695) | 0.370308 ± 0.00191559 (W 0.00194351) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.493495 ± 0.0021197 (W 0.00248991) | 0.777537 ± 0.00748884 (W 0.00412132) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.10432 ± 0.00179923 (W 0.0022598) | 2.15992 ± 0.00360721 (W 0.00963473) | 1.93939 ± 0.00534868 (W 0.00543786) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.77277 ± 0.00748833 (W 0.00453006) | 2.79267 ± 0.00626748 (W 0.176683) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.45084 ± 0.0157648 (W 0.00549593) | 8.22775 ± 0.00600187 (W 0.124791) | 9.2248 ± 0.0149289 (W 0.019019) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 6.92519 ± 0.0482004 (W 0.00983001) | 11.9854 ± 2.08276 (W 3.29277) | - | 🔵 colmat 1.73× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.085357 ± 0.000995791 (W 0.000377108) | 0.214763 ± 0.00267442 (W 0.00117376) | 0.154435 ± 0.000759632 (W 0.0010014) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.111617 ± 0.00150478 (W 0.00125851) | 0.239533 ± 0.00311747 (W 0.00221988) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.31808 ± 0.011087 (W 0.00915974) | 7.48856 ± 0.0324549 (W 0.0260377) | 8.71651 ± 0.0296487 (W 0.0198243) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.11289 ± 0.0196387 (W 0.00886759) | 9.20065 ± 3.7087 (W 0.86613) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.725278 ± 0.00796367 (W 0.00295714) | 1.20674 ± 0.0053144 (W 0.0105742) | 1.25382 ± 0.00319498 (W 0.00266994) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.13135 ± 0.00604719 (W 0.00348926) | 1.40727 ± 4.10887 (W 0.15421) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.592121 ± 0.00155026 (W 0.00150911) | 1.02255 ± 0.00265831 (W 0.00358942) | 0.761716 ± 0.0026609 (W 0.00178023) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.844633 ± 0.00274637 (W 0.002916) | 1.07401 ± 0.00779503 (W 0.0147015) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.19812 ± 0.00955206 (W 0.00276489) | 3.82963 ± 0.204164 (W 0.0256523) | 4.28684 ± 0.00885519 (W 0.00618894) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.24141 ± 0.016354 (W 0.00740088) | 3.92587 ± 0.545609 (W 0.145057) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.362718 ± 0.00286497 (W 0.00114856) | - | 0.67725 ± 0.00102634 (W 0.002789) | - | 🔵 colmat 1.87× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.20296 ± 0.00320965 (W 0.00234326) | - | 3.41478 ± 0.020559 (W 0.00620489) | - | 🔵 colmat 2.84× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 4.43285 ± 0.0112422 (W 0.00596459) | - | 16.3187 ± 0.292075 (W 0.0250119) | - | 🔵 colmat 3.68× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.116877 ± 0.00103017 (W 0.000464443) | - | 0.166135 ± 0.000401971 (W 0.00101449) | - | 🔵 colmat 1.42× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.69979 ± 0.0127238 (W 0.00643718) | - | 10.8754 ± 0.152438 (W 0.02008) | - | 🔵 colmat 2.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.96 ± 0.00178675 (W 0.00154367) | - | 2.25551 ± 0.00746914 (W 0.00311349) | - | 🔵 colmat 2.35× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.670769 ± 0.00154872 (W 0.00118349) | - | 1.32674 ± 0.00675275 (W 0.00588663) | - | 🔵 colmat 1.98× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.40327 ± 0.00642262 (W 0.00565372) | - | 5.94314 ± 0.06768 (W 0.0132923) | - | 🔵 colmat 2.47× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.33464 ± 0.000618539 (W 0.00131202) | - | 0.64403 ± 0.00308779 (W 0.00287936) | - | 🔵 colmat 1.92× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.1133 ± 0.0034391 (W 0.00282379) | - | 2.76554 ± 0.0207235 (W 0.0054922) | - | 🔵 colmat 2.48× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.4854 ± 0.0296229 (W 0.00612338) | - | 11.2347 ± 0.10432 (W 0.0238443) | - | 🔵 colmat 2.50× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.112537 ± 0.00125546 (W 0.000772679) | - | 0.170895 ± 0.000303167 (W 0.00133096) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.85793 ± 0.0316718 (W 0.00661822) | - | 5.55778 ± 0.0825581 (W 0.0250124) | - | 🔵 colmat 2.99× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.236663 ± 0.00169715 (W 0.000910101) | - | 0.725757 ± 0.0110101 (W 0.00373194) | - | 🔵 colmat 3.07× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.371618 ± 0.00113894 (W 0.00139293) | - | 0.898622 ± 0.00156291 (W 0.00433676) | - | 🔵 colmat 2.42× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.20506 ± 0.00659714 (W 0.0071101) | - | 3.65281 ± 0.0736898 (W 0.00848218) | - | 🔵 colmat 3.03× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.360499 ± 0.00155056 (W 0.00293027) | - | 0.768426 ± 0.00289602 (W 0.00197652) | - | 🔵 colmat 2.13× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.12545 ± 0.0068811 (W 0.00209161) | - | 4.44045 ± 0.0818559 (W 0.0130886) | - | 🔵 colmat 3.95× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 4.33305 ± 0.120774 (W 0.00708801) | - | 23.9492 ± 1.40933 (W 0.0647381) | - | 🔵 colmat 5.53× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.121256 ± 0.000562661 (W 0.000685214) | - | 0.171425 ± 0.000296935 (W 0.00193212) | - | 🔵 colmat 1.41× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.92183 ± 0.0106362 (W 0.00352908) | - | 7.66549 ± 0.197063 (W 0.0198725) | - | 🔵 colmat 3.99× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.250252 ± 0.000850431 (W 0.00113991) | - | 1.0204 ± 0.00279161 (W 0.00417758) | - | 🔵 colmat 4.08× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.375648 ± 0.000646638 (W 0.00178462) | - | 1.19759 ± 0.00213317 (W 0.00698519) | - | 🔵 colmat 3.19× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.24401 ± 0.0101191 (W 0.00313756) | - | 5.60207 ± 0.574841 (W 0.0118274) | - | 🔵 colmat 4.50× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.31422 ± 0.00327001 (W 0.000802415) | 0.527464 ± 0.00167378 (W 0.00262337) | 1.01304 ± 0.00518769 (W 0.00301876) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` |  |
| `qp3/n256/b1` | 1.15405 ± 0.00198631 (W 0.00197868) | 2.67738 ± 0.0166858 (W 0.00751528) | 5.44694 ± 0.0176695 (W 0.00377979) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 4.72× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 4.98884 ± 0.0161433 (W 0.0101876) | 6.81466 ± 0.00985871 (W 0.00915298) | 31.7128 ± 0.0581819 (W 0.00987393) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 6.36× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.087487 ± 0.000824433 (W 0.0004032) | 0.098217 ± 0.000345789 (W 0.00073343) | 0.132506 ± 0.000255147 (W 0.00108652) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.73816 ± 0.00379268 (W 0.00646466) | 4.89854 ± 0.0128952 (W 0.0212175) | 19.7869 ± 0.0932628 (W 0.010882) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 5.29× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 0.554223 ± 0.00394264 (W 0.00168789) | 1.15642 ± 0.00561019 (W 0.00323506) | 1.9641 ± 0.00665774 (W 0.00348752) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 3.54× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.504434 ± 0.00464582 (W 0.00197328) | 1.1071 ± 0.00102628 (W 0.0046105) | 1.82271 ± 0.00232307 (W 0.00335882) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 1.97369 ± 0.01477 (W 0.00578814) | 3.26174 ± 0.0141432 (W 0.00817567) | 10.3852 ± 0.00892166 (W 0.00727432) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.36671 ± 0.00320888 (W 0.00369543) | - | 2.18182 ± 0.0051044 (W 0.00325204) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.78916 ± 0.0100659 (W 0.00350726) | - | 2.62435 ± 0.00802869 (W 0.00588216) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.85343 ± 0.00369612 (W 0.00849882) | - | 11.695 ± 0.0838405 (W 0.0188606) | - | 🔵 colmat 2.00× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.35902 ± 0.0212792 (W 0.0115837) | - | 13.3757 ± 0.0482667 (W 0.0285109) | - | 🔵 colmat 1.82× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 27.8938 ± 0.0205235 (W 0.0588932) | - | 62.6625 ± 1.6824 (W 0.0375553) | - | 🔵 colmat 2.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 33.3247 ± 0.0463366 (W 0.0523) | - | 71.7721 ± 0.0303212 (W 0.0637638) | - | 🔵 colmat 2.15× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.375429 ± 0.00492879 (W 0.00190862) | - | 0.569351 ± 0.000565723 (W 0.00118121) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.490526 ± 0.00155892 (W 0.0018443) | - | 0.690538 ± 0.000143925 (W 0.0025292) | - | 🔵 colmat 1.41× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 11.1077 ± 0.131083 (W 0.0184822) | - | 23.5201 ± 0.0947811 (W 0.0230669) | - | 🔵 colmat 2.12× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 12.7989 ± 0.0511325 (W 0.0219765) | - | 24.9501 ± 0.0297878 (W 0.0281759) | - | 🔵 colmat 1.95× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.19927 ± 0.00468369 (W 0.00148417) | - | 2.75428 ± 0.00446423 (W 0.00723175) | - | 🔵 colmat 2.30× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.31511 ± 0.00417965 (W 0.00305276) | - | 2.91649 ± 0.00593404 (W 0.00635416) | - | 🔵 colmat 2.22× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.01902 ± 0.00695988 (W 0.00371344) | - | 3.38053 ± 0.024137 (W 0.00916336) | - | 🔵 colmat 1.67× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.44842 ± 0.0109654 (W 0.00652962) | - | 3.80869 ± 0.0176369 (W 0.00550617) | - | 🔵 colmat 1.56× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 8.29142 ± 0.0342166 (W 0.0166883) | - | 17.9534 ± 0.309291 (W 0.0307453) | - | 🔵 colmat 2.17× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 9.81799 ± 0.0263183 (W 0.0149934) | - | 19.1579 ± 0.0266203 (W 0.0313824) | - | 🔵 colmat 1.95× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.68665 ± 0.00849046 (W 0.00309972) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.71734 ± 0.00914636 (W 0.00366989) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 12.141 ± 0.122391 (W 0.0216564) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 12.4204 ± 0.0442046 (W 0.00699676) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 68.9137 ± 0.398541 (W 0.0732003) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 69.7202 ± 0.363996 (W 0.0807742) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.747827 ± 0.0042726 (W 0.00174688) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.759346 ± 0.004341 (W 0.00217687) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 17.7521 ± 0.47702 (W 0.0256897) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 17.3872 ± 0.27312 (W 0.0311451) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.58755 ± 0.0172642 (W 0.00324623) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.57405 ± 0.0103646 (W 0.00336388) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.3872 ± 0.00934634 (W 0.00255771) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.44378 ± 0.0180663 (W 0.00322751) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 14.6343 ± 1.35102 (W 0.0192493) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 14.7414 ± 0.34364 (W 0.0271973) | - | - | - | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/upstream-faer --label evo2-ql-polar-mkl-j1934 --reps 5 --aa 3 --prime-ms 250 --threads 8 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T144751Z-evo2-ql-polar-mkl-j1934/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2954488.834 kHz, median 2969751.0 kHz; max 45.625 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 510 sample(s))  **WARNING: run0-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (15 sample(s) across 5 cell(s); recorded; run kept).**
</details>

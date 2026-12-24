# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T14:31:55.521673Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.73%, worst 20.66% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.201484 ± 0.00133395 (W 0.00117929) | 0.549342 ± 0.00182282 (W 0.00283825) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.251672 ± 0.00156218 (W 0.000786053) | 0.411899 ± 0.00191414 (W 0.00265465) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.616651 ± 0.00240093 (W 0.00228397) | 2.2076 ± 0.0146588 (W 0.00979339) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.927515 ± 0.00285858 (W 0.00262962) | 1.40904 ± 0.0135089 (W 0.0040253) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.42069 ± 0.00595351 (W 0.0101562) | 14.1434 ± 0.207116 (W 0.0607007) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.11335 ± 0.0120887 (W 0.00796061) | 6.59246 ± 0.0267658 (W 0.0170115) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.049128 ± 0.000226694 (W 0.000697775) | 0.158955 ± 0.000389898 (W 0.00118568) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046079 ± 0.000271644 (W 0.000141338) | 0.118357 ± 0.000797043 (W 0.000914604) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.49348 ± 0.0160165 (W 0.007613) | 12.461 ± 0.24916 (W 0.183806) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 3.35896 ± 0.00941354 (W 0.00790841) | 4.42597 ± 0.0962886 (W 0.087091) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.471264 ± 0.0039532 (W 0.00225906) | 2.0617 ± 0.0742272 (W 0.0453632) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.64843 ± 0.00152526 (W 0.00208816) | 0.722088 ± 0.0141403 (W 0.0195554) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.340959 ± 0.00173536 (W 0.00136702) | 1.05006 ± 0.00492612 (W 0.0104659) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.452505 ± 0.00165156 (W 0.00200082) | 0.558703 ± 0.0546325 (W 0.0100226) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.30084 ± 0.00363685 (W 0.00223625) | 5.81947 ± 0.0764793 (W 0.0257004) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.76077 ± 0.00887919 (W 0.00402123) | 2.14594 ± 0.127495 (W 0.0445313) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.191264 ± 0.000685493 (W 0.00188235) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.593242 ± 0.000938516 (W 0.00164556) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.89006 ± 0.0085474 (W 0.00875515) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.047139 ± 0.000227729 (W 0.000449488) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.27636 ± 0.00295015 (W 0.00945261) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.480605 ± 0.00119934 (W 0.00156508) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.337649 ± 0.000780711 (W 0.00160492) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.1933 ± 0.00301502 (W 0.00391728) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.154916 ± 0.0011489 (W 0.00026242) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.519146 ± 0.00211972 (W 0.0025195) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 2.42245 ± 0.00643861 (W 0.00343701) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.036859 ± 0.000223383 (W 0.000101248) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.06388 ± 0.00165986 (W 0.0018588) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.141356 ± 0.000190316 (W 0.000440079) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.213084 ± 0.000450256 (W 0.00109555) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.767706 ± 0.00261327 (W 0.00156968) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.195974 ± 0.000951194 (W 0.00163268) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.603412 ± 0.00264299 (W 0.00202471) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.78457 ± 0.00375078 (W 0.00761926) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.063928 ± 0.000901166 (W 0.000254912) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.15588 ± 0.00316869 (W 0.00216288) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.140626 ± 0.000497685 (W 0.000442219) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.232483 ± 0.00149591 (W 0.00147556) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.851023 ± 0.00238156 (W 0.00190704) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.200023 ± 0.00179039 (W 0.000902297) | 8.33764 ± 0.0136311 (W 0.0038354) | - | 🔵 colmat 41.68× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.785435 ± 0.00363405 (W 0.00243326) | 64.9694 ± 2.08761 (W 0.0710572) | - | 🔵 colmat 82.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n512/b1` | 4.19242 ± 0.0199366 (W 0.00597623) | 551.004 ± 2.41177 (W 5.72102) | - | 🔵 colmat 131.43× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n64/b1` | 0.050519 ± 0.000499126 (W 0.000140176) | 1.11424 ± 0.001459 (W 0.00137968) | - | 🔵 colmat 22.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.90686 ± 0.0126423 (W 0.00387487) | 375.159 ± 2.17683 (W 0.36445) | - | 🔵 colmat 129.06× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.409597 ± 0.00227492 (W 0.00279118) | 24.4461 ± 0.0791875 (W 0.0488787) | - | 🔵 colmat 59.68× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.337579 ± 0.00437757 (W 0.00171962) | 20.4339 ± 0.0499271 (W 0.0306845) | - | 🔵 colmat 60.53× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.54311 ± 0.0115007 (W 0.00430806) | 163.21 ± 2.36727 (W 0.111459) | - | 🔵 colmat 105.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.971659 ± 0.005003 (W 0.00280492) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.41599 ± 0.00278741 (W 0.00391074) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.20081 ± 0.0197437 (W 0.00708536) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.73971 ± 0.021861 (W 0.00629617) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 22.2949 ± 0.196238 (W 0.0270461) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 27.7705 ± 0.0362003 (W 0.0449882) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.250772 ± 0.000235018 (W 0.00161018) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.374478 ± 0.000475507 (W 0.00103262) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 7.86101 ± 0.109165 (W 0.0192147) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 9.43675 ± 0.0550221 (W 0.00788812) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.765015 ± 0.00511865 (W 0.00336839) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.899801 ± 0.00215128 (W 0.00451027) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.34192 ± 0.0035061 (W 0.00311219) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.77709 ± 0.00286359 (W 0.00410477) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.86944 ± 0.0262264 (W 0.0100545) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 7.41746 ± 0.10254 (W 0.00789959) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.37796 ± 0.00310123 (W 0.00485863) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.40907 ± 0.00172258 (W 0.00417336) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.34848 ± 0.0204883 (W 0.00585956) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.44318 ± 0.0485962 (W 0.0121105) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 46.9366 ± 1.7373 (W 0.0351467) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=well]` | 45.7152 ± 1.07349 (W 0.0464259) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.354269 ± 0.00284691 (W 0.00214516) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.357669 ± 0.00452078 (W 0.00161579) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 9.85742 ± 0.188508 (W 0.0124719) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 9.966 ± 0.0712134 (W 0.0126368) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.832324 ± 0.00435809 (W 0.00417674) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.844534 ± 0.00502863 (W 0.00304826) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.74201 ± 0.00305351 (W 0.00822221) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.7729 ± 0.00928433 (W 0.00473796) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 7.98996 ± 0.054925 (W 0.0118192) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 8.06239 ± 0.072843 (W 0.0102509) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.169085 ± 0.000427122 (W 0.00071997) | 0.33732 ± 0.000422966 (W 0.00149962) | 0.212183 ± 0.00143514 (W 0.00149391) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.235143 ± 0.00144042 (W 0.00175037) | 0.400208 ± 0.00198901 (W 0.00093296) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.560532 ± 0.00172443 (W 0.00180177) | 1.00743 ± 0.00627461 (W 0.00269301) | 1.01259 ± 0.00391262 (W 0.0041849) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.865893 ± 0.00172264 (W 0.00352058) | 1.3079 ± 0.00563031 (W 0.00462381) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.74456 ± 0.0062383 (W 0.00724214) | 3.67453 ± 0.0117688 (W 0.00715804) | 6.0741 ± 0.107888 (W 0.014264) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.89814 ± 0.0137506 (W 0.0056241) | 4.56616 ± 0.192008 (W 0.00895088) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.038618 ± 0.000266478 (W 0.000188361) | 0.111976 ± 0.00132258 (W 0.000498892) | 0.061089 ± 0.000217417 (W 0.000118828) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042608 ± 0.000256451 (W 0.000262621) | 0.117496 ± 0.001429 (W 0.000900181) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.28276 ± 0.0122709 (W 0.00595754) | 3.26449 ± 0.0261441 (W 0.00802494) | 4.0689 ± 0.0262726 (W 0.0052558) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 3.10065 ± 0.0100677 (W 0.00448554) | 3.4793 ± 0.0798408 (W 0.0975971) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.409726 ± 0.00055922 (W 0.00207276) | 0.60773 ± 0.00408909 (W 0.00401974) | 0.435616 ± 0.00124834 (W 0.00185497) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.5938 ± 0.00607316 (W 0.00362269) | 0.676619 ± 0.0192696 (W 0.0164038) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.30617 ± 0.00077121 (W 0.00152969) | 0.501534 ± 0.00254105 (W 0.003985) | 0.376978 ± 0.000312714 (W 0.00118033) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.426227 ± 0.0017186 (W 0.00246218) | 0.547863 ± 0.0593017 (W 0.0123892) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.1686 ± 0.00669924 (W 0.00223996) | 1.69565 ± 0.00314258 (W 0.00359222) | 2.18035 ± 0.0109393 (W 0.00774984) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.63903 ± 0.00213806 (W 0.00258791) | 1.83924 ± 0.034827 (W 0.04589) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.196323 ± 0.000899891 (W 0.00152875) | - | 0.412377 ± 0.00247532 (W 0.00335888) | - | 🔵 colmat 2.10× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.603442 ± 0.00146882 (W 0.00192731) | - | 1.73273 ± 0.00520332 (W 0.00484098) | - | 🔵 colmat 2.87× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 2.78552 ± 0.000898276 (W 0.00573622) | - | 11.5271 ± 0.0624277 (W 0.0194163) | - | 🔵 colmat 4.14× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.063858 ± 0.00025865 (W 0.000230877) | - | 0.113847 ± 0.0018109 (W 0.00302778) | - | 🔵 colmat 1.78× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.68858 ± 0.00483393 (W 0.00711651) | - | 5.89181 ± 0.00327793 (W 0.0120218) | - | 🔵 colmat 2.19× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.597032 ± 0.0007806 (W 0.00154937) | - | 0.831154 ± 0.000534478 (W 0.00452718) | - | 🔵 colmat 1.39× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.353489 ± 0.000965419 (W 0.00133842) | - | 0.694929 ± 0.00413091 (W 0.00375988) | - | 🔵 colmat 1.97× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.33296 ± 0.00480577 (W 0.0028678) | - | 3.3873 ± 0.0201506 (W 0.0077393) | - | 🔵 colmat 2.54× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.225024 ± 0.00294373 (W 0.00257883) | - | 0.413017 ± 0.00122619 (W 0.00347369) | - | 🔵 colmat 1.84× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.559433 ± 0.00409497 (W 0.00213166) | - | 1.36208 ± 0.00227863 (W 0.00608047) | - | 🔵 colmat 2.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 3.078 ± 0.0126909 (W 0.00537147) | - | 7.37737 ± 0.0419941 (W 0.0100019) | - | 🔵 colmat 2.40× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.071518 ± 0.0001861 (W 0.000933263) | - | 0.118436 ± 0.00186012 (W 0.00125993) | - | 🔵 colmat 1.66× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.17359 ± 0.00409179 (W 0.00216112) | - | 2.74493 ± 0.0127307 (W 0.00525539) | - | 🔵 colmat 2.34× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.134716 ± 0.000364797 (W 0.000605594) | - | 0.34157 ± 0.000775163 (W 0.00170766) | - | 🔵 colmat 2.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.206863 ± 0.00176548 (W 0.0015348) | - | 0.508484 ± 0.00144056 (W 0.00224271) | - | 🔵 colmat 2.46× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.821445 ± 0.00338631 (W 0.00312468) | - | 1.98223 ± 0.0252644 (W 0.00683557) | - | 🔵 colmat 2.41× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.237623 ± 0.0024157 (W 0.00170059) | - | 0.384498 ± 0.00417425 (W 0.00283532) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.581751 ± 0.0021609 (W 0.00234952) | - | 1.56092 ± 0.00992638 (W 0.00402836) | - | 🔵 colmat 2.68× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 3.03192 ± 0.00582121 (W 0.00458835) | - | 14.737 ± 1.51568 (W 0.0278502) | - | 🔵 colmat 4.86× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.076827 ± 0.000140358 (W 0.00188362) | - | 0.119777 ± 0.000665583 (W 0.00102851) | - | 🔵 colmat 1.56× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.30292 ± 0.00330472 (W 0.00363523) | - | 3.64305 ± 0.0394719 (W 0.00915762) | - | 🔵 colmat 2.80× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.152645 ± 0.000711049 (W 0.000438653) | - | 0.415827 ± 0.000380316 (W 0.00286905) | - | 🔵 colmat 2.72× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.220893 ± 0.000457639 (W 0.00166143) | - | 0.508475 ± 0.00316619 (W 0.00211644) | - | 🔵 colmat 2.30× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.882412 ± 0.00214306 (W 0.00177833) | - | 2.7545 ± 0.0533429 (W 0.00422552) | - | 🔵 colmat 3.12× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.196354 ± 0.0109567 (W 0.00228368) | 0.251372 ± 0.00104505 (W 0.000903205) | 0.286672 ± 0.00106059 (W 0.000977226) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qp3/n256/b1` | 0.824554 ± 0.00511677 (W 0.00210563) | 1.30825 ± 0.00166559 (W 0.00383878) | 1.60686 ± 0.00807527 (W 0.00304222) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 3.99984 ± 0.00282272 (W 0.00464875) | 4.92472 ± 0.00184159 (W 0.00723978) | 12.6879 ± 0.0534848 (W 0.0118379) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.042749 ± 0.000369338 (W 0.000118635) | 0.048668 ± 5e-05 (W 0.000638007) | 0.053598 ± 6.05833e-05 (W 7.48151e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.72547 ± 0.0202744 (W 0.00600035) | 3.20708 ± 0.00308002 (W 0.0055187) | 6.89466 ± 0.0271904 (W 0.0060792) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 0.344289 ± 0.0031914 (W 0.00258215) | 0.541273 ± 0.0017668 (W 0.00332778) | 0.572892 ± 0.002808 (W 0.0012579) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.33262 ± 0.0011809 (W 0.00192457) | 0.518324 ± 0.00120006 (W 0.00329704) | 0.527523 ± 0.00179275 (W 0.00201937) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 1.45576 ± 0.0096806 (W 0.00408876) | 1.98204 ± 0.00298122 (W 0.00470679) | 3.49348 ± 0.0108951 (W 0.00514502) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.96293 ± 0.00407678 (W 0.00291283) | - | 1.41726 ± 0.00561009 (W 0.00487914) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39261 ± 0.00316278 (W 0.00736473) | - | 1.83052 ± 0.00160513 (W 0.00602879) | - | 🔵 colmat 1.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 4.15154 ± 0.0129384 (W 0.00598674) | - | 7.78151 ± 0.024615 (W 0.0068408) | - | 🔵 colmat 1.87× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.66629 ± 0.00934453 (W 0.00751676) | - | 9.18615 ± 0.106966 (W 0.0116104) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 20.2106 ± 0.0242654 (W 0.0173011) | - | 43.5144 ± 0.119913 (W 0.0632664) | - | 🔵 colmat 2.15× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 25.8994 ± 0.0460491 (W 0.0337127) | - | 52.0151 ± 1.61821 (W 0.163034) | - | 🔵 colmat 2.01× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.249933 ± 0.000812002 (W 0.000751632) | - | 0.342389 ± 0.00167897 (W 0.00138286) | - | 🔵 colmat 1.37× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.370969 ± 0.00327802 (W 0.00159384) | - | 0.465665 ± 0.000512484 (W 0.00190093) | - | 🔵 colmat 1.26× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.71323 ± 0.0796605 (W 0.0120653) | - | 14.3614 ± 0.40786 (W 0.0216639) | - | 🔵 colmat 2.14× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 8.44232 ± 0.0473274 (W 0.0116192) | - | 15.8921 ± 0.0335288 (W 0.0207932) | - | 🔵 colmat 1.88× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.713847 ± 0.000487474 (W 0.00161332) | - | 1.08839 ± 0.00542077 (W 0.00367304) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.849744 ± 0.00298058 (W 0.00323444) | - | 1.23031 ± 0.00478188 (W 0.00304894) | - | 🔵 colmat 1.45× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.3086 ± 0.00412949 (W 0.00321628) | - | 2.10357 ± 0.00184212 (W 0.00644037) | - | 🔵 colmat 1.61× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.75346 ± 0.00281208 (W 0.00390745) | - | 2.52384 ± 0.00675474 (W 0.00612607) | - | 🔵 colmat 1.44× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.48043 ± 0.0231901 (W 0.00750971) | - | 11.4208 ± 0.0453225 (W 0.0167108) | - | 🔵 colmat 2.08× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 7.05225 ± 0.0201625 (W 0.00921854) | - | 13.0955 ± 0.0424752 (W 0.0233957) | - | 🔵 colmat 1.86× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.38514 ± 0.00348977 (W 0.00741961) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.41027 ± 0.0122469 (W 0.00609357) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 6.54161 ± 0.0408506 (W 0.0128597) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 6.62849 ± 0.0380518 (W 0.01531) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 49.3776 ± 0.537711 (W 0.0306939) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 49.5418 ± 0.451067 (W 0.0324363) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.351249 ± 0.00116423 (W 0.00128724) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.355739 ± 0.000190875 (W 0.00143633) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 10.1432 ± 0.653862 (W 0.0187491) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 10.2381 ± 0.535743 (W 0.0124841) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.812634 ± 0.00305285 (W 0.00233515) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.820934 ± 0.0011238 (W 0.00352462) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.73866 ± 0.00407914 (W 0.00336358) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.76511 ± 0.00527882 (W 0.00363655) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 8.83916 ± 0.051576 (W 0.0102758) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 8.72246 ± 0.0185737 (W 0.0113404) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.436406 ± 0.00210621 (W 0.00173227) | 0.825125 ± 0.00269531 (W 0.00270235) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.559163 ± 0.0010057 (W 0.00262302) | 0.727157 ± 0.00406404 (W 0.00280367) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.49347 ± 0.0119529 (W 0.00207918) | 3.83622 ± 0.0734108 (W 0.0105578) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.10584 ± 0.00492522 (W 0.00490843) | 2.94208 ± 0.00968521 (W 0.00430205) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.85929 ± 0.0518663 (W 0.00948461) | 18.1143 ± 0.582336 (W 0.0265273) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.4682 ± 0.0123483 (W 0.0100958) | 13.4889 ± 0.0501392 (W 0.022919) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.098927 ± 0.000194251 (W 0.000497457) | 0.249162 ± 0.000311994 (W 0.00106143) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.116987 ± 0.00127005 (W 0.00165862) | 0.210814 ± 0.000950709 (W 0.00105908) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.65321 ± 0.00651691 (W 0.0134902) | 20.8715 ± 0.0953431 (W 0.0796691) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 8.26585 ± 0.0391133 (W 0.0062725) | 11.5505 ± 0.0821569 (W 0.102788) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.911741 ± 0.00334271 (W 0.00306985) | 2.67928 ± 0.026228 (W 0.0394288) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.35036 ± 0.0117508 (W 0.00637916) | 1.67812 ± 0.0326234 (W 0.0162545) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.772705 ± 0.00574258 (W 0.00136031) | 1.58963 ± 0.0169167 (W 0.00812514) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 1.00979 ± 0.00360832 (W 0.00287255) | 1.26097 ± 0.0111879 (W 0.00630493) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.43948 ± 0.01524 (W 0.00582087) | 10.0611 ± 0.234956 (W 0.025122) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 4.17853 ± 0.00571093 (W 0.006665) | 5.70324 ± 0.006426 (W 0.0337448) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.402688 ± 0.00111561 (W 0.001681) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.36147 ± 0.0136215 (W 0.0024571) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 7.065 ± 0.00593737 (W 0.00900216) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.093807 ± 0.000246847 (W 0.000265612) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.51183 ± 0.00715353 (W 0.00528646) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.920211 ± 0.00602809 (W 0.00238581) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.741947 ± 0.0011443 (W 0.0016214) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.74244 ± 0.00304283 (W 0.00356068) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.368378 ± 0.00244021 (W 0.00138988) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.26863 ± 0.00157879 (W 0.0037356) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 6.65029 ± 0.0275372 (W 0.0115394) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.098527 ± 0.000551845 (W 7.08181e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.17239 ± 0.0128243 (W 0.00467868) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.375018 ± 0.00196829 (W 0.00125222) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.436116 ± 0.00240797 (W 0.00181426) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.02158 ± 0.00461035 (W 0.00586916) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.406687 ± 0.00238042 (W 0.00251081) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.4252 ± 0.004531 (W 0.00298641) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 7.18853 ± 0.00852779 (W 0.00602562) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.118346 ± 0.000515148 (W 0.000574457) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.29244 ± 0.00305371 (W 0.00661869) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.368209 ± 0.000949788 (W 0.0014242) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.470185 ± 0.00204302 (W 0.00188156) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.17739 ± 0.00379303 (W 0.004029) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.338489 ± 0.00107807 (W 0.00150309) | 9.04374 ± 0.0107607 (W 0.00565911) | - | 🔵 colmat 26.72× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.47581 ± 0.00714801 (W 0.00371464) | 72.7979 ± 2.00694 (W 0.0330264) | - | 🔵 colmat 49.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n512/b1` | 8.02441 ± 0.0346422 (W 0.00371546) | 580.727 ± 27.3512 (W 9.4453) | - | 🔵 colmat 72.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.089317 ± 0.000895861 (W 0.000507073) | 1.20708 ± 0.00188912 (W 0.00114809) | - | 🔵 colmat 13.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 5.41657 ± 0.0100106 (W 0.00861981) | 370.843 ± 6.70745 (W 0.739656) | - | 🔵 colmat 68.46× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.704947 ± 0.00235258 (W 0.00170513) | 26.7586 ± 0.186128 (W 0.168042) | - | 🔵 colmat 37.96× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.607171 ± 0.0022639 (W 0.00314769) | 22.0065 ± 0.0297305 (W 0.0846022) | - | 🔵 colmat 36.24× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.86391 ± 0.018035 (W 0.00664648) | 200.989 ± 0.575443 (W 0.390191) | - | 🔵 colmat 70.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.4859 ± 0.00708101 (W 0.00362049) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.91073 ± 0.0133037 (W 0.00574356) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.45716 ± 0.00778854 (W 0.00986903) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 8.97809 ± 0.186471 (W 0.0148154) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 41.3694 ± 0.605039 (W 0.0583906) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 46.8681 ± 0.219103 (W 0.100075) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.379799 ± 0.00280857 (W 0.00155118) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.493404 ± 0.00259993 (W 0.00192494) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 16.679 ± 0.0204606 (W 0.0118722) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 18.1882 ± 0.0318747 (W 0.0186206) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.47003 ± 0.00290304 (W 0.00241771) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.58638 ± 0.00246297 (W 0.00334162) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.3204 ± 0.00600658 (W 0.00844077) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.75603 ± 0.00321995 (W 0.00582925) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.4066 ± 0.0321949 (W 0.00819709) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.8949 ± 0.015317 (W 0.0261093) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.06672 ± 0.00641645 (W 0.015283) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.0874 ± 0.00723412 (W 0.00703079) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 15.7998 ± 0.0238495 (W 0.0177694) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 15.8992 ± 0.0462841 (W 0.0131327) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 101.919 ± 0.448037 (W 0.0626748) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 102.209 ± 0.317961 (W 0.139833) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.776886 ± 0.00343341 (W 0.00204527) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.788414 ± 0.00296633 (W 0.0028782) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 24.3472 ± 0.235741 (W 0.0384524) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 24.416 ± 0.523154 (W 0.0348823) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.77513 ± 0.00304985 (W 0.00351602) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.78253 ± 0.0274978 (W 0.00390372) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.86558 ± 0.0136268 (W 0.00297795) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.89156 ± 0.0077179 (W 0.0074285) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 19.8593 ± 0.144041 (W 0.0444872) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.8879 ± 0.0243546 (W 0.0202008) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.398728 ± 0.00100094 (W 0.00146687) | 0.567853 ± 0.00200013 (W 0.00270147) | 0.584762 ± 0.00152513 (W 0.00420861) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.546882 ± 0.00397503 (W 0.00204271) | 0.705348 ± 0.00280869 (W 0.0022812) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.40877 ± 0.00169252 (W 0.00321488) | 2.03717 ± 0.00864382 (W 0.00280255) | 2.80987 ± 0.00293531 (W 0.0058946) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-mkl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.0399 ± 0.00330334 (W 0.00320588) | 2.69856 ± 0.0146202 (W 0.00838905) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.81531 ± 0.0447287 (W 0.00974801) | 9.06166 ± 0.0279518 (W 0.00782442) | 17.5726 ± 0.126739 (W 0.0207079) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 10.2131 ± 0.0215379 (W 0.0106482) | 11.6138 ± 0.054117 (W 0.0152098) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.088837 ± 0.000164925 (W 0.000224533) | 0.188424 ± 0.000861181 (W 0.000580588) | 0.173155 ± 0.000682373 (W 0.00151799) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.110967 ± 0.000845596 (W 0.00141232) | 0.209704 ± 0.00130884 (W 0.00185743) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 6.24973 ± 0.007416 (W 0.0072907) | 7.67817 ± 0.0296774 (W 0.0113138) | 12.4983 ± 0.0386517 (W 0.0185228) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `qr/1024x256/b1 [api-inclusive]` | 8.01358 ± 0.0714769 (W 0.0152129) | 9.53526 ± 0.0733937 (W 0.0813092) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.888212 ± 0.00389679 (W 0.00276334) | 1.16932 ± 0.0103399 (W 0.000991653) | 1.51191 ± 0.00183271 (W 0.00372588) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.28151 ± 0.00476392 (W 0.00434561) | 1.59345 ± 0.00747147 (W 0.0233052) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.732747 ± 0.00191157 (W 0.00218385) | 0.95262 ± 0.000384527 (W 0.003087) | 1.19752 ± 0.00358377 (W 0.00278719) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.9768 ± 0.00392585 (W 0.00305229) | 1.21677 ± 0.00578679 (W 0.0111978) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 3.01202 ± 0.0231975 (W 0.00159919) | 3.80278 ± 0.00962404 (W 0.00815647) | 6.07445 ± 0.0122333 (W 0.00653188) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-mkl` |  |
| `qr/512x256/b1 [api-inclusive]` | 4.03262 ± 0.00921223 (W 0.00841039) | 4.8227 ± 0.0377074 (W 0.0432083) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.403438 ± 0.00134729 (W 0.00137998) | - | 0.824523 ± 0.00093867 (W 0.00295632) | - | 🔵 colmat 2.04× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.41823 ± 0.00099304 (W 0.00214584) | - | 4.54894 ± 0.0234807 (W 0.00743715) | - | 🔵 colmat 3.21× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n512/b1` | 7.19593 ± 0.0110706 (W 0.010035) | - | 24.6625 ± 0.0166106 (W 0.0317621) | - | 🔵 colmat 3.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.118016 ± 0.000466798 (W 0.000583335) | - | 0.186344 ± 0.000977002 (W 0.00170445) | - | 🔵 colmat 1.58× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.98147 ± 0.0153444 (W 0.00697756) | - | 16.786 ± 0.00721235 (W 0.0182654) | - | 🔵 colmat 2.81× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.09646 ± 0.001413 (W 0.00286303) | - | 2.66756 ± 0.00424901 (W 0.00499287) | - | 🔵 colmat 2.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.799534 ± 0.00307067 (W 0.00240003) | - | 1.6779 ± 0.00109021 (W 0.00383566) | - | 🔵 colmat 2.10× faster than `lapack-mkl` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.9405 ± 0.00277336 (W 0.00636866) | - | 8.65643 ± 0.0129956 (W 0.00870597) | - | 🔵 colmat 2.94× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.37185 ± 0.00143615 (W 0.00293352) | - | 0.772676 ± 0.00336036 (W 0.00237253) | - | 🔵 colmat 2.08× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.34986 ± 0.00976129 (W 0.00305819) | - | 3.7235 ± 0.0128339 (W 0.00644121) | - | 🔵 colmat 2.76× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/n512/b1` | 7.07613 ± 0.345914 (W 0.0159798) | - | 20.4287 ± 0.663387 (W 0.0159678) | - | 🔵 colmat 2.89× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.113537 ± 0.00043093 (W 0.000328756) | - | 0.180814 ± 0.000569035 (W 0.00128165) | - | 🔵 colmat 1.59× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 3.24036 ± 0.0510703 (W 0.00325413) | - | 9.00897 ± 0.0173798 (W 0.0182624) | - | 🔵 colmat 2.78× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.348349 ± 0.0008937 (W 0.000998295) | - | 1.12344 ± 0.0128976 (W 0.00340851) | - | 🔵 colmat 3.23× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.434446 ± 0.00116243 (W 0.00119366) | - | 1.16827 ± 0.00371221 (W 0.00297846) | - | 🔵 colmat 2.69× faster than `lapack-mkl` | `*` one row has no measurement here |
| `lq/512x256/b1` | 2.10504 ± 0.0069502 (W 0.00606673) | - | 5.44564 ± 0.0131767 (W 0.00843649) | - | 🔵 colmat 2.59× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.390698 ± 0.00234163 (W 0.00222948) | - | 0.897624 ± 0.00139602 (W 0.0020984) | - | 🔵 colmat 2.30× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.32736 ± 0.0133948 (W 0.00430471) | - | 5.72143 ± 0.0228783 (W 0.00675117) | - | 🔵 colmat 4.31× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/n512/b1` | 7.23497 ± 0.138134 (W 0.0124274) | - | 34.409 ± 1.1216 (W 0.37822) | - | 🔵 colmat 4.76× faster than `lapack-mkl` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.119226 ± 0.00127047 (W 0.00112054) | - | 0.181085 ± 0.000515704 (W 0.000914462) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 3.31126 ± 0.036122 (W 0.00692284) | - | 11.1642 ± 0.0284464 (W 0.0134174) | - | 🔵 colmat 3.37× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.373489 ± 0.00245592 (W 0.0015562) | - | 1.25664 ± 0.00265515 (W 0.00457717) | - | 🔵 colmat 3.36× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.447366 ± 0.000144222 (W 0.00184369) | - | 1.44974 ± 0.00585267 (W 0.0027537) | - | 🔵 colmat 3.24× faster than `lapack-mkl` | `*` one row has no measurement here |
| `rq/512x256/b1` | 2.12966 ± 0.0178472 (W 0.00564322) | - | 7.41518 ± 0.0702026 (W 0.00825003) | - | 🔵 colmat 3.48× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.330329 ± 0.00199816 (W 0.00100111) | 0.521773 ± 0.00463171 (W 0.00206919) | 1.08744 ± 0.00138434 (W 0.00192751) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 3.29× faster than `lapack-mkl` |  |
| `qp3/n256/b1` | 1.42593 ± 0.00863711 (W 0.00407368) | 2.71958 ± 0.00744324 (W 0.00862823) | 6.3619 ± 0.0126649 (W 0.00935708) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 4.46× faster than `lapack-mkl` |  |
| `qp3/n512/b1` | 7.80228 ± 0.0798866 (W 0.00828898) | 9.37382 ± 0.0390289 (W 0.00896588) | 36.9899 ± 0.144337 (W 0.0137137) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 4.74× faster than `lapack-mkl` |  |
| `qp3/n64/b1` | 0.084538 ± 0.00075816 (W 0.000530126) | 0.091927 ± 0.000551845 (W 0.000285344) | 0.132666 ± 0.000379868 (W 0.00012502) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 5.91169 ± 0.0417413 (W 0.00920919) | 6.84024 ± 0.0112374 (W 0.00361276) | 21.5828 ± 0.0287471 (W 0.0161952) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-mkl` |  |
| `qp3/1024x64/b1` | 0.668369 ± 0.00198719 (W 0.00256125) | 1.18822 ± 0.00257031 (W 0.00506765) | 2.01814 ± 0.0176964 (W 0.00265971) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-mkl` |  |
| `qp3/256x128/b1` | 0.568312 ± 0.0047776 (W 0.00246618) | 1.10918 ± 0.00303193 (W 0.00466496) | 2.01045 ± 0.00766433 (W 0.00271303) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 3.54× faster than `lapack-mkl` |  |
| `qp3/512x256/b1` | 2.74445 ± 0.00890314 (W 0.00524699) | 3.84619 ± 0.00544779 (W 0.00624981) | 11.52 ± 0.0155938 (W 0.00662437) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.47052 ± 0.00229523 (W 0.00449806) | - | 2.66975 ± 0.00247057 (W 0.00510674) | - | 🔵 colmat 1.82× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.89476 ± 0.00123126 (W 0.00340155) | - | 3.1299 ± 0.0080905 (W 0.00674475) | - | 🔵 colmat 1.65× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 7.01047 ± 0.0786097 (W 0.0135819) | - | 16.5924 ± 0.00765032 (W 0.0399498) | - | 🔵 colmat 2.37× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 8.64215 ± 0.0709517 (W 0.0149516) | - | 17.4254 ± 0.0125786 (W 0.018722) | - | 🔵 colmat 2.02× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 39.5616 ± 0.184031 (W 0.0967944) | - | 100.365 ± 1.9581 (W 0.111091) | - | 🔵 colmat 2.54× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 45.5648 ± 0.35595 (W 0.108932) | - | 102.585 ± 1.42726 (W 0.128541) | - | 🔵 colmat 2.25× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.378258 ± 0.00120884 (W 0.00120297) | - | 0.613851 ± 0.00286544 (W 0.00231337) | - | 🔵 colmat 1.62× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.495204 ± 0.000822979 (W 0.00176687) | - | 0.740037 ± 0.00142068 (W 0.00162251) | - | 🔵 colmat 1.49× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.7186 ± 0.0168163 (W 0.0161464) | - | 36.3842 ± 0.0413539 (W 0.0437691) | - | 🔵 colmat 2.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 16.2909 ± 0.035157 (W 0.019577) | - | 38.5788 ± 0.0868212 (W 0.0390228) | - | 🔵 colmat 2.37× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.39985 ± 0.0066632 (W 0.00503445) | - | 3.60376 ± 0.00878058 (W 0.00509123) | - | 🔵 colmat 2.57× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.51546 ± 0.00233917 (W 0.00498032) | - | 3.75892 ± 0.0113525 (W 0.00604988) | - | 🔵 colmat 2.48× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.29023 ± 0.00638788 (W 0.0041481) | - | 4.58571 ± 0.0123934 (W 0.00787656) | - | 🔵 colmat 2.00× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.71025 ± 0.00783689 (W 0.00303519) | - | 5.00663 ± 0.0200694 (W 0.00910685) | - | 🔵 colmat 1.85× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 10.4902 ± 0.0031808 (W 0.0215941) | - | 25.5292 ± 0.0380765 (W 0.0341026) | - | 🔵 colmat 2.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.0185 ± 0.00523105 (W 0.020542) | - | 27.8089 ± 0.0203486 (W 0.0438136) | - | 🔵 colmat 2.31× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.07812 ± 0.00801633 (W 0.00490316) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.09868 ± 0.0127039 (W 0.00308307) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 16.4919 ± 0.0421207 (W 0.00988181) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 16.6136 ± 0.129671 (W 0.0106878) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 107.688 ± 0.317344 (W 0.121086) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 106.59 ± 0.353013 (W 0.0704421) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.770997 ± 0.00151433 (W 0.00105975) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.784153 ± 0.00161584 (W 0.00419125) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 22.8343 ± 0.0511944 (W 0.0212818) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 22.8815 ± 0.0882145 (W 0.0377625) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.74824 ± 0.0103908 (W 0.005312) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.75785 ± 0.0093319 (W 0.00368714) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.89636 ± 0.00570459 (W 0.0707237) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.93238 ± 0.00670726 (W 0.0118165) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 19.3753 ± 0.103122 (W 0.0151327) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 19.5287 ± 0.049813 (W 0.0270356) | - | - | - | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-mkl/extern/upstream-faer --label evo2-ql-polar-mkl-j1933 --reps 5 --aa 3 --prime-ms 250 --threads 4 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T142129Z-evo2-ql-polar-mkl-j1933/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2964452.821 kHz, median 2969421.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 528 sample(s))  **WARNING: run0-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (4 sample(s) across 3 cell(s); recorded; run kept).**
</details>

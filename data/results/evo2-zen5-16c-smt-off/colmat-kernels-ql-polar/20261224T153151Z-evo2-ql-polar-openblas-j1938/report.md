# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T15:42:18.107937Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.90%, worst 258.96% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 42 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.29%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.193984 ± 0.002453 (W 0.000997161) | 0.626281 ± 0.00352734 (W 0.00226746) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.214433 ± 0.00128536 (W 0.00120718) | 0.500725 ± 0.00152363 (W 0.00205564) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.533934 ± 0.00188013 (W 0.00188123) | 2.43757 ± 0.00606335 (W 0.00894093) | - | 🔵 colmat 4.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.862544 ± 0.0037116 (W 0.00366674) | 1.40767 ± 0.057618 (W 0.0110234) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.22865 ± 0.000669762 (W 0.00522758) | 14.2533 ± 0.0399402 (W 0.0401336) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.25994 ± 0.0193098 (W 0.0170825) | 20.3116 ± 5.39982 (W 8.25083) | - | 🔵 colmat 6.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.046608 ± 0.00023918 (W 0.000213294) | 0.186514 ± 0.00308176 (W 0.00159446) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046338 ± 0.000250121 (W 0.000212378) | 0.148236 ± 0.00255555 (W 0.00126818) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.91596 ± 0.00476003 (W 0.00238634) | 12.6685 ± 0.0231307 (W 0.216297) | - | 🔵 colmat 6.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 2.83474 ± 0.000492687 (W 0.00741297) | 4.93962 ± 0.430063 (W 0.456385) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.428397 ± 0.00130512 (W 0.00203296) | 3.52099 ± 1.40003 (W 4.57171) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.612241 ± 0.00345231 (W 0.00273548) | 0.789596 ± 0.0196734 (W 0.0246748) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.304021 ± 0.000251536 (W 0.00181935) | 1.16227 ± 0.00219147 (W 0.0112998) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.430767 ± 0.00445135 (W 0.00211183) | 0.671059 ± 0.010692 (W 0.0107779) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.06212 ± 0.000545564 (W 0.00454555) | 5.94135 ± 0.0339413 (W 0.0398569) | - | 🔵 colmat 5.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.57896 ± 0.00291009 (W 0.00388699) | 2.40081 ± 0.0845803 (W 0.0359301) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.192194 ± 0.00191356 (W 0.00134932) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.530114 ± 0.000729475 (W 0.00120589) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 1.9893 ± 0.00307789 (W 0.00677167) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.048069 ± 0.000474655 (W 0.000550916) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 1.85885 ± 0.0249744 (W 0.00349714) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.424547 ± 0.0015811 (W 0.00242749) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.307121 ± 0.00108713 (W 0.00145475) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.03758 ± 0.00303464 (W 0.00191939) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.149515 ± 0.000355078 (W 0.000313554) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.470886 ± 0.00146783 (W 0.00213307) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.60615 ± 0.00323563 (W 0.00289714) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037349 ± 0.000317857 (W 7.28848e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.65884 ± 0.00280816 (W 0.00230132) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.119496 ± 0.00109966 (W 0.000470141) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.180404 ± 0.000783986 (W 0.00137092) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.500814 ± 0.00187131 (W 0.00192527) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.190424 ± 0.000751465 (W 0.00109375) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 0.554992 ± 0.00110369 (W 0.000815715) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 1.98273 ± 0.00419267 (W 0.00212475) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.064088 ± 0.000176163 (W 0.000211116) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.709068 ± 0.00109751 (W 0.00187444) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.115836 ± 4.41626e-05 (W 0.000361735) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.200893 ± 0.000195192 (W 0.00134826) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.589282 ± 0.0014877 (W 0.00145732) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.215813 ± 0.0020063 (W 0.000655961) | 8.37345 ± 0.0181786 (W 0.00464232) | - | 🔵 colmat 38.80× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 0.767487 ± 0.00208073 (W 0.00375148) | 65.2191 ± 0.115277 (W 0.0407238) | - | 🔵 colmat 84.98× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 2.98803 ± 0.0340682 (W 0.00570145) | 549.212 ± 15.0424 (W 7.72796) | - | 🔵 colmat 183.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.050989 ± 0.000405759 (W 0.00018599) | 1.12295 ± 0.000395108 (W 0.00258213) | - | 🔵 colmat 22.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.01952 ± 0.00736947 (W 0.00495076) | 375.269 ± 4.10779 (W 5.33401) | - | 🔵 colmat 185.82× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.378649 ± 0.000180411 (W 0.00139582) | 24.5465 ± 0.00511247 (W 0.048168) | - | 🔵 colmat 64.83× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.354367 ± 0.00157147 (W 0.00147373) | 20.4797 ± 0.0124531 (W 0.024416) | - | 🔵 colmat 57.79× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 1.22073 ± 0.0115341 (W 0.00440767) | 160.9 ± 2.36586 (W 0.831367) | - | 🔵 colmat 131.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.962391 ± 0.00658559 (W 0.00260096) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.39893 ± 0.00120104 (W 0.00578163) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.79103 ± 0.0149799 (W 0.0103328) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.32629 ± 0.0161853 (W 0.0112299) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 18.3874 ± 0.0374733 (W 0.0307844) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 23.7753 ± 0.0337926 (W 0.0371359) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.252013 ± 0.000669236 (W 0.00113231) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.373698 ± 0.000944615 (W 0.00115561) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 6.77681 ± 0.0865427 (W 0.00824163) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 8.4789 ± 0.368097 (W 0.008234) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.708778 ± 0.00216723 (W 0.00287286) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.842564 ± 0.000865871 (W 0.00269323) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.30569 ± 0.00173889 (W 0.00198314) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.73712 ± 0.00292996 (W 0.00503977) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 5.19555 ± 0.0191176 (W 0.00789729) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.71512 ± 0.0721927 (W 0.00890442) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.33429 ± 0.00782331 (W 0.00256588) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.37212 ± 0.00497454 (W 0.00372418) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.38147 ± 0.0314125 (W 0.00850861) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.46093 ± 0.0168246 (W 0.00889228) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 35.3608 ± 0.0469316 (W 0.142716) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 33.9489 ± 0.155838 (W 0.0467204) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.356909 ± 0.000758441 (W 0.00127673) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.360089 ± 0.000571781 (W 0.00134703) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 9.26386 ± 0.150837 (W 0.0164628) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.46189 ± 0.114267 (W 0.0107597) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.812715 ± 0.0139082 (W 0.00186308) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.803225 ± 0.00146152 (W 0.00355953) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.68222 ± 0.00425146 (W 0.00577642) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.71533 ± 0.00879276 (W 0.00444702) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 7.06818 ± 0.17339 (W 0.0188435) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 6.90014 ± 0.0159609 (W 0.0100126) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.157355 ± 0.000305631 (W 0.000580887) | 0.427157 ± 0.00703367 (W 0.00230186) | 0.487605 ± 0.00574461 (W 0.00262737) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 3.10× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.199703 ± 0.000568706 (W 0.00114734) | 0.490455 ± 0.00616955 (W 0.00249264) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.484915 ± 0.00311597 (W 0.00215656) | 1.26875 ± 0.0116242 (W 0.00577104) | 1.90559 ± 0.00729248 (W 0.00550354) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 3.93× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 0.801305 ± 0.00191518 (W 0.00326758) | 1.3321 ± 0.0126798 (W 0.0046672) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.76951 ± 0.00371274 (W 0.00307013) | 4.13545 ± 0.0179536 (W 0.0132461) | 12.4435 ± 0.0753116 (W 0.0216188) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 7.03× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 3.02408 ± 0.0181583 (W 0.0115889) | 4.29869 ± 0.177282 (W 0.0231593) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.038209 ± 5.56776e-05 (W 8.78533e-05) | 0.142126 ± 0.00187351 (W 0.000960479) | 0.078178 ± 0.00101712 (W 0.000374182) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.042319 ± 0.000680397 (W 0.000153819) | 0.146236 ± 0.00125667 (W 0.00153922) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.76474 ± 0.00258194 (W 0.00559359) | 3.75547 ± 0.0218016 (W 0.020314) | 6.18414 ± 0.250047 (W 0.00768516) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 2.63418 ± 0.00393669 (W 0.00608549) | 3.87229 ± 0.0508031 (W 0.342533) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 0.355659 ± 0.000525769 (W 0.00175026) | 0.675759 ± 0.00931897 (W 0.00398714) | 0.942841 ± 0.00632273 (W 0.00361271) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.548233 ± 0.000937481 (W 0.00271804) | 0.709869 ± 0.0201509 (W 0.0222538) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.278021 ± 0.00110056 (W 0.000809703) | 0.597082 ± 0.00693465 (W 0.00196404) | 0.967791 ± 0.00435329 (W 0.00341817) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.402788 ± 0.000952943 (W 0.00225514) | 0.630471 ± 0.00472592 (W 0.0108968) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 0.96752 ± 0.00209852 (W 0.00186711) | 1.97299 ± 0.010074 (W 0.0082768) | 4.07378 ± 0.174922 (W 0.0106898) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 4.21× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 1.46011 ± 0.00626979 (W 0.00281511) | 2.18827 ± 0.179109 (W 0.109627) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.189465 ± 0.000315468 (W 0.00122242) | - | 0.487525 ± 0.00136793 (W 0.00145073) | - | 🔵 colmat 2.57× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.556033 ± 0.000119304 (W 0.00240982) | - | 1.65674 ± 0.00730248 (W 0.00448797) | - | 🔵 colmat 2.98× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 1.98504 ± 0.00379121 (W 0.0013364) | - | 9.3515 ± 0.494221 (W 0.0168005) | - | 🔵 colmat 4.71× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.064258 ± 0.000165025 (W 0.000241557) | - | 0.066378 ± 0.000718076 (W 0.000130958) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.35584 ± 0.00814144 (W 0.00401941) | - | 7.42791 ± 0.181582 (W 0.0128661) | - | 🔵 colmat 3.15× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.55812 ± 0.00108488 (W 0.00245467) | - | 1.2084 ± 0.00386361 (W 0.00374019) | - | 🔵 colmat 2.17× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.330719 ± 0.000574726 (W 0.00172883) | - | 1.10239 ± 0.0063958 (W 0.00302335) | - | 🔵 colmat 3.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.20096 ± 0.0110667 (W 0.00207903) | - | 3.91182 ± 0.0340399 (W 0.00796386) | - | 🔵 colmat 3.26× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.234253 ± 0.00226987 (W 0.00155468) | - | 0.598291 ± 0.00510938 (W 0.00232757) | - | 🔵 colmat 2.55× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.517444 ± 0.00271544 (W 0.00244098) | - | 2.29781 ± 0.00828405 (W 0.00758131) | - | 🔵 colmat 4.44× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.05673 ± 0.0103347 (W 0.0045466) | - | 15.1857 ± 0.051032 (W 0.0466865) | - | 🔵 colmat 7.38× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.077428 ± 0.000266158 (W 0.000643483) | - | 0.076867 ± 0.000766366 (W 9.71921e-05) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.732688 ± 0.00429325 (W 0.00235104) | - | 4.94315 ± 0.34749 (W 0.00442859) | - | 🔵 colmat 6.75× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/1024x64/b1` | 0.103987 ± 0.000265293 (W 0.000508901) | - | 0.706928 ± 0.0032522 (W 0.00317525) | - | 🔵 colmat 6.80× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.179194 ± 0.000869701 (W 0.000907389) | - | 0.952426 ± 0.0110024 (W 0.00113457) | - | 🔵 colmat 5.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.559983 ± 0.00349763 (W 0.00357363) | - | 3.71994 ± 0.0776209 (W 0.00920785) | - | 🔵 colmat 6.64× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.243933 ± 0.00169356 (W 0.00249077) | - | 0.597562 ± 0.00364405 (W 0.00199284) | - | 🔵 colmat 2.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.537023 ± 0.00157876 (W 0.00165952) | - | 2.27135 ± 0.0140612 (W 0.00254149) | - | 🔵 colmat 4.23× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 2.06581 ± 0.00441571 (W 0.012605) | - | 17.6829 ± 0.022943 (W 0.0177701) | - | 🔵 colmat 8.56× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.080008 ± 0.000341174 (W 0.000774601) | - | 0.075378 ± 0.000132842 (W 9.87031e-05) | - | 🔴 colmat 1.06× slower than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.814525 ± 0.0029979 (W 0.00281638) | - | 4.96925 ± 0.0544043 (W 0.0102516) | - | 🔵 colmat 6.10× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.116117 ± 0.000621072 (W 0.000787416) | - | 0.692485 ± 0.00626958 (W 0.00233078) | - | 🔵 colmat 5.96× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.189444 ± 0.00169014 (W 0.00118046) | - | 0.898552 ± 0.00417333 (W 0.00303998) | - | 🔵 colmat 4.74× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.585471 ± 0.0010088 (W 0.00191472) | - | 3.50774 ± 0.0648157 (W 0.00667716) | - | 🔵 colmat 5.99× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.205193 ± 0.000331829 (W 0.00135092) | 0.258392 ± 0.00118837 (W 0.000611102) | 0.313451 ± 0.0010884 (W 0.00178686) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 0.757986 ± 0.00110469 (W 0.00236549) | 1.25804 ± 0.0120412 (W 0.00428866) | 1.54786 ± 0.0089174 (W 0.00503024) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 2.88896 ± 0.0163064 (W 0.00490052) | 3.55717 ± 0.0227798 (W 0.0116221) | 10.8554 ± 0.0953592 (W 0.017188) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 3.76× faster than `lapack-openblas` |  |
| `qp3/n64/b1` | 0.043759 ± 0.000256509 (W 0.000156398) | 0.054448 ± 6.65833e-05 (W 0.000435386) | 0.052468 ± 0.000293207 (W 0.000104596) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 1.93732 ± 0.00958989 (W 0.00522931) | 2.35633 ± 0.00235928 (W 0.012107) | 6.788 ± 0.00922635 (W 0.00826493) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 3.50× faster than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 0.33068 ± 0.00305496 (W 0.00146241) | 0.522212 ± 0.000939724 (W 0.0018891) | 0.737174 ± 0.000230099 (W 0.00172353) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.337849 ± 0.00464473 (W 0.00156805) | 0.516614 ± 0.000615371 (W 0.00172931) | 0.65541 ± 0.00331871 (W 0.00160291) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `qp3/512x256/b1` | 1.15457 ± 0.0143877 (W 0.00327602) | 1.64701 ± 0.00611275 (W 0.0046657) | 3.39 ± 0.0221014 (W 0.00787768) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 0.9601 ± 0.00185601 (W 0.00248818) | - | 1.59025 ± 0.00464144 (W 0.0040753) | - | 🔵 colmat 1.66× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.38676 ± 0.00511979 (W 0.00245956) | - | 2.04455 ± 0.00319527 (W 0.00429338) | - | 🔵 colmat 1.47× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 3.72832 ± 0.00057004 (W 0.0061923) | - | 8.38457 ± 0.0528918 (W 0.00874127) | - | 🔵 colmat 2.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 5.24275 ± 0.00441064 (W 0.00806519) | - | 9.90599 ± 0.0146772 (W 0.0138934) | - | 🔵 colmat 1.89× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 16.3382 ± 0.106504 (W 0.0332941) | - | 64.642 ± 0.506596 (W 0.517032) | - | 🔵 colmat 3.96× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 21.7889 ± 0.0817116 (W 0.0241755) | - | 70.1102 ± 0.351466 (W 0.324533) | - | 🔵 colmat 3.22× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.253122 ± 0.00167477 (W 0.000930946) | - | 0.32506 ± 0.000325935 (W 0.00114069) | - | 🔵 colmat 1.28× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.370629 ± 0.00151527 (W 0.00108146) | - | 0.450556 ± 0.00180118 (W 0.00174477) | - | 🔵 colmat 1.22× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 5.76942 ± 0.0385093 (W 0.007924) | - | 17.6874 ± 0.022018 (W 0.0100835) | - | 🔵 colmat 3.07× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 7.32558 ± 0.02113 (W 0.00860699) | - | 19.3728 ± 0.0553685 (W 0.0200773) | - | 🔵 colmat 2.64× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.65621 ± 0.00238165 (W 0.00193054) | - | 1.90585 ± 0.0145588 (W 0.00343764) | - | 🔵 colmat 2.90× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 0.785706 ± 0.00188509 (W 0.00120614) | - | 2.03992 ± 0.00314414 (W 0.00516019) | - | 🔵 colmat 2.60× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.28131 ± 0.00597938 (W 0.00338772) | - | 2.89975 ± 0.00946721 (W 0.00311669) | - | 🔵 colmat 2.26× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 1.72313 ± 0.00302002 (W 0.00287384) | - | 3.33901 ± 0.00824436 (W 0.00639814) | - | 🔵 colmat 1.94× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 4.82136 ± 0.0027447 (W 0.00980716) | - | 13.5417 ± 0.021063 (W 0.0126206) | - | 🔵 colmat 2.81× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 6.36686 ± 0.0221361 (W 0.00659938) | - | 15.2595 ± 0.471912 (W 0.0141315) | - | 🔵 colmat 2.40× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 1.33679 ± 0.00895519 (W 0.00303473) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 1.37341 ± 0.00486006 (W 0.00442111) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 5.50437 ± 0.0118047 (W 0.0176926) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 5.65273 ± 0.066356 (W 0.00756804) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 38.1159 ± 1.6039 (W 0.0444227) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=well]` | 38.3157 ± 0.177424 (W 0.0387695) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.355339 ± 0.000178366 (W 0.00157379) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.362679 ± 0.00227377 (W 0.00154739) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 8.4784 ± 0.051675 (W 0.0204764) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 8.43844 ± 0.5317 (W 0.0109859) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 0.778917 ± 0.00241473 (W 0.0012274) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 0.778786 ± 0.00451198 (W 0.00271063) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 1.68343 ± 0.00207022 (W 0.00295184) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 1.71805 ± 0.0119681 (W 0.00732381) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 7.65658 ± 0.590729 (W 0.0105806) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 7.60499 ± 0.0458286 (W 0.0164252) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.372058 ± 0.00196522 (W 0.00187939) | 0.893463 ± 0.00660035 (W 0.00382887) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.508674 ± 0.00157819 (W 0.0021301) | 0.800325 ± 0.0025706 (W 0.00237638) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.1805 ± 0.00670272 (W 0.00428602) | 3.87251 ± 0.0242173 (W 0.0138197) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.83363 ± 0.00345228 (W 0.00505229) | 2.57796 ± 0.347914 (W 0.154927) | - | 🔵 colmat 1.41× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 5.07325 ± 0.0897603 (W 0.00720346) | 16.8246 ± 3.33005 (W 0.143505) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.18426 ± 0.0817635 (W 0.0142589) | 18.746 ± 8.41048 (W 5.54292) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.092337 ± 0.000489524 (W 0.000323466) | 0.271042 ± 0.00409176 (W 0.0038949) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.114296 ± 0.00130512 (W 0.00133341) | 0.239653 ± 0.00403789 (W 0.00185701) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.80319 ± 0.00566165 (W 0.0100119) | 20.5423 ± 0.0916218 (W 0.173131) | - | 🔵 colmat 4.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.40353 ± 0.023273 (W 0.00949998) | 12.8186 ± 3.51914 (W 6.96075) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.762096 ± 0.000626033 (W 0.00306085) | 2.6623 ± 0.0594146 (W 0.0627287) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.20038 ± 0.00846911 (W 0.00466195) | 1.32833 ± 0.0231796 (W 0.0254035) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.619261 ± 0.0019955 (W 0.00150039) | 1.65247 ± 0.00785446 (W 0.00840566) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.876163 ± 0.00286665 (W 0.00286055) | 1.10462 ± 0.00692814 (W 0.0198257) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.52404 ± 0.0648139 (W 0.00337405) | 9.63328 ± 0.0286543 (W 0.0560063) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 3.3893 ± 0.00993242 (W 0.00847508) | 4.91597 ± 0.0452223 (W 0.386354) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.366349 ± 0.00110528 (W 0.00134765) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.13051 ± 0.00600556 (W 0.00451321) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.21016 ± 0.228899 (W 0.0109883) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.097707 ± 0.00134671 (W 0.000445904) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.38796 ± 0.122778 (W 0.0112301) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 0.791796 ± 0.00293991 (W 0.00226054) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.595421 ± 0.00117053 (W 0.0018657) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.26969 ± 0.0100804 (W 0.0048189) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.32681 ± 0.00101928 (W 0.0014884) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.057 ± 0.00477658 (W 0.00250122) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.88965 ± 0.0116047 (W 0.00770653) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.099217 ± 0.00102702 (W 9.53111e-05) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.71616 ± 0.0013118 (W 0.00223335) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.268762 ± 0.00199759 (W 0.0011009) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.381248 ± 0.000670709 (W 0.00167318) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.12439 ± 0.00263797 (W 0.0019408) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.379669 ± 0.0011373 (W 0.00127996) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.2705 ± 0.00156464 (W 0.00367167) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.71212 ± 0.0107339 (W 0.00988278) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.119716 ± 0.000468167 (W 0.000613788) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.79281 ± 0.00158656 (W 0.00267861) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.253352 ± 0.00111301 (W 0.00156502) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.438297 ± 0.000631831 (W 0.00151646) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.3543 ± 0.00107858 (W 0.00267098) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.32652 ± 0.00413855 (W 0.00192121) | 9.09177 ± 0.0162365 (W 0.00524271) | - | 🔵 colmat 27.84× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.21107 ± 0.00510795 (W 0.00314131) | 70.9117 ± 0.628093 (W 3.89044) | - | 🔵 colmat 58.55× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 5.18181 ± 0.0184602 (W 0.005677) | 546.099 ± 22.3434 (W 9.313) | - | 🔵 colmat 105.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.093597 ± 0.00028931 (W 0.000665132) | 1.21446 ± 0.00186039 (W 0.00407559) | - | 🔵 colmat 12.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.9372 ± 0.00714326 (W 0.00560342) | 370.832 ± 0.129685 (W 5.32025) | - | 🔵 colmat 94.19× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/1024x64/b1` | 0.619881 ± 0.00383789 (W 0.00182686) | 26.6776 ± 0.179279 (W 0.209509) | - | 🔵 colmat 43.04× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.538904 ± 0.00241529 (W 0.00262091) | 22.1272 ± 0.0249114 (W 0.0957831) | - | 🔵 colmat 41.06× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/512x256/b1` | 2.05417 ± 0.0077539 (W 0.00374324) | 200.422 ± 10.8742 (W 2.18966) | - | 🔵 colmat 97.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.39302 ± 0.0060165 (W 0.00449943) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.81124 ± 0.00539942 (W 0.00472606) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 6.13127 ± 0.103618 (W 0.00839766) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.78777 ± 0.158498 (W 0.00879037) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 30.7153 ± 0.218928 (W 0.120342) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 35.8329 ± 1.19946 (W 0.459203) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n64/b1 [cond=ill]` | 0.380838 ± 0.00198117 (W 0.00141428) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.488665 ± 0.000466987 (W 0.00161614) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.0647 ± 0.0387687 (W 0.0195433) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 14.6043 ± 0.0522892 (W 0.020483) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.27163 ± 0.00218381 (W 0.00344294) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.39108 ± 0.0315097 (W 0.00366256) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.08069 ± 0.0222826 (W 0.00473748) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.49919 ± 0.015026 (W 0.00307626) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 9.22332 ± 0.442948 (W 0.0233039) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 10.7575 ± 0.456682 (W 0.0289052) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.69867 ± 0.0140763 (W 0.00650883) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.73894 ± 0.00329025 (W 0.00577716) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 12.6001 ± 0.519765 (W 0.0108157) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n256/b1 [cond=well]` | 11.712 ± 0.0971622 (W 0.0138213) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 65.3344 ± 0.683022 (W 0.0954374) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 66.5888 ± 0.352305 (W 0.257357) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.753487 ± 0.00266536 (W 0.00184503) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.760456 ± 0.00302503 (W 0.00248503) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 19.5499 ± 0.790183 (W 0.0308754) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.3124 ± 1.84207 (W 0.606407) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.64563 ± 0.00597014 (W 0.00423119) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.63847 ± 0.0037523 (W 0.00334772) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.36768 ± 0.00398539 (W 0.00482174) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.39619 ± 0.00848229 (W 0.00574359) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 15.138 ± 1.23079 (W 0.026481) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.0632 ± 0.047491 (W 0.0208615) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.34134 ± 0.00171587 (W 0.00157409) | 0.659389 ± 0.00967992 (W 0.00230789) | 0.811586 ± 0.00247868 (W 0.00372828) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.494314 ± 0.00460857 (W 0.00172008) | 0.788055 ± 0.00755444 (W 0.00300235) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.10911 ± 0.00255807 (W 0.0044071) | 2.18259 ± 0.0113429 (W 0.0114977) | 3.87399 ± 0.00480117 (W 0.0121924) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.49× faster than `lapack-openblas` |  |
| `qr/n256/b1 [api-inclusive]` | 1.7774 ± 0.00499829 (W 0.00536701) | 2.28594 ± 0.214722 (W 0.0157522) | - | 🔵 colmat 1.29× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.47127 ± 0.00844396 (W 0.00702062) | 8.19163 ± 0.0444013 (W 0.0848973) | 17.4852 ± 0.186784 (W 0.0200722) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-openblas` |  |
| `qr/n512/b1 [api-inclusive]` | 6.90459 ± 0.0360111 (W 0.0150739) | 9.68685 ± 14.4078 (W 7.4787) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.086308 ± 0.001046 (W 0.000249257) | 0.214684 ± 0.00394138 (W 0.00127009) | 0.161605 ± 0.000604429 (W 0.000640983) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.110897 ± 0.0022203 (W 0.00124074) | 0.239092 ± 0.00263867 (W 0.00175735) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.33765 ± 0.0142501 (W 0.00420176) | 7.55008 ± 0.0739519 (W 0.0520717) | 8.45122 ± 0.0512816 (W 0.0155906) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` |  |
| `qr/1024x256/b1 [api-inclusive]` | 6.13384 ± 0.019335 (W 0.0150022) | 9.7 ± 1.05218 (W 3.4669) | - | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.731268 ± 0.0103578 (W 0.00234429) | 1.20902 ± 0.00643199 (W 0.0084365) | 1.0273 ± 0.00514051 (W 0.00268815) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.12922 ± 0.00506833 (W 0.00558535) | 1.27258 ± 0.0103015 (W 0.0802462) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.597631 ± 0.001678 (W 0.00241651) | 1.02939 ± 0.00243685 (W 0.0056345) | 1.15192 ± 0.00840337 (W 0.00452783) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.841864 ± 0.00417928 (W 0.00312916) | 1.08978 ± 0.0476832 (W 0.0710194) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 2.21335 ± 0.0214686 (W 0.00153929) | 3.83707 ± 0.0104516 (W 0.0343412) | 5.39846 ± 0.0273153 (W 0.0175768) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 3.24534 ± 0.0165624 (W 0.00770497) | 3.95091 ± 0.0171271 (W 0.172045) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.375659 ± 0.00152868 (W 0.00179065) | - | 0.833115 ± 0.00246113 (W 0.00272812) | - | 🔵 colmat 2.22× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.27438 ± 0.00457476 (W 0.00207263) | - | 3.43366 ± 0.0148855 (W 0.00866388) | - | 🔵 colmat 2.69× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 4.71006 ± 0.0103594 (W 0.00738923) | - | 15.2612 ± 1.06302 (W 0.0166418) | - | 🔵 colmat 3.24× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n64/b1` | 0.119767 ± 0.000433059 (W 0.000296953) | - | 0.147585 ± 0.000353328 (W 0.000185306) | - | 🔵 colmat 1.23× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 5.17546 ± 0.0184658 (W 0.0122068) | - | 7.12121 ± 0.0593273 (W 0.0079846) | - | 🔵 colmat 1.38× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.09338 ± 0.00878914 (W 0.00192292) | - | 0.682889 ± 0.00240411 (W 0.0022793) | - | 🔴 colmat 1.60× slower than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.721299 ± 0.00111818 (W 0.00173484) | - | 0.942241 ± 0.00532326 (W 0.00112111) | - | 🔵 colmat 1.31× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.6079 ± 0.0166241 (W 0.00447877) | - | 4.64265 ± 0.0535619 (W 0.00675226) | - | 🔵 colmat 1.78× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.3351 ± 0.00217194 (W 0.00273555) | - | 1.82561 ± 0.0103711 (W 0.00667739) | - | 🔵 colmat 5.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.11329 ± 0.00491261 (W 0.00294687) | - | 8.14791 ± 0.0994005 (W 0.0147328) | - | 🔵 colmat 7.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.55174 ± 0.10937 (W 0.00826278) | - | 32.9506 ± 0.596829 (W 0.0533173) | - | 🔵 colmat 7.24× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.114216 ± 0.000711857 (W 0.00058785) | - | 0.163515 ± 0.00269585 (W 0.00111521) | - | 🔵 colmat 1.43× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.84439 ± 0.0249819 (W 0.0106623) | - | 11.1545 ± 0.131828 (W 0.0281718) | - | 🔵 colmat 6.05× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.233533 ± 0.00166154 (W 0.00107586) | - | 1.015 ± 0.00744067 (W 0.00618812) | - | 🔵 colmat 4.35× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.371559 ± 0.00204171 (W 0.00214162) | - | 2.42366 ± 0.00742657 (W 0.00600482) | - | 🔵 colmat 6.52× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.20209 ± 0.00888169 (W 0.00332824) | - | 9.0817 ± 0.149909 (W 0.0189277) | - | 🔵 colmat 7.55× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.357819 ± 0.00111921 (W 0.00183512) | - | 1.76917 ± 0.0131898 (W 0.0047098) | - | 🔵 colmat 4.94× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 1.1207 ± 0.00492178 (W 0.002295) | - | 8.01837 ± 0.0446462 (W 0.0118471) | - | 🔵 colmat 7.15× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 4.35475 ± 0.114142 (W 0.00779675) | - | 34.3393 ± 0.933202 (W 0.0547839) | - | 🔵 colmat 7.89× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.121166 ± 0.000305014 (W 0.000635492) | - | 0.157765 ± 0.000740538 (W 0.00101172) | - | 🔵 colmat 1.30× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.94214 ± 0.0454984 (W 0.00517711) | - | 11.0259 ± 0.0736562 (W 0.0154533) | - | 🔵 colmat 5.68× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.250303 ± 0.000132138 (W 0.00116534) | - | 1.01745 ± 0.00480559 (W 0.00448971) | - | 🔵 colmat 4.06× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.376888 ± 4.58258e-05 (W 0.000874614) | - | 2.35544 ± 0.0162571 (W 0.00615141) | - | 🔵 colmat 6.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.25443 ± 0.0106353 (W 0.00068342) | - | 9.86185 ± 0.0245666 (W 0.0179753) | - | 🔵 colmat 7.86× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.31701 ± 0.00664062 (W 0.000931593) | 0.528993 ± 0.00130324 (W 0.00292948) | 0.552293 ± 0.00145105 (W 0.00168769) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 1.15989 ± 0.00346477 (W 0.00273202) | 2.67782 ± 0.0420152 (W 0.0115714) | 2.3887 ± 0.0144894 (W 0.00503122) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 5.06523 ± 0.0350914 (W 0.00851388) | 6.94497 ± 0.192165 (W 0.0104113) | 9.44954 ± 0.0292569 (W 0.00947511) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` |  |
| `qp3/n64/b1` | 0.085897 ± 0.000855648 (W 0.000292233) | 0.097527 ± 0.00128485 (W 0.000576287) | 0.110007 ± 0.00125395 (W 0.000127257) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 3.79467 ± 0.00684691 (W 0.0057018) | 5.02843 ± 0.0189494 (W 0.0187204) | 4.55167 ± 0.0328836 (W 0.00664397) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 0.568212 ± 0.00140125 (W 0.00221119) | 1.18028 ± 0.00221536 (W 0.00209022) | 0.539184 ± 0.0019864 (W 0.00199027) | 🔵 colmat 2.08× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.508544 ± 0.0033252 (W 0.00194328) | 1.11669 ± 0.00216562 (W 0.00378132) | 0.643841 ± 0.00311387 (W 0.00138273) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `qp3/512x256/b1` | 1.98836 ± 0.00871423 (W 0.00293635) | 3.32129 ± 0.00968362 (W 0.638333) | 3.0596 ± 0.0179298 (W 0.00256028) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.37836 ± 0.00504199 (W 0.00392174) | - | 3.04948 ± 0.00172244 (W 0.00542303) | - | 🔵 colmat 2.21× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.80731 ± 0.00452969 (W 0.00379457) | - | 3.53703 ± 0.00475644 (W 0.00779968) | - | 🔵 colmat 1.96× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.8512 ± 0.00489796 (W 0.00591295) | - | 14.9548 ± 0.124089 (W 0.0221816) | - | 🔵 colmat 2.56× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.33438 ± 0.0049663 (W 0.00842522) | - | 16.5266 ± 0.316829 (W 0.0649242) | - | 🔵 colmat 2.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 27.9333 ± 0.04285 (W 0.0676867) | - | 73.6138 ± 1.45355 (W 0.0982771) | - | 🔵 colmat 2.64× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 33.2095 ± 0.137582 (W 0.0212477) | - | 79.4499 ± 0.796484 (W 0.099297) | - | 🔵 colmat 2.39× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.376988 ± 0.00042548 (W 0.00154595) | - | 0.575042 ± 0.00293051 (W 0.00172685) | - | 🔵 colmat 1.53× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.493034 ± 0.00507814 (W 0.00189966) | - | 0.720267 ± 0.00122503 (W 0.000901195) | - | 🔵 colmat 1.46× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 11.1616 ± 0.016044 (W 0.0248554) | - | 29.7607 ± 0.4948 (W 0.317794) | - | 🔵 colmat 2.67× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 12.6749 ± 0.00702617 (W 0.0138356) | - | 29.455 ± 0.35971 (W 0.0147679) | - | 🔵 colmat 2.32× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.20177 ± 0.00288537 (W 0.00281448) | - | 2.76398 ± 0.0211326 (W 0.00510255) | - | 🔵 colmat 2.30× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.31395 ± 0.00379713 (W 0.00313675) | - | 2.89686 ± 0.0303479 (W 0.00497004) | - | 🔵 colmat 2.20× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 2.04177 ± 0.0036716 (W 0.00455398) | - | 4.59544 ± 0.0158147 (W 0.00575238) | - | 🔵 colmat 2.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.45656 ± 0.00379623 (W 0.00475603) | - | 5.08678 ± 0.00439742 (W 0.00798715) | - | 🔵 colmat 2.07× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 8.33304 ± 0.0627708 (W 0.0304759) | - | 22.0547 ± 0.0878663 (W 0.0147171) | - | 🔵 colmat 2.65× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 9.87044 ± 0.0201115 (W 0.0210189) | - | 23.2275 ± 0.11397 (W 0.0212978) | - | 🔵 colmat 2.35× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.69485 ± 0.00670403 (W 0.00434647) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.72205 ± 0.00300683 (W 0.00610131) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 12.3344 ± 0.0689964 (W 0.00951859) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 12.3305 ± 0.16627 (W 0.0149229) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 69.2209 ± 0.203508 (W 0.0667232) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 69.957 ± 0.273837 (W 0.0591303) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.742587 ± 0.000995108 (W 0.00176051) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.753936 ± 0.00287295 (W 0.00243992) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 16.9995 ± 1.22434 (W 0.0200117) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 17.0453 ± 4.38376 (W 0.0489843) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.56707 ± 0.0107353 (W 0.00319078) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.5802 ± 0.0108683 (W 0.00424981) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 3.40814 ± 0.0212831 (W 0.00553163) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 3.42881 ± 0.0281323 (W 0.00625275) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 15.1572 ± 0.230572 (W 0.0146891) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 15.8216 ± 0.678053 (W 0.0213782) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/upstream-faer --label evo2-ql-polar-openblas-j1938 --reps 5 --aa 3 --prime-ms 250 --threads 8 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T153151Z-evo2-ql-polar-openblas-j1938/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2955649.382 kHz, median 2970357.5 kHz; max 49 °C; observer `8-15`; min_freq_khz 2850000 (6 cell(s), 537 sample(s))  **WARNING: run0-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (16 sample(s) across 6 cell(s); recorded; run kept).**
</details>

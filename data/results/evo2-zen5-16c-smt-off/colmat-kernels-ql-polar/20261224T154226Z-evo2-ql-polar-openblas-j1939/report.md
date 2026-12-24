# `colmat-kernels-ql-polar` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-24T15:56:37.771822Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.54%, worst 2324.74% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 101 of 528 engine cells exceed 5% and carry `!`; median within-process relative SD 0.49%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.258603 ± 0.00248763 (W 0.00300894) | 1.10171 ± 0.0124868 (W 0.0123259) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.278572 ± 0.00133215 (W 0.00112601) | 0.982111 ± 0.0105868 (W 0.0129422) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.66111 ± 0.00740201 (W 0.00333475) | 3.81608 ± 0.0170959 (W 0.0401296) | - | 🔵 colmat 5.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.06454 ± 0.00474658 (W 0.00688041) | 3.11531 ± 0.0548677 (W 0.0339933) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.41842 ± 0.00886124 (W 0.0104799) | 18.71 ± 3.22493 (W 0.446536) | - | 🔵 colmat 7.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.6891 ± 0.0152879 (W 0.0132566) | 14.3539 ± 8.26701 (W 5.84483) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.074348 ± 0.00102515 (W 0.00212363) | 0.31963 ± 0.00462006 (W 0.00308725) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.058678 ± 0.000562168 (W 0.00047159) | 0.284362 ± 0.00203603 (W 0.0049978) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 2.2336 ± 0.0322375 (W 0.00803552) | 16.788 ± 8.78846 (W 7.00918) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 3.17644 ± 0.0124804 (W 0.0115327) | 8.57346 ± 0.631212 (W 5.16305) | - | 🔵 colmat 2.70× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.613562 ± 0.0208776 (W 0.0094392) | 3.05797 ± 0.0670584 (W 0.149798) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.739659 ± 0.00371429 (W 0.00374146) | 1.44564 ± 0.043135 (W 0.0125162) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.383398 ± 0.00614584 (W 0.004616) | 1.87174 ± 0.0362744 (W 0.022253) | - | 🔵 colmat 4.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1 [api-inclusive]` | 0.523914 ± 0.00321461 (W 0.00380425) | 1.43886 ± 0.0751938 (W 0.0114582) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1` | 1.26844 ± 0.00815837 (W 0.00930796) | 8.25966 ± 0.171453 (W 0.27936) | - | 🔵 colmat 6.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1 [api-inclusive]` | 1.85354 ± 0.0061415 (W 0.0047498) | 4.66396 ± 2.124 (W 6.96134) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: f64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.251423 ± 0.00273063 (W 0.00364546) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 0.695559 ± 0.0133806 (W 0.00895417) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 2.32853 ± 0.0078243 (W 0.00574343) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.065308 ± 0.000796576 (W 0.000721408) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.42088 ± 0.00783849 (W 0.0108566) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.710529 ± 0.00644366 (W 0.00793167) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.435248 ± 0.00134833 (W 0.00126539) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.35738 ± 0.00354261 (W 0.00581392) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: f64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.179635 ± 0.00163394 (W 0.00147557) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 0.583862 ± 0.00229592 (W 0.00300663) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 1.86246 ± 0.0142293 (W 0.00429753) | - | - | - | - | `*` one row has no measurement here |
| `lq/n64/b1` | 0.037509 ± 0.000629786 (W 0.000102962) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.737427 ± 0.0044373 (W 0.00260953) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.124726 ± 0.000753974 (W 0.000955862) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.224053 ± 0.00227613 (W 0.00230031) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.627981 ± 0.0021407 (W 0.00157513) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: f64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.250251 ± 0.00717213 (W 0.00256721) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n256/b1` | 0.635881 ± 0.00352485 (W 0.00193803) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 2.11828 ± 0.269673 (W 0.00490349) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.084007 ± 0.000659571 (W 0.00130026) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 0.802095 ± 0.00207538 (W 0.00298606) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.131456 ± 0.00136537 (W 0.000989333) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.238803 ± 0.00148507 (W 0.00153632) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.66762 ± 0.00305743 (W 0.0100077) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: f64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.33328 ± 0.0027402 (W 0.00362708) | 8.74404 ± 0.0231082 (W 1.07584) | - | 🔵 colmat 26.24× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 1.37085 ± 0.00903905 (W 0.00588667) | 66.4681 ± 0.0826756 (W 1.11007) | - | 🔵 colmat 48.49× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 4.32771 ± 0.0261569 (W 0.0131688) | 698.275 ± 78.5139 (W 133.67) | - | 🔵 colmat 161.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.064898 ± 0.000377227 (W 0.00265915) | 1.14956 ± 0.00125005 (W 0.00240281) | - | 🔵 colmat 17.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.93579 ± 0.0097698 (W 0.0210898) | 571.904 ± 83.6686 (W 113.651) | - | 🔵 colmat 194.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.644509 ± 0.00240537 (W 0.00426538) | 25.2467 ± 0.0404817 (W 0.222292) | - | 🔵 colmat 39.17× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/256x128/b1` | 0.676559 ± 0.00741211 (W 0.00519421) | 20.9963 ± 1.36545 (W 0.0805862) | - | 🔵 colmat 31.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/512x256/b1` | 2.12189 ± 0.0311423 (W 0.00706115) | 171.332 ± 0.697214 (W 30.5272) | - | 🔵 colmat 80.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: f64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.47856 ± 0.0147424 (W 0.00489239) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.90495 ± 0.00567672 (W 0.00385949) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.27184 ± 0.0126792 (W 0.0137192) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.07301 ± 0.00484937 (W 0.0121003) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 21.6254 ± 0.0800327 (W 0.0670264) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 27.7027 ± 0.0545233 (W 0.622229) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.311591 ± 0.000700022 (W 0.00160229) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.438176 ± 0.00289164 (W 0.0033367) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 8.41186 ± 0.509411 (W 0.0155751) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 10.0285 ± 0.0194738 (W 0.013785) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.933348 ± 0.00186328 (W 0.00442638) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.06902 ± 0.00584492 (W 0.00357987) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.92393 ± 0.00326809 (W 0.00381947) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.36589 ± 0.00461508 (W 0.0064958) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 6.87537 ± 0.124457 (W 0.0159624) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 8.84537 ± 0.0258757 (W 0.0199342) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: f64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.14893 ± 0.00393871 (W 0.0362024) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.2017 ± 0.00785669 (W 0.0122218) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.99403 ± 0.148783 (W 0.0181) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 8.80049 ± 0.423262 (W 0.740322) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=ill]` | 38.1844 ± 0.326759 (W 1.18761) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 38.5541 ± 0.0562608 (W 0.404975) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.495064 ± 0.00166457 (W 0.00243975) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.503614 ± 0.00475818 (W 0.00304971) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 11.1091 ± 0.0471759 (W 0.13716) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x256/b1 [cond=well]` | 11.4071 ± 0.459417 (W 0.0433161) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.0727 ± 0.0269762 (W 0.0109819) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.08938 ± 0.013341 (W 0.0145072) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.59253 ± 0.0067752 (W 0.00776537) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.65416 ± 0.0193361 (W 0.00831423) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 9.77364 ± 0.157906 (W 0.0108882) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 10.0008 ± 0.194182 (W 0.0172944) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.190045 ± 0.000519396 (W 0.00171599) | 0.867324 ± 0.0133063 (W 0.0138782) | 0.711753 ± 0.00413754 (W 0.00346053) | 🔵 colmat 4.56× faster than `faer` | 🔵 colmat 3.75× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.280832 ± 0.00282284 (W 0.00171776) | 1.01197 ± 0.00581767 (W 0.0864131) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.607692 ± 0.00323126 (W 0.00246671) | 2.6181 ± 0.12801 (W 0.0296021) | 2.40532 ± 0.0495272 (W 0.00698052) | 🔵 colmat 4.31× faster than `faer` | 🔵 colmat 3.96× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.01626 ± 0.00840994 (W 0.00499285) | 3.20084 ± 0.129383 (W 0.0561537) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.93985 ± 0.00173772 (W 0.00352944) | 8.7595 ± 0.328977 (W 0.264486) | 14.7233 ± 0.208239 (W 0.0420551) | 🔵 colmat 4.52× faster than `faer` | 🔵 colmat 7.59× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 3.48438 ± 0.0118113 (W 0.0138879) | 9.61334 ± 0.42719 (W 0.66219) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.051438 ± 0.000739581 (W 0.000374393) | 0.277152 ± 0.00673807 (W 0.00669033) | 0.102586 ± 0.000462872 (W 0.00040567) | 🔵 colmat 5.39× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |
| `qr/n64/b1 [api-inclusive]` | 0.057288 ± 0.000138924 (W 0.000624388) | 0.28192 ± 0.00452622 (W 0.00425736) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 1.91376 ± 0.00566715 (W 0.00478303) | 6.82383 ± 0.0461756 (W 2.49148) | 9.73074 ± 0.044705 (W 0.0159591) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 5.08× faster than `lapack-openblas` |  |
| `qr/1024x256/b1 [api-inclusive]` | 2.96225 ± 0.0175345 (W 0.00801017) | 8.10455 ± 1.0549 (W 4.19498) | - | 🔵 colmat 2.74× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.442167 ± 0.00152312 (W 0.00228708) | 1.28026 ± 0.0498373 (W 0.0129772) | 1.61296 ± 0.0169539 (W 0.00561933) | 🔵 colmat 2.90× faster than `faer` | 🔵 colmat 3.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.691099 ± 0.0021042 (W 0.00464313) | 1.3724 ± 0.0197019 (W 0.00927649) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.335071 ± 0.00199373 (W 0.00238077) | 1.23922 ± 0.00577545 (W 0.0106766) | 1.64435 ± 0.00613388 (W 0.00595836) | 🔵 colmat 3.70× faster than `faer` | 🔵 colmat 4.91× faster than `lapack-openblas` |  |
| `qr/256x128/b1 [api-inclusive]` | 0.504966 ± 0.000652955 (W 0.00461806) | 1.34385 ± 0.026603 (W 0.0136618) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 1.11828 ± 0.00891806 (W 0.00376879) | 3.81117 ± 0.0456208 (W 0.0609668) | 5.74795 ± 0.130862 (W 0.00881574) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 5.14× faster than `lapack-openblas` |  |
| `qr/512x256/b1 [api-inclusive]` | 1.76965 ± 0.0139868 (W 0.00663138) | 8.35269 ± 3.94784 (W 7.41852) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details open markdown="1">
<summary><code>ql</code>: f64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.249203 ± 0.00351084 (W 0.00287961) | - | 0.486032 ± 0.00098281 (W 0.00117327) | - | 🔵 colmat 1.95× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 0.64065 ± 0.00100989 (W 0.00138594) | - | 2.24237 ± 0.0407137 (W 0.00362733) | - | 🔵 colmat 3.50× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n512/b1` | 2.10016 ± 0.0102697 (W 0.00429573) | - | 11.8756 ± 0.276743 (W 0.304792) | - | 🔵 colmat 5.65× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.082747 ± 0.00115153 (W 0.00101147) | - | 0.069358 ± 0.000270759 (W 0.000277074) | - | 🔴 colmat 1.19× slower than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 2.4489 ± 0.00921545 (W 0.00432451) | - | 13.8862 ± 0.230972 (W 0.176869) | - | 🔵 colmat 5.67× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/1024x64/b1` | 0.646752 ± 0.00228488 (W 0.00354339) | - | 1.22005 ± 0.00535342 (W 0.00465611) | - | 🔵 colmat 1.89× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.377199 ± 0.00127641 (W 0.00205422) | - | 1.1005 ± 0.00549587 (W 0.00292586) | - | 🔵 colmat 2.92× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/512x256/b1` | 1.3092 ± 0.00140423 (W 0.00372788) | - | 6.63409 ± 0.645278 (W 0.011755) | - | 🔵 colmat 5.07× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details open markdown="1">
<summary><code>lq</code>: f64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.366709 ± 0.00328618 (W 0.00556406) | - | 0.601997 ± 0.00383932 (W 0.0022312) | - | 🔵 colmat 1.64× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 0.761577 ± 0.00603832 (W 0.00534902) | - | 2.95502 ± 0.0324838 (W 0.00576983) | - | 🔵 colmat 3.88× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 2.61397 ± 0.0307429 (W 0.0303754) | - | 17.6424 ± 0.229156 (W 0.0269241) | - | 🔵 colmat 6.75× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n64/b1` | 0.114317 ± 0.0002655 (W 0.0023547) | - | 0.077878 ± 0.000685646 (W 0.000125817) | - | 🔴 colmat 1.47× slower than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 0.890813 ± 0.0166773 (W 0.00325104) | - | 7.79456 ± 0.305031 (W 0.0110566) | - | 🔵 colmat 8.75× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/1024x64/b1` | 0.132266 ± 0.0006481 (W 0.00137563) | - | 0.70465 ± 0.00241491 (W 0.00303225) | - | 🔵 colmat 5.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.260652 ± 0.00126001 (W 0.00217149) | - | 0.964653 ± 0.00217094 (W 0.00197751) | - | 🔵 colmat 3.70× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 0.817375 ± 0.0169062 (W 0.00724119) | - | 5.00235 ± 0.0974746 (W 0.0113319) | - | 🔵 colmat 6.12× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details open markdown="1">
<summary><code>rq</code>: f64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.372479 ± 0.00239905 (W 0.00498154) | - | 0.596572 ± 0.00401219 (W 0.00178102) | - | 🔵 colmat 1.60× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n256/b1` | 0.792006 ± 0.00156063 (W 0.00326316) | - | 2.89066 ± 0.0213282 (W 0.00870902) | - | 🔵 colmat 3.65× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 2.74141 ± 0.00963592 (W 0.0134908) | - | 18.7973 ± 0.201557 (W 0.0968708) | - | 🔵 colmat 6.86× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n64/b1` | 0.115957 ± 0.000710712 (W 0.0014903) | - | 0.078267 ± 0.000177858 (W 0.000191259) | - | 🔴 colmat 1.48× slower than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.05601 ± 0.0027878 (W 0.00467394) | - | 7.70641 ± 0.51618 (W 0.00922949) | - | 🔵 colmat 7.30× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.149705 ± 0.00237131 (W 0.000994997) | - | 0.752937 ± 0.00260522 (W 0.00224192) | - | 🔵 colmat 5.03× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.283352 ± 0.00178866 (W 0.00168199) | - | 0.976351 ± 0.00281046 (W 0.00285122) | - | 🔵 colmat 3.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 0.843424 ± 0.000849217 (W 0.00397065) | - | 4.87243 ± 0.132103 (W 0.0106629) | - | 🔵 colmat 5.78× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details open markdown="1">
<summary><code>qp3</code>: f64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.31418 ± 0.00612189 (W 0.00295149) | 0.308451 ± 0.0059912 (W 0.00282197) | 0.316471 ± 0.00176004 (W 0.00115261) | · | · |  |
| `qp3/n256/b1` | 1.3409 ± 0.0120436 (W 0.0112886) | 1.61329 ± 0.0196673 (W 0.227893) | 1.54346 ± 0.00641374 (W 0.00329247) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.84 of the difference) | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 4.39236 ± 0.0659127 (W 0.0171453) | 5.22812 ± 0.0453272 (W 0.0121927) | 13.1455 ± 0.162127 (W 0.0111274) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.99× faster than `lapack-openblas` |  |
| `qp3/n64/b1` | 0.045708 ± 0.00103165 (W 0.000135334) | 0.077787 ± 0.000960771 (W 0.00165652) | 0.052498 ± 0.000636344 (W 9.58973e-05) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 2.77511 ± 0.0225823 (W 0.012387) | 3.38709 ± 0.0415691 (W 0.00786901) | 9.33888 ± 0.0701966 (W 0.00907554) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-openblas` |  |
| `qp3/1024x64/b1` | 0.564483 ± 0.00619096 (W 0.00571535) | 0.65242 ± 0.00257644 (W 0.00546541) | 0.736717 ± 0.00130495 (W 0.00372179) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `qp3/256x128/b1` | 0.644081 ± 0.0110248 (W 0.00613383) | 0.573343 ± 0.00291186 (W 0.00274031) | 0.653509 ± 0.00110862 (W 0.00155117) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `qp3/512x256/b1` | 1.90845 ± 0.00631793 (W 0.00588036) | 2.43327 ± 0.00900159 (W 0.0111176) | 4.60141 ± 0.320521 (W 0.00748846) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-openblas` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_svd</code>: f64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 1.46788 ± 0.00262747 (W 0.00445948) | - | 2.10302 ± 0.0156119 (W 0.00774292) | - | 🔵 colmat 1.43× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 1.89313 ± 0.00451934 (W 0.00675385) | - | 2.54266 ± 0.0208107 (W 0.00531546) | - | 🔵 colmat 1.34× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 5.25197 ± 0.0543589 (W 0.0172148) | - | 9.60422 ± 0.0523591 (W 0.020272) | - | 🔵 colmat 1.83× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 7.08414 ± 0.0232305 (W 0.0298622) | - | 11.4357 ± 0.114999 (W 0.0130686) | - | 🔵 colmat 1.61× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 19.6738 ± 0.0637408 (W 0.0368464) | - | 70.7886 ± 2.12722 (W 0.864688) | - | 🔵 colmat 3.60× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 25.9264 ± 0.0895765 (W 0.040274) | - | 79.8706 ± 1.38564 (W 0.797913) | - | 🔵 colmat 3.08× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.31031 ± 0.00597167 (W 0.00126667) | - | 0.376978 ± 0.00030985 (W 0.00201868) | - | 🔵 colmat 1.21× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.430887 ± 0.00156792 (W 0.00273512) | - | 0.508885 ± 0.000627971 (W 0.00235306) | - | 🔵 colmat 1.18× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 7.99374 ± 0.129812 (W 0.123568) | - | 24.9657 ± 0.0396354 (W 0.239051) | - | 🔵 colmat 3.12× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 9.62556 ± 0.0327749 (W 0.00863567) | - | 27.2635 ± 0.139596 (W 0.0146017) | - | 🔵 colmat 2.83× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 0.90229 ± 0.00232984 (W 0.00228491) | - | 3.14102 ± 0.0248207 (W 0.00902849) | - | 🔵 colmat 3.48× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=well]` | 1.03603 ± 0.00156464 (W 0.00227677) | - | 3.29822 ± 0.0115241 (W 0.00501754) | - | 🔵 colmat 3.18× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 1.91592 ± 0.00254284 (W 0.00662892) | - | 4.54179 ± 0.0177493 (W 0.0067027) | - | 🔵 colmat 2.37× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 2.34496 ± 0.00646598 (W 0.00429466) | - | 4.99433 ± 0.010482 (W 0.00846328) | - | 🔵 colmat 2.13× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 6.5771 ± 0.190849 (W 0.101569) | - | 17.4961 ± 0.161049 (W 0.0224758) | - | 🔵 colmat 2.66× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=well]` | 8.48228 ± 0.0324584 (W 0.0185488) | - | 19.6916 ± 0.226637 (W 0.0336036) | - | 🔵 colmat 2.32× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details open markdown="1">
<summary><code>polar_qdwh</code>: f64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 2.15157 ± 0.00391074 (W 0.00633195) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 2.20547 ± 0.0148544 (W 0.0136945) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 7.8421 ± 0.869218 (W 0.15326) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n256/b1 [cond=well]` | 7.96 ± 0.0429219 (W 0.0144796) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=ill]` | 40.9641 ± 0.292391 (W 0.149943) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 41.3392 ± 0.219466 (W 0.0596405) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 0.488865 ± 0.00192114 (W 0.00229297) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 0.498206 ± 0.00269714 (W 0.00476276) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 10.9751 ± 0.628153 (W 0.0177601) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 12.3694 ± 0.200069 (W 0.219968) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 1.04664 ± 0.00598091 (W 0.00381592) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 1.05791 ± 0.00231221 (W 0.00340125) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 2.606 ± 0.0115468 (W 0.00910831) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 2.66133 ± 0.0115445 (W 0.0169618) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 11.4864 ± 1.11332 (W 0.0905739) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 11.0359 ± 0.582284 (W 0.0209195) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.498035 ± 0.00179184 (W 0.00148431) | 1.37881 ± 0.0347248 (W 0.0222805) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.621831 ± 0.00277534 (W 0.00623833) | 1.3008 ± 0.0224198 (W 0.0150238) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.34725 ± 0.00389619 (W 0.0044535) | 5.38989 ± 1.7269 (W 0.0478499) | - | 🔵 colmat 4.00× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.08216 ± 0.0942358 (W 0.0106722) | 4.89235 ± 1.18766 (W 4.15958) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.59625 ± 0.0666858 (W 0.0724422) | 22.7821 ± 5.79254 (W 10.4093) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.3643 ± 0.0922201 (W 0.0301715) | 18.4219 ± 7.10328 (W 4.9102) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.123177 ± 0.00205909 (W 0.00113602) | 0.420357 ± 0.00427618 (W 0.0122783) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.136226 ± 0.000891858 (W 0.00170278) | 0.387879 ± 0.00672093 (W 0.00662783) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 4.46739 ± 0.0154513 (W 0.00847865) | 25.6172 ± 0.361687 (W 6.10729) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x256/b1 [api-inclusive]` | 6.28689 ± 0.0176823 (W 0.0139032) | 20.7584 ± 0.968363 (W 24.1745) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.98182 ± 0.00181175 (W 0.00515594) | 3.39595 ± 0.0685189 (W 0.056602) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.36498 ± 0.00261557 (W 0.00646137) | 1.94628 ± 0.0469851 (W 0.0190036) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x128/b1` | 0.725078 ± 0.00296798 (W 0.00549896) | 2.45764 ± 0.236174 (W 1.4514) | - | 🔵 colmat 3.39× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.98531 ± 0.00419074 (W 0.0105532) | 1.76899 ± 0.0255692 (W 0.0114145) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.40432 ± 0.0278917 (W 0.00655374) | 13.1157 ± 1.21392 (W 8.90978) | - | 🔵 colmat 5.46× faster than `faer` (marginal: spread 0.83 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.49351 ± 0.0146419 (W 0.00704293) | 7.1461 ± 0.533207 (W 2.53056) | - | 🔵 colmat 2.05× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, c order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.484604 ± 0.00361135 (W 0.00212879) | - | - | - | - | `*` one row has no measurement here |
| `ql/n256/b1` | 1.29848 ± 0.00495154 (W 0.00373928) | - | - | - | - | `*` one row has no measurement here |
| `ql/n512/b1` | 4.52187 ± 0.0460291 (W 0.0108289) | - | - | - | - | `*` one row has no measurement here |
| `ql/n64/b1` | 0.121666 ± 0.000421284 (W 0.00133832) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.33876 ± 0.0197545 (W 0.0695592) | - | - | - | - | `*` one row has no measurement here |
| `ql/1024x64/b1` | 1.0645 ± 0.00436797 (W 0.00444441) | - | - | - | - | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.729658 ± 0.00204647 (W 0.00294761) | - | - | - | - | `*` one row has no measurement here |
| `ql/512x256/b1` | 2.38014 ± 0.0166769 (W 0.00815627) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, c order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.400708 ± 0.00143275 (W 0.00212568) | - | - | - | - | `*` one row has no measurement here |
| `lq/n256/b1` | 1.13508 ± 0.00349293 (W 0.00485042) | - | - | - | - | `*` one row has no measurement here |
| `lq/n512/b1` | 3.70646 ± 0.217174 (W 0.0145888) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.100597 ± 0.000580896 (W 0.000107048) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.52484 ± 0.00582804 (W 0.004617) | - | - | - | - | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.29491 ± 0.00607026 (W 0.00158063) | - | - | - | - | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.434567 ± 0.00148463 (W 0.00246285) | - | - | - | - | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.26327 ± 0.00275159 (W 0.00350299) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, c order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.443037 ± 0.00386216 (W 0.00134249) | - | - | - | - | `*` one row has no measurement here |
| `rq/n256/b1` | 1.31186 ± 0.00307526 (W 0.00200871) | - | - | - | - | `*` one row has no measurement here |
| `rq/n512/b1` | 4.32516 ± 0.019112 (W 0.00509446) | - | - | - | - | `*` one row has no measurement here |
| `rq/n64/b1` | 0.147876 ± 0.00103863 (W 0.00111596) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.66695 ± 0.00210539 (W 0.00360783) | - | - | - | - | `*` one row has no measurement here |
| `rq/1024x64/b1` | 0.274572 ± 0.0028044 (W 0.00190162) | - | - | - | - | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.476154 ± 0.00227535 (W 0.00248001) | - | - | - | - | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.41776 ± 0.00254753 (W 0.00278948) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, c order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.585343 ± 0.0077866 (W 0.00255395) | 9.48559 ± 0.0250613 (W 0.0651413) | - | 🔵 colmat 16.21× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n256/b1` | 2.04875 ± 0.00909319 (W 0.00726199) | 74.534 ± 0.965571 (W 1.25685) | - | 🔵 colmat 36.38× faster than `faer` | - | `*` one row has no measurement here |
| `qp3/n512/b1` | 6.55114 ± 0.237973 (W 0.0956335) | 753.7 ± 58.409 (W 87.9942) | - | 🔵 colmat 115.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/n64/b1` | 0.125966 ± 0.00114675 (W 0.00111311) | 1.23683 ± 0.00455897 (W 0.00163413) | - | 🔵 colmat 9.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.6174 ± 0.0225252 (W 0.0297313) | 472.001 ± 37.9797 (W 58.6095) | - | 🔵 colmat 102.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/1024x64/b1` | 0.920772 ± 0.0068141 (W 0.00580029) | 27.349 ± 4.15399 (W 0.108292) | - | 🔵 colmat 29.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/256x128/b1` | 1.03724 ± 0.00997555 (W 0.00472795) | 35.4537 ± 9.46421 (W 5.40792) | - | 🔵 colmat 34.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qp3/512x256/b1` | 2.98641 ± 0.0159905 (W 0.0117632) | 216.324 ± 123.049 (W 42.3059) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, c order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.14268 ± 0.00916393 (W 0.0103513) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n128/b1 [cond=well]` | 2.71448 ± 0.0088539 (W 0.0121248) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 8.17401 ± 0.119082 (W 0.0353732) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=well]` | 10.2395 ± 0.164563 (W 0.0880014) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 33.6702 ± 0.415698 (W 0.11067) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=well]` | 38.8555 ± 0.235862 (W 0.0460961) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.497985 ± 0.00370596 (W 0.00311753) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.61449 ± 0.00229822 (W 0.00240264) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 14.4952 ± 0.788964 (W 0.236881) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x256/b1 [cond=well]` | 16.6616 ± 0.0659685 (W 0.028034) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.58268 ± 0.0453666 (W 0.0159991) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=well]` | 1.70671 ± 0.00841648 (W 0.00445599) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=ill]` | 3.11098 ± 0.0202012 (W 0.0165704) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 3.54275 ± 0.00324267 (W 0.00820767) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=ill]` | 11.239 ± 0.0323934 (W 0.102199) | - | - | - | - | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 13.3265 ± 0.444665 (W 0.0612326) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, c order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.77267 ± 0.0370849 (W 0.0222897) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.86303 ± 0.0288547 (W 0.214248) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.5254 ± 0.130703 (W 0.0906371) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=well]` | 14.9039 ± 0.634776 (W 0.0238322) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=ill]` | 65.2844 ± 1.38643 (W 1.5738) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 64.4191 ± 0.422003 (W 0.504096) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.19254 ± 0.00828217 (W 0.00570019) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.22016 ± 0.00397118 (W 0.00607825) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 21.1987 ± 1.15216 (W 0.119319) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 21.3459 ± 2.77235 (W 0.0527783) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.29266 ± 0.0224845 (W 0.00351112) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.31409 ± 0.00343301 (W 0.00595156) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.52103 ± 0.0700364 (W 0.0155767) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.61772 ± 0.099261 (W 0.0122754) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=ill]` | 17.8393 ± 0.171795 (W 0.0491128) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/512x256/b1 [cond=well]` | 18.2061 ± 0.172199 (W 0.0376044) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/1024x256`, `polar_qdwh/1024x64`, `polar_qdwh/256x128`, `polar_qdwh/512x256`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.415217 ± 0.00139787 (W 0.00223996) | 1.1297 ± 0.0120959 (W 0.0113466) | 1.33995 ± 0.00387159 (W 0.00470289) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 3.23× faster than `lapack-openblas` |  |
| `qr/n128/b1 [api-inclusive]` | 0.624982 ± 0.0222799 (W 0.277563) | 1.30588 ± 0.0273465 (W 0.0134008) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.21312 ± 0.0144561 (W 0.00480664) | 3.62803 ± 0.117093 (W 0.0589809) | 5.08108 ± 0.0131862 (W 0.00874196) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 1.99993 ± 0.0124291 (W 0.00708981) | 4.33749 ± 0.108557 (W 0.359539) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.97452 ± 0.0168083 (W 0.0174506) | 13.7581 ± 0.63109 (W 1.32267) | 20.5665 ± 0.617422 (W 0.0302265) | 🔵 colmat 3.46× faster than `faer` | 🔵 colmat 5.17× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.00842 ± 0.455314 (W 0.0208227) | 29.8312 ± 10.2593 (W 14.5981) | - | 🔵 colmat 4.26× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.100037 ± 0.000651652 (W 0.000758301) | 0.35671 ± 0.00235379 (W 0.00406696) | 0.212204 ± 0.00700391 (W 0.00334836) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.140556 ± 0.00111649 (W 0.00207633) | 0.392197 ± 0.00443262 (W 0.0040502) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`, `qr/64`.

### qr, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x256/b1` | 3.81492 ± 0.00170203 (W 0.0103317) | 11.1879 ± 10.1579 (W 2.46349) | 10.4785 ± 0.138711 (W 0.017565) | · | 🔵 colmat 2.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x256/b1 [api-inclusive]` | 6.05888 ± 0.0771703 (W 0.0164034) | 14.6007 ± 1.63848 (W 0.889101) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 0.799826 ± 0.000850218 (W 0.00454392) | 1.84083 ± 0.0519065 (W 0.128531) | 1.40263 ± 0.00457589 (W 0.00584175) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.30515 ± 0.0129814 (W 0.00442713) | 1.97342 ± 0.06412 (W 0.0230491) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x128/b1` | 0.6438 ± 0.00210781 (W 0.00252055) | 1.64757 ± 0.0468693 (W 0.0177915) | 1.76295 ± 0.0176855 (W 0.00559779) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/256x128/b1 [api-inclusive]` | 0.974071 ± 0.00596488 (W 0.00547443) | 1.81652 ± 0.0173829 (W 0.0154415) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/512x256/b1` | 2.1038 ± 0.00549151 (W 0.00652335) | 5.74322 ± 1.25725 (W 0.0911776) | 7.1051 ± 0.151992 (W 0.00983819) | 🔵 colmat 2.73× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 3.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/512x256/b1 [api-inclusive]` | 3.39558 ± 0.223415 (W 0.00946696) | 6.68907 ± 0.661779 (W 1.36375) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x256`, `qr/1024x64`, `qr/256x128`, `qr/512x256`.

</details>

<details markdown="1">
<summary><code>ql</code>: c64, f order</summary>

### ql, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/n128/b1` | 0.439367 ± 0.00197332 (W 0.00322036) | - | 1.68451 ± 0.0167028 (W 0.00479474) | - | 🔵 colmat 3.83× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n256/b1` | 1.31799 ± 0.0152286 (W 0.0755973) | - | 5.08 ± 0.287235 (W 0.0143816) | - | 🔵 colmat 3.85× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/n512/b1` | 4.33705 ± 0.0158246 (W 0.00500767) | - | 19.4064 ± 0.366413 (W 0.0256428) | - | 🔵 colmat 4.47× faster than `lapack-openblas` | `*` one row has no measurement here |
| `ql/n64/b1` | 0.148226 ± 0.000461429 (W 0.00143529) | - | 0.153856 ± 0.000967661 (W 0.00119672) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/128`, `ql/256`, `ql/512`, `ql/64`.

### ql, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `ql/1024x256/b1` | 4.65766 ± 0.0675238 (W 0.00528281) | - | 10.0901 ± 0.494253 (W 0.0310569) | - | 🔵 colmat 2.17× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/1024x64/b1` | 1.18384 ± 0.00331548 (W 0.00317105) | - | 1.07637 ± 0.0045393 (W 0.00598834) | - | 🔴 colmat 1.10× slower than `lapack-openblas` | `*` one row has no measurement here |
| `ql/256x128/b1` | 0.770597 ± 0.00243697 (W 0.00436826) | - | 1.80724 ± 0.0553264 (W 0.00769814) | - | 🔵 colmat 2.35× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `ql/512x256/b1` | 2.52095 ± 0.0071505 (W 0.00402782) | - | 7.07034 ± 0.197526 (W 0.0290494) | - | 🔵 colmat 2.80× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `ql/1024x256`, `ql/1024x64`, `ql/256x128`, `ql/512x256`.

</details>

<details markdown="1">
<summary><code>lq</code>: c64, f order</summary>

### lq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/n128/b1` | 0.483705 ± 0.00211102 (W 0.00316003) | - | 3.33162 ± 0.026664 (W 0.0111079) | - | 🔵 colmat 6.89× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n256/b1` | 1.33964 ± 0.00537807 (W 0.00746563) | - | 11.0444 ± 0.275925 (W 0.0129773) | - | 🔵 colmat 8.24× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/n512/b1` | 4.88572 ± 0.189575 (W 0.0297999) | - | 41.4805 ± 2.86958 (W 0.165916) | - | 🔵 colmat 8.49× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `lq/n64/b1` | 0.169045 ± 0.000612993 (W 0.00105991) | - | 0.165246 ± 0.000797331 (W 0.000731592) | - | · | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/128`, `lq/256`, `lq/512`, `lq/64`.

### lq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lq/1024x256/b1` | 1.80477 ± 0.014955 (W 0.00996722) | - | 17.866 ± 0.20161 (W 0.0318504) | - | 🔵 colmat 9.90× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/1024x64/b1` | 0.281172 ± 0.00191552 (W 0.00309048) | - | 2.43345 ± 0.0447121 (W 0.00483976) | - | 🔵 colmat 8.65× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/256x128/b1` | 0.480206 ± 0.00643038 (W 0.00226278) | - | 4.83431 ± 0.0624112 (W 0.012597) | - | 🔵 colmat 10.07× faster than `lapack-openblas` | `*` one row has no measurement here |
| `lq/512x256/b1` | 1.49106 ± 0.00986754 (W 0.00440145) | - | 13.5993 ± 0.172392 (W 0.033612) | - | 🔵 colmat 9.12× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lq/1024x256`, `lq/1024x64`, `lq/256x128`, `lq/512x256`.

</details>

<details markdown="1">
<summary><code>rq</code>: c64, f order</summary>

### rq, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/n128/b1` | 0.506075 ± 0.00849855 (W 0.00256168) | - | 3.36493 ± 7.5683 (W 0.0932299) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n256/b1` | 1.3724 ± 0.00517147 (W 0.00387815) | - | 10.8506 ± 0.0766778 (W 0.0963086) | - | 🔵 colmat 7.91× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/n512/b1` | 4.8769 ± 0.189239 (W 0.0146024) | - | 42.015 ± 2.69812 (W 0.501063) | - | 🔵 colmat 8.62× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/n64/b1` | 0.170225 ± 0.00244921 (W 0.00166503) | - | 0.161236 ± 0.0018652 (W 0.000691861) | - | 🔴 colmat 1.06× slower than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/128`, `rq/256`, `rq/512`, `rq/64`.

### rq, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `rq/1024x256/b1` | 1.95855 ± 0.0807245 (W 0.00467707) | - | 17.0624 ± 0.17946 (W 0.0224429) | - | 🔵 colmat 8.71× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `rq/1024x64/b1` | 0.294521 ± 0.000311834 (W 0.00166004) | - | 2.51308 ± 0.0164521 (W 0.00530424) | - | 🔵 colmat 8.53× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/256x128/b1` | 0.493385 ± 0.00357364 (W 0.00232116) | - | 4.80996 ± 0.0774805 (W 0.0128504) | - | 🔵 colmat 9.75× faster than `lapack-openblas` | `*` one row has no measurement here |
| `rq/512x256/b1` | 1.55084 ± 0.0101658 (W 0.00394068) | - | 13.0817 ± 0.342801 (W 0.0290413) | - | 🔵 colmat 8.44× faster than `lapack-openblas` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `rq/1024x256`, `rq/1024x64`, `rq/256x128`, `rq/512x256`.

</details>

<details markdown="1">
<summary><code>qp3</code>: c64, f order</summary>

### qp3, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/n128/b1` | 0.555734 ± 0.0107131 (W 0.00448486) | 0.577113 ± 0.0016745 (W 0.00461902) | 1.02958 ± 0.0104381 (W 0.00516356) | · | 🔵 colmat 1.85× faster than `lapack-openblas` |  |
| `qp3/n256/b1` | 1.95926 ± 0.00772078 (W 0.0107117) | 3.01705 ± 0.0101338 (W 0.00898698) | 3.90804 ± 0.0565977 (W 0.00944059) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` |  |
| `qp3/n512/b1` | 6.47782 ± 0.0634028 (W 0.0226317) | 9.1914 ± 0.0767248 (W 28.0901) | 14.7297 ± 0.156208 (W 0.0264578) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.27× faster than `lapack-openblas` |  |
| `qp3/n64/b1` | 0.113086 ± 0.000477808 (W 0.00107329) | 0.121417 ± 0.000470649 (W 0.00125519) | 0.109797 ± 0.000684768 (W 0.000244222) | 🔵 colmat 1.07× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qp3/128`, `qp3/256`, `qp3/512`, `qp3/64`.

### qp3, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `qp3/1024x256/b1` | 4.29949 ± 10.3149 (W 0.0135152) | 6.09228 ± 0.00621029 (W 0.0263744) | 6.9728 ± 0.0508985 (W 0.00575928) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/1024x64/b1` | 0.799205 ± 0.00654392 (W 0.00308555) | 1.33806 ± 17.9562 (W 0.0168298) | 0.812335 ± 0.0271844 (W 0.00515368) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qp3/256x128/b1` | 0.940351 ± 0.0120879 (W 0.0112867) | 1.17747 ± 0.00354184 (W 0.00849751) | 1.20606 ± 0.045248 (W 0.00627547) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qp3/512x256/b1` | 2.85888 ± 0.0521253 (W 0.354502) | 4.25244 ± 0.039989 (W 0.0339418) | 5.11167 ± 0.123888 (W 0.0212176) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |

Not applicable to this population's shapes and reported as skipped: `qp3/1024x256`, `qp3/1024x64`, `qp3/256x128`, `qp3/512x256`.

</details>

<details markdown="1">
<summary><code>polar_svd</code>: c64, f order</summary>

### polar_svd, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/n128/b1 [cond=ill]` | 2.13875 ± 0.00201011 (W 0.00473825) | - | 4.62928 ± 0.325842 (W 0.0142497) | - | 🔵 colmat 2.16× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n128/b1 [cond=well]` | 2.71984 ± 0.010251 (W 0.00652514) | - | 5.10643 ± 0.0328468 (W 0.0239052) | - | 🔵 colmat 1.88× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n256/b1 [cond=ill]` | 8.33284 ± 0.303817 (W 0.111786) | - | 18.5452 ± 0.0826702 (W 0.0998508) | - | 🔵 colmat 2.23× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n256/b1 [cond=well]` | 9.92933 ± 0.0329014 (W 0.0280193) | - | 20.9231 ± 0.335927 (W 0.026508) | - | 🔵 colmat 2.11× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n512/b1 [cond=ill]` | 31.3864 ± 0.0439617 (W 0.173046) | - | 84.8221 ± 3.22662 (W 0.327987) | - | 🔵 colmat 2.70× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/n512/b1 [cond=well]` | 36.6905 ± 0.0549586 (W 0.0988887) | - | 92.4547 ± 0.410019 (W 1.00575) | - | 🔵 colmat 2.52× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=ill]` | 0.497114 ± 0.00234481 (W 0.00150505) | - | 0.621281 ± 0.0103355 (W 0.0026388) | - | 🔵 colmat 1.25× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/n64/b1 [cond=well]` | 0.615281 ± 0.00137588 (W 0.00309947) | - | 0.753787 ± 0.0378434 (W 0.00170185) | - | 🔵 colmat 1.23× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/128`, `polar_svd/256`, `polar_svd/512`, `polar_svd/64`.

### polar_svd, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_svd/1024x256/b1 [cond=ill]` | 13.6024 ± 0.13886 (W 0.261827) | - | 35.1042 ± 0.210363 (W 0.397771) | - | 🔵 colmat 2.58× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x256/b1 [cond=well]` | 15.1483 ± 0.100779 (W 0.0393668) | - | 37.0646 ± 0.641195 (W 0.710535) | - | 🔵 colmat 2.45× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/1024x64/b1 [cond=ill]` | 1.60653 ± 0.0129193 (W 0.00676665) | - | 3.31708 ± 30.9584 (W 0.00652919) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/1024x64/b1 [cond=well]` | 1.71748 ± 0.0147349 (W 0.00762882) | - | 3.43836 ± 2.53098 (W 0.763251) | - | · | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/256x128/b1 [cond=ill]` | 3.09196 ± 0.0408115 (W 0.00676371) | - | 7.21201 ± 0.160241 (W 0.007646) | - | 🔵 colmat 2.33× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/256x128/b1 [cond=well]` | 3.52813 ± 0.110724 (W 0.00946097) | - | 7.65201 ± 0.0496828 (W 0.0139632) | - | 🔵 colmat 2.17× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_svd/512x256/b1 [cond=ill]` | 11.0926 ± 0.0225212 (W 0.0367692) | - | 28.4401 ± 0.167701 (W 1.05389) | - | 🔵 colmat 2.56× faster than `lapack-openblas` | `*` one row has no measurement here |
| `polar_svd/512x256/b1 [cond=well]` | 12.6312 ± 0.409237 (W 0.0390427) | - | 30.1717 ± 0.17314 (W 0.0362521) | - | 🔵 colmat 2.39× faster than `lapack-openblas` | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `polar_svd/1024x256`, `polar_svd/1024x64`, `polar_svd/256x128`, `polar_svd/512x256`.

</details>

<details markdown="1">
<summary><code>polar_qdwh</code>: c64, f order</summary>

### polar_qdwh, ql-polar-square

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/n128/b1 [cond=ill]` | 3.76378 ± 0.00425092 (W 0.0122221) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n128/b1 [cond=well]` | 3.83589 ± 0.0186243 (W 0.0100331) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n256/b1 [cond=ill]` | 14.4819 ± 0.762874 (W 0.0368635) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n256/b1 [cond=well]` | 14.3618 ± 0.785016 (W 0.0216255) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n512/b1 [cond=ill]` | 63.854 ± 0.294808 (W 0.109133) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n512/b1 [cond=well]` | 64.8481 ± 7.48205 (W 1.99835) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/n64/b1 [cond=ill]` | 1.18316 ± 0.00270482 (W 0.00573188) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/n64/b1 [cond=well]` | 1.20514 ± 0.00276401 (W 0.00327499) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `polar_qdwh/128`, `polar_qdwh/256`, `polar_qdwh/512`, `polar_qdwh/64`.

### polar_qdwh, ql-polar-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `polar_qdwh/1024x256/b1 [cond=ill]` | 18.9976 ± 2.53696 (W 0.236356) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x256/b1 [cond=well]` | 19.8572 ± 0.859547 (W 0.0402201) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/1024x64/b1 [cond=ill]` | 2.2691 ± 0.00440974 (W 0.00446922) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/1024x64/b1 [cond=well]` | 2.27861 ± 0.00356988 (W 0.00379721) | - | - | - | - | `*` one row has no measurement here |
| `polar_qdwh/256x128/b1 [cond=ill]` | 4.61222 ± 7.05634 (W 0.0118447) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/256x128/b1 [cond=well]` | 4.75503 ± 10.4755 (W 0.00750765) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=ill]` | 16.928 ± 0.589412 (W 0.0439597) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `polar_qdwh/512x256/b1 [cond=well]` | 17.1874 ± 1.03377 (W 0.0287501) | - | - | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-ql-polar --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-ql-polar-p14.23/ql-polar-openblas/extern/upstream-faer --label evo2-ql-polar-openblas-j1939 --reps 5 --aa 3 --prime-ms 250 --threads 16 --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-ql-polar/20261224T154226Z-evo2-ql-polar-openblas-j1939/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 1 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2938287.987 kHz, median 2969270.0 kHz; max 51.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 581 sample(s))  **WARNING: run0-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-square-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-ql-polar-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (50 sample(s) across 6 cell(s); recorded; run kept).**
</details>

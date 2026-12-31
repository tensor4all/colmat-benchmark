# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:43:36.325778Z`
- colmat (fork, measured) commit: `61c0d883cf7136b6ee652a2a534ac361fc388966`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.93%, worst 56.00% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 31 of 264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.42%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111077 ± 0.000112117 (W 0.000508245) | 0.211963 ± 0.00016953 (W 0.00145383) | 0.109546 ± 0.000938499 (W 0.000606931) | 🔵 colmat 1.91× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128556 ± 0.000432474 (W 0.000396194) | 0.228854 ± 0.00190515 (W 0.00201417) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.5808 ± 0.00173647 (W 0.00438032) | 2.84184 ± 0.0155789 (W 0.219613) | 5.6321 ± 0.00441422 (W 0.00636613) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.80109 ± 0.00482625 (W 0.00379179) | 2.75398 ± 0.0654864 (W 0.170333) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.99771 ± 0.067276 (W 0.00297043) | 3.66542 ± 0.0206473 (W 0.0108352) | 2.78017 ± 0.0143151 (W 0.0033788) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.23126 ± 0.0222168 (W 0.00975359) | 3.89679 ± 0.0112012 (W 0.010827) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.058508 ± 0.000378065 (W 0.000324204) | 0.085057 ± 0.00212762 (W 0.0116738) | 0.273983 ± 0.00279351 (W 0.00130155) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 4.68× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.072328 ± 0.000440946 (W 0.000275289) | 0.100207 ± 0.000110485 (W 0.0162049) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274581 ± 0.00266926 (W 0.00234176) | 0.523383 ± 0.00083039 (W 0.00190815) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.289402 ± 0.00238045 (W 0.00249731) | 0.485294 ± 0.000423517 (W 0.00234472) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.69173 ± 0.0903945 (W 0.00917845) | 22.6316 ± 0.0537783 (W 0.10432) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.39461 ± 0.038751 (W 0.00939292) | 20.9944 ± 0.0585178 (W 0.0332908) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.80982 ± 0.0164966 (W 0.0198553) | 10.2888 ± 0.042135 (W 0.0143305) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.30376 ± 0.0121173 (W 0.0229639) | 9.69554 ± 0.0492926 (W 0.0188472) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32048 ± 0.0148907 (W 0.00243025) | 0.71944 ± 0.00194247 (W 0.00312518) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.315981 ± 0.000610972 (W 0.00136443) | 0.682859 ± 0.00142733 (W 0.00405394) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.170335 ± 0.00277983 (W 0.00162545) | 0.585821 ± 0.00818905 (W 0.00988548) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.183535 ± 0.000410573 (W 0.00101855) | 0.276342 ± 0.00606505 (W 0.00200791) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.64808 ± 0.00786643 (W 0.00468458) | 36.2294 ± 0.948343 (W 7.80432) | - | 🔵 colmat 21.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.93124 ± 0.0139701 (W 0.0296375) | 8.46304 ± 0.291956 (W 0.4616) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 2.72004 ± 0.0296035 (W 0.00607288) | 22.6286 ± 0.132059 (W 0.042652) | - | 🔵 colmat 8.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.40201 ± 0.0189873 (W 0.0282034) | 8.01239 ± 0.0262829 (W 0.0269694) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.075978 ± 0.00137625 (W 0.000819042) | 1.11113 ± 0.0102793 (W 0.198098) | - | 🔵 colmat 14.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.132825 ± 0.00182278 (W 0.00125049) | 0.241912 ± 0.00836118 (W 0.0107471) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.343579 ± 0.000449674 (W 0.00175665) | 0.792229 ± 0.00685072 (W 0.00426529) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346509 ± 0.00175174 (W 0.00260773) | 0.541383 ± 0.00690791 (W 0.00437424) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 8.32362 ± 0.00378979 (W 0.00409863) | 10.501 ± 0.0153693 (W 0.0152453) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.5249 ± 0.0377393 (W 0.0539693) | 26.7632 ± 2.97922 (W 0.186132) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 9.53563 ± 0.0320988 (W 0.0227251) | 31.7348 ± 0.10111 (W 0.0314055) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.66514 ± 0.0686832 (W 0.0210618) | 15.9952 ± 0.0592475 (W 0.0140889) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.240493 ± 0.000209381 (W 0.00148579) | 0.508914 ± 0.000314263 (W 0.00216821) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.37407 ± 0.0196035 (W 0.00189535) | 0.830144 ± 0.00448642 (W 0.0023849) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.289611 ± 0.000581906 (W 0.000896147) | 0.356649 ± 0.000625164 (W 0.00289944) | 0.29579 ± 0.00127978 (W 0.00117671) | 🔵 colmat 1.23× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.33171 ± 0.00121352 (W 0.00113528) | 0.390869 ± 0.00144198 (W 0.00135023) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.53312 ± 0.0124311 (W 0.00633672) | 7.77583 ± 0.371902 (W 0.750371) | 13.4192 ± 0.026586 (W 0.0108851) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.05201 ± 0.00498298 (W 0.0109982) | 8.07228 ± 0.546339 (W 0.463147) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.40874 ± 0.0225796 (W 0.0108124) | 7.77069 ± 0.0144591 (W 0.0216516) | 9.5072 ± 0.0553549 (W 0.0121169) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 7.00176 ± 0.00426622 (W 0.00961145) | 8.38905 ± 0.0114225 (W 0.0170025) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.137606 ± 9.29157e-05 (W 0.000505894) | 0.185584 ± 0.0167454 (W 0.0283594) | 0.396559 ± 0.00111253 (W 0.00149018) | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 2.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165974 ± 0.0047813 (W 0.000831008) | 0.213694 ± 0.0097482 (W 0.0252711) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.490214 ± 0.00606617 (W 0.00294248) | 1.09862 ± 0.00406237 (W 0.000799831) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.523974 ± 0.00203362 (W 0.00172117) | 1.10024 ± 0.00362679 (W 0.00253399) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 21.3729 ± 1.00157 (W 0.0297339) | 41.737 ± 0.104728 (W 0.0543013) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.131 ± 0.0740685 (W 0.0492471) | 39.3275 ± 0.268286 (W 0.0446089) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.1588 ± 0.0834602 (W 0.0203641) | 20.8285 ± 0.0114421 (W 0.040232) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.9113 ± 0.034474 (W 0.0308379) | 20.5799 ± 0.12657 (W 0.0143065) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.441037 ± 0.00474407 (W 0.00174374) | 1.51655 ± 0.034661 (W 0.00809582) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.448356 ± 0.00123784 (W 0.00179082) | 1.47602 ± 0.0142114 (W 0.00673111) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.353039 ± 0.00148679 (W 0.00148837) | 0.877065 ± 0.00522852 (W 0.00639466) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.391177 ± 0.00424259 (W 0.00160109) | 0.454446 ± 0.00319243 (W 0.00216186) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 4.66438 ± 0.0528253 (W 0.016994) | 40.6116 ± 0.157898 (W 8.32854) | - | 🔵 colmat 8.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.04965 ± 0.192589 (W 0.048455) | 13.1473 ± 1.3027 (W 1.00805) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 8.90906 ± 0.107392 (W 0.0135309) | 41.7448 ± 0.017869 (W 0.127473) | - | 🔵 colmat 4.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.2019 ± 0.107282 (W 0.0604704) | 17.2544 ± 0.102801 (W 0.0284202) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.164255 ± 0.00117939 (W 0.00125671) | 1.19621 ± 0.0232735 (W 0.249625) | - | 🔵 colmat 7.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.231433 ± 0.000349343 (W 0.00116283) | 0.338879 ± 0.0182002 (W 0.0248585) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.561662 ± 0.00329008 (W 0.00127804) | 1.81102 ± 0.0586448 (W 0.0130153) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.594862 ± 0.00306393 (W 0.00234607) | 1.16895 ± 0.00350314 (W 0.00322167) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 18.1532 ± 0.0366939 (W 0.0328341) | 20.8074 ± 0.358408 (W 0.0384313) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 22.7592 ± 0.117495 (W 0.0564973) | 44.6346 ± 3.20889 (W 0.0460715) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 21.1406 ± 0.0675961 (W 0.0241769) | 56.3438 ± 0.301261 (W 0.0551453) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.8278 ± 0.156004 (W 0.0239365) | 33.5884 ± 0.144177 (W 0.0293474) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.419407 ± 0.00176684 (W 0.00200243) | 1.06659 ± 0.00136828 (W 0.00271269) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.528933 ± 0.0108659 (W 0.00253747) | 1.5944 ± 0.0550901 (W 0.0119288) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086317 ± 0.00104046 (W 0.000671305) | 0.156315 ± 0.00102562 (W 0.00174101) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095247 ± 0.000580775 (W 0.000746411) | 0.162175 ± 0.00093504 (W 0.00179183) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 1.02765 ± 0.0033524 (W 0.00201728) | 1.63167 ± 0.0925595 (W 0.111334) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.14442 ± 0.00698663 (W 0.00284018) | 1.80026 ± 0.0833317 (W 0.112557) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.39987 ± 0.00113113 (W 0.00251293) | 2.50598 ± 0.00358343 (W 0.0134292) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.55057 ± 0.00448108 (W 0.0037625) | 2.6451 ± 0.00278932 (W 0.0120315) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050059 ± 0.000505012 (W 0.000227058) | 0.076528 ± 0.000607503 (W 0.00839623) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057238 ± 5.83124e-05 (W 0.00021422) | 0.084677 ± 0.000445433 (W 0.0139174) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.204866 ± 0.000280193 (W 0.00145117) | 0.31823 ± 0.000881676 (W 0.00134788) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.209996 ± 0.00182388 (W 0.00415222) | 0.30106 ± 0.000807955 (W 0.00136727) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 5.52988 ± 0.0649571 (W 0.00849796) | 12.409 ± 0.0710307 (W 0.0228675) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.14451 ± 0.666765 (W 0.00826246) | 11.797 ± 0.018018 (W 0.0115887) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 4.96425 ± 0.0283769 (W 0.0454705) | 6.221 ± 0.0475692 (W 0.00776718) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.69716 ± 0.0137075 (W 0.03723) | 5.9505 ± 0.0222424 (W 0.0046559) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.3005 ± 0.00100253 (W 0.00115136) | 0.553505 ± 0.00508907 (W 0.00596666) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.298831 ± 0.0195765 (W 0.00110414) | 0.543005 ± 0.00755602 (W 0.00588354) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.136166 ± 0.00150443 (W 0.00193774) | 0.521204 ± 0.00353302 (W 0.00462629) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161195 ± 0.00167654 (W 0.00154322) | 0.198894 ± 0.00310586 (W 0.00356303) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 0.96431 ± 0.0016088 (W 0.00349461) | 22.5132 ± 5.21017 (W 4.98631) | - | 🔵 colmat 23.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.38851 ± 0.0191895 (W 0.215242) | 6.83489 ± 0.081492 (W 0.128077) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.05252 ± 0.00833712 (W 0.022726) | 15.7803 ± 0.0765042 (W 0.0423808) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.87107 ± 0.00674325 (W 0.0585647) | 4.85865 ± 0.0102635 (W 0.0151633) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051278 ± 0.00038 (W 0.000468162) | 1.08412 ± 0.00985854 (W 0.254038) | - | 🔵 colmat 21.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.126786 ± 0.000524039 (W 0.000596255) | 0.226123 ± 0.00160828 (W 0.0084457) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.274561 ± 0.00624403 (W 0.00287246) | 0.598828 ± 0.00119861 (W 0.00187738) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.277855 ± 0.00208306 (W 0.00204208) | 0.344409 ± 0.00459357 (W 0.00416732) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 4.51803 ± 0.0145564 (W 0.00501603) | 6.20976 ± 0.00372991 (W 0.00911192) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.2671 ± 0.0993178 (W 0.0440242) | 21.9748 ± 2.3139 (W 0.108257) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 5.63816 ± 0.0417798 (W 0.0490051) | 19.087 ± 0.092037 (W 0.0380415) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.0027 ± 0.0340113 (W 0.0883208) | 8.2172 ± 0.0286888 (W 0.0173703) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.176215 ± 0.000589967 (W 0.00108159) | 0.30214 ± 0.000200734 (W 0.00153963) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.364628 ± 0.0396386 (W 0.0010754) | 0.690796 ± 0.00126761 (W 0.00611227) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.226033 ± 0.00105012 (W 0.00129218) | 0.246753 ± 0.00109556 (W 0.00141289) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.245202 ± 0.00126304 (W 0.0010806) | 0.264363 ± 0.00157295 (W 0.00220725) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.64604 ± 0.00104935 (W 0.00675132) | 3.40811 ± 0.00449418 (W 0.343942) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.86221 ± 0.00779924 (W 0.00496899) | 3.61012 ± 0.0986731 (W 0.238385) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.12752 ± 0.00592062 (W 0.00885473) | 4.66162 ± 0.115878 (W 0.0155789) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.36274 ± 0.00404916 (W 0.00876258) | 4.87273 ± 0.00510418 (W 0.01069) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.095268 ± 0.000177755 (W 0.000284429) | 0.119817 ± 0.0113309 (W 0.0222172) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.91 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109576 ± 0.000481167 (W 0.000217918) | 0.153067 ± 0.0113481 (W 0.0196429) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.345689 ± 0.00134466 (W 0.00198759) | 0.605721 ± 0.000517385 (W 0.00171149) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.367719 ± 0.000563516 (W 0.00181593) | 0.608671 ± 0.00112441 (W 0.00168669) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 10.9431 ± 0.305705 (W 0.0212353) | 23.8379 ± 0.180673 (W 0.0961073) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 9.99546 ± 0.017414 (W 0.0148116) | 22.6145 ± 0.193759 (W 0.0233437) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6974 ± 0.0237819 (W 0.0108254) | 11.6781 ± 0.0274848 (W 0.0164425) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.6335 ± 0.0116792 (W 0.0134259) | 11.523 ± 0.0249265 (W 0.00816499) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.33834 ± 0.00151269 (W 0.0014762) | 0.801314 ± 0.000851241 (W 0.00254087) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.342069 ± 0.00184716 (W 0.00143511) | 0.795186 ± 0.000848481 (W 0.00297586) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.288804 ± 0.000760929 (W 0.00130443) | 0.614913 ± 0.00285606 (W 0.00392987) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.31833 ± 0.00222213 (W 0.002645) | 0.311802 ± 0.000982913 (W 0.00273949) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.68469 ± 0.0171799 (W 0.00364921) | 38.6203 ± 0.351561 (W 7.10742) | - | 🔵 colmat 14.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.41399 ± 0.00927134 (W 0.171335) | 10.6362 ± 3.14092 (W 0.759773) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.09228 ± 0.00469312 (W 0.035632) | 21.6422 ± 0.0413486 (W 0.0865144) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.00299 ± 0.0709772 (W 0.0192708) | 9.00623 ± 0.0296614 (W 0.027407) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.115388 ± 0.000371274 (W 0.00136865) | 1.22962 ± 0.291294 (W 0.289586) | - | 🔵 colmat 10.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.189566 ± 0.000585222 (W 0.00114475) | 0.274591 ± 0.0459057 (W 0.0200609) | - | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/256x4096`, `lu/4096x256`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, rect

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.425896 ± 0.00292015 (W 0.00155481) | 0.876422 ± 0.0030632 (W 0.00692272) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.447896 ± 0.00249856 (W 0.0016644) | 0.667039 ± 0.00173739 (W 0.00232783) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1` | 9.31865 ± 0.0153752 (W 0.0122778) | 11.4338 ± 0.0582488 (W 0.0074434) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.5628 ± 0.0158752 (W 0.017045) | 30.28 ± 2.78406 (W 0.0965206) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 11.629 ± 0.00275997 (W 0.0265747) | 32.7805 ± 0.0255845 (W 0.0526355) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.1483 ± 0.070594 (W 0.0421469) | 17.7908 ± 0.0270979 (W 0.0178917) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.260352 ± 0.000610765 (W 0.00116979) | 0.569532 ± 0.000792465 (W 0.00237455) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.417357 ± 0.0219706 (W 0.00243011) | 0.947131 ± 0.00730266 (W 0.00298159) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/256x4096`, `full_piv_lu/4096x256`, `full_piv_lu/64x1024`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `a5295a04167f058429b92d047168e0f8ea4c0345`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `8e9b3404b5af6c915b0f43ce7e40a4011cd727c42d105b58fecc62414b6492d0`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes rect --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridrect-4t-r1-j10280 --job-id 10280 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T013741Z-p378.1-516-after-gridrect-4t-r1-j10280/`

**What was measured**

The `colmat-rs#516 lu/full_piv_lu/solve 4T/8T declared grid, order f and c, four native dtypes, ABBA 3 rounds` workload, declared in `benchmarks/suites/p378-516-grid.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2943961.188 kHz, median 2970473.5 kHz; max 43.75 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 1180 sample(s))  **WARNING: run0-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-rect-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (60 sample(s) across 3 cell(s); recorded; run kept).**
</details>

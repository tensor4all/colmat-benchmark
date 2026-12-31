# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T00:43:07.060609Z`
- colmat (fork, measured) commit: `460d103b6dafff60850a99233decaecf7a1550cf`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.06%, worst 20.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 23 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.63%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049868 ± 0.000315262 (W 0.000551482) | 0.072377 ± 0.00228728 (W 0.00158983) | 0.078177 ± 8.02517e-05 (W 0.000194906) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.056999 ± 0.000392029 (W 0.000334321) | 0.082197 ± 0.00151702 (W 0.00279027) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.188734 ± 0.000407717 (W 0.00132622) | 0.389468 ± 0.00539361 (W 0.0111607) | 0.239132 ± 0.000993452 (W 0.00178486) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.376458 ± 0.0015366 (W 0.0066447) | 0.403597 ± 0.00903064 (W 0.00615437) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00376 ± 4.58258e-05 (W 5.38071e-05) | 0.00398 ± 9.53939e-05 (W 3.1305e-05) | 0.00484 ± 8.02081e-05 (W 7.67346e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.77 of the difference) | 🔵 colmat 1.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00474 ± 2e-05 (W 5.11488e-05) | 0.0048 ± 4.39356e-05 (W 6.72993e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.783116 ± 0.00331402 (W 0.00309781) | 1.80777 ± 0.0484399 (W 0.0619161) | 1.16453 ± 0.00164178 (W 0.00309343) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.59276 ± 0.0174952 (W 0.00611217) | 1.85398 ± 0.0307708 (W 0.045074) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01427 ± 7.50555e-05 (W 0.000164661) | 0.01634 ± 0.000530764 (W 0.000566939) | 0.018409 ± 0.000111505 (W 6.73446e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01657 ± 9.17624e-05 (W 0.000125373) | 0.018969 ± 4.50925e-05 (W 0.000725522) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02699 ± 7.25971e-05 (W 0.000256613) | 0.035899 ± 0.00114325 (W 0.00108246) | 0.040589 ± 0.000150444 (W 0.000123621) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.031899 ± 0.000164418 (W 0.000254165) | 0.045548 ± 0.000743034 (W 0.00158797) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.185665 ± 0.00217547 (W 0.000623193) | 0.200004 ± 0.00127624 (W 0.000668653) | 0.894412 ± 0.00496395 (W 0.0035348) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 4.82× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.186054 ± 0.00152946 (W 0.000899175) | 0.190784 ± 0.00109089 (W 0.00157526) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.713537 ± 0.00513156 (W 0.00383879) | 1.85715 ± 0.00276234 (W 0.00493913) | 9.67629 ± 0.000920609 (W 0.00776856) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 13.56× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.855813 ± 0.00734083 (W 0.00302758) | 1.75332 ± 0.00987471 (W 0.00292332) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00643 ± 0.000102144 (W 4.53784e-05) | 0.00581 ± 0.000159478 (W 2.94313e-05) | 0.014449 ± 0.000107612 (W 4.62093e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00748 ± 1.00167e-05 (W 5.17127e-05) | 0.00696 ± 0.000152207 (W 8.91022e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.3628 ± 0.00923645 (W 0.00524629) | 10.452 ± 0.0183079 (W 0.0145998) | 428.759 ± 3.23068 (W 0.584077) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 127.50× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.85514 ± 0.0108759 (W 0.0114144) | 9.7809 ± 0.0480541 (W 0.0139834) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.0295 ± 0.000130679 (W 7.07693e-05) | 0.027689 ± 5.50757e-05 (W 5.76645e-05) | 0.096117 ± 0.000168028 (W 0.000105499) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 3.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031829 ± 0.000111355 (W 0.000142021) | 0.030169 ± 8.0829e-05 (W 0.000137932) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099047 ± 0.00092367 (W 0.000395447) | 0.079597 ± 0.000231805 (W 7.18422e-05) | 0.30883 ± 0.000613873 (W 0.000766693) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 3.12× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.109447 ± 0.00165083 (W 0.00166644) | 0.087277 ± 0.000170823 (W 0.00149011) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047339 ± 0.000276827 (W 0.000268742) | 0.071528 ± 0.0014551 (W 0.00234372) | 0.062778 ± 0.000411461 (W 0.000312274) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057468 ± 0.000220681 (W 0.000333504) | 0.078118 ± 0.000631934 (W 0.00184422) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164415 ± 0.000306769 (W 0.00139628) | 0.330509 ± 0.0061498 (W 0.00549038) | 0.228952 ± 0.00127025 (W 0.00140717) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.375808 ± 0.00273128 (W 0.00296301) | 0.360098 ± 0.00303904 (W 0.0110432) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00432 ± 2e-05 (W 5.10901e-05) | 0.00448 ± 3.21455e-05 (W 2.70185e-05) | 0.004899 ± 4.52806e-05 (W 3.97894e-05) | · | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00544 ± 2.64575e-05 (W 6.42651e-05) | 0.00528 ± 2.08167e-05 (W 2.90551e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.682148 ± 0.00656796 (W 0.00281366) | 1.60545 ± 0.0423128 (W 0.0685651) | 1.14033 ± 0.00609652 (W 0.0024709) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.54448 ± 0.0101983 (W 0.00710927) | 1.67104 ± 0.0301992 (W 0.0353069) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01515 ± 7.0946e-05 (W 8.39065e-05) | 0.016419 ± 4.12351e-05 (W 0.00031524) | 0.018089 ± 0.000120139 (W 0.000109281) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01776 ± 0.000126361 (W 0.0001677) | 0.01914 ± 0.000225515 (W 0.000594749) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029009 ± 0.000155027 (W 0.000170792) | 0.035239 ± 0.000147309 (W 0.000306335) | 0.040799 ± 0.000176918 (W 8.53768e-05) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040769 ± 0.00135677 (W 0.0016542) | 0.044449 ± 0.000364509 (W 0.00158465) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074678 ± 0.00133966 (W 0.00114377) | 0.178085 ± 0.000686717 (W 0.00291167) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070748 ± 0.000942037 (W 0.000480527) | 0.096087 ± 0.00172218 (W 0.00266668) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.238583 ± 0.000845056 (W 0.00056691) | 1.54356 ± 0.00973088 (W 0.00965928) | - | 🔵 colmat 6.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.435946 ± 0.00869951 (W 0.00257469) | 0.497975 ± 0.0330789 (W 0.00609332) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.004589 ± 4.38216e-05 (W 3.70702e-05) | 0.005259 ± 4.07063e-05 (W 2.64045e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005799 ± 4.2194e-05 (W 3.56258e-05) | 0.005069 ± 9.62306e-05 (W 0.000113138) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.97382 ± 0.000900272 (W 0.00253421) | 9.59816 ± 0.252651 (W 0.296648) | - | 🔵 colmat 9.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.86131 ± 0.0234351 (W 0.00897761) | 3.91751 ± 0.0596743 (W 0.0433406) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.0177 ± 0.000182237 (W 0.000251456) | 0.023739 ± 0.000103523 (W 0.000382546) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.02024 ± 1.76163e-05 (W 8.91532e-05) | 0.01956 ± 0.000205208 (W 0.000728858) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042889 ± 0.000217025 (W 0.000819014) | 0.057628 ± 0.000122202 (W 0.000689871) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040268 ± 9.51332e-05 (W 0.000225806) | 0.047238 ± 0.000501648 (W 0.00157257) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.180564 ± 0.0104783 (W 0.00115631) | 0.205243 ± 0.000957281 (W 0.00157526) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201034 ± 0.000842922 (W 0.00147473) | 0.209103 ± 0.00113518 (W 0.000955012) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.755896 ± 0.00245506 (W 0.00310033) | 2.05159 ± 0.00375074 (W 0.00574269) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.911911 ± 0.00721779 (W 0.00399722) | 1.8406 ± 0.00408412 (W 0.00625219) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006779 ± 0.000106209 (W 4.22883e-05) | 0.005789 ± 2.0502e-05 (W 3.35291e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008689 ± 3.06649e-05 (W 6.93635e-05) | 0.007 ± 7.49689e-05 (W 7.84168e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.52642 ± 0.00959757 (W 0.0063649) | 12.2533 ± 0.0615338 (W 0.0320936) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.10467 ± 0.0516543 (W 0.00994328) | 13.0928 ± 0.021251 (W 0.0520646) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029909 ± 0.000300056 (W 7.4364e-05) | 0.028179 ± 0.000210079 (W 3.82126e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035619 ± 0.000165025 (W 5.68085e-05) | 0.030809 ± 0.000410731 (W 9.96504e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098877 ± 0.000758705 (W 0.000566928) | 0.080508 ± 0.00056986 (W 0.000191349) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.117326 ± 0.00109882 (W 0.000885811) | 0.088487 ± 0.000190875 (W 0.0015438) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053128 ± 0.000471204 (W 0.000925232) | 0.141596 ± 0.0011329 (W 0.00176622) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071747 ± 0.000164986 (W 0.0002245) | 0.093607 ± 0.00159863 (W 0.00268938) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230123 ± 0.00136011 (W 0.000754099) | 1.09874 ± 0.0187139 (W 0.0267781) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.269301 ± 0.00319619 (W 0.00176605) | 0.460115 ± 0.00641202 (W 0.00525833) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004879 ± 4.95008e-05 (W 1.88202e-05) | 0.00567 ± 2.08167e-05 (W 3.91306e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00667 ± 7.93725e-05 (W 6.72176e-05) | 0.00558 ± 3.05505e-05 (W 0.000114978) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.905132 ± 0.00205788 (W 0.00295341) | 7.19162 ± 0.474585 (W 0.189699) | - | 🔵 colmat 7.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.0763 ± 0.00640527 (W 0.00798079) | 3.69085 ± 0.0695989 (W 0.0408259) | - | 🔵 colmat 3.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.016769 ± 0.000255069 (W 0.000215359) | 0.024969 ± 0.000108167 (W 0.000600949) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022049 ± 0.000173877 (W 8.01199e-05) | 0.020119 ± 0.000144777 (W 0.00076854) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034779 ± 0.00036074 (W 0.000620846) | 0.055418 ± 0.000998588 (W 0.000490414) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049028 ± 0.000134389 (W 0.000279092) | 0.045478 ± 8.88819e-05 (W 0.0013957) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.109716 ± 0.000456958 (W 0.000703325) | 0.146155 ± 0.00200301 (W 0.0025599) | 0.115256 ± 0.000800396 (W 0.000813702) | 🔵 colmat 1.33× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.201294 ± 0.00153001 (W 0.00133754) | 0.160135 ± 0.00169471 (W 0.00380822) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.427206 ± 0.00268647 (W 0.00200525) | 0.718118 ± 0.0053764 (W 0.0104689) | 0.563662 ± 0.00226396 (W 0.00159022) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.824145 ± 0.00396121 (W 0.00340687) | 0.777686 ± 0.0124039 (W 0.00716997) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00833 ± 6.08276e-05 (W 4.71169e-05) | 0.00672 ± 9.86577e-05 (W 1.91364e-05) | 0.006909 ± 6.67108e-05 (W 6.68446e-05) | 🔴 colmat 1.24× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009689 ± 9.50438e-06 (W 7.77702e-05) | 0.007839 ± 0.000110907 (W 0.000113258) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.9694 ± 0.00476272 (W 0.00168391) | 3.04085 ± 0.0340331 (W 0.0575485) | 2.2293 ± 0.00211911 (W 0.00439531) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.43736 ± 0.00353474 (W 0.00485176) | 3.21992 ± 0.0218285 (W 0.0722018) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.030239 ± 0.000132035 (W 0.000165529) | 0.026729 ± 0.000135769 (W 0.00015054) | 0.030089 ± 0.000121244 (W 5.11859e-05) | 🔴 colmat 1.13× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034528 ± 0.000292775 (W 0.000383261) | 0.03017 ± 9.66454e-05 (W 0.000183929) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061408 ± 0.000273008 (W 0.000302324) | 0.068698 ± 0.000419047 (W 0.000777164) | 0.076827 ± 0.000185976 (W 0.000121808) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.106837 ± 0.000480139 (W 0.000880555) | 0.076557 ± 0.00124988 (W 0.000629292) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.265981 ± 0.000305707 (W 0.00118302) | 0.487695 ± 0.0010656 (W 0.00360367) | 13.7095 ± 0.00403776 (W 0.0112539) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 51.54× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.348769 ± 0.00182226 (W 0.00282803) | 0.491075 ± 0.00181502 (W 0.00227191) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.12735 ± 0.00449762 (W 0.00298561) | 3.92852 ± 0.0527199 (W 0.0050608) | 109.435 ± 0.922403 (W 0.0649628) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 97.07× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.51387 ± 0.00732593 (W 0.00477156) | 3.87909 ± 0.0279142 (W 0.00379509) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010389 ± 5.51392e-05 (W 4.98227e-05) | 0.00929 ± 8.18535e-05 (W 3.6169e-05) | 0.080518 ± 0.00055639 (W 4.18246e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 7.75× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011689 ± 0.000118731 (W 7.00942e-05) | 0.010589 ± 0.000156845 (W 7.58499e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.68458 ± 0.0190918 (W 0.0051092) | 17.268 ± 0.454015 (W 0.0287104) | 910.151 ± 32.9759 (W 1.31279) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 136.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.85839 ± 0.00983113 (W 0.0125694) | 16.3501 ± 0.087867 (W 0.0224462) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067548 ± 9.16515e-05 (W 0.000314611) | 0.056249 ± 0.000161401 (W 0.000941692) | 1.67916 ± 0.000610369 (W 0.00334759) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.86× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071187 ± 0.000275137 (W 0.000380212) | 0.059388 ± 0.000175214 (W 0.000157321) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167175 ± 0.00202079 (W 0.000770361) | 0.170994 ± 0.000440636 (W 0.00109781) | 5.73608 ± 0.00600247 (W 0.00984468) | · | 🔵 colmat 34.31× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.210674 ± 0.00117115 (W 0.00190387) | 0.174684 ± 0.000164621 (W 0.000842329) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109027 ± 0.00132349 (W 0.0004186) | 0.135766 ± 0.000713933 (W 0.00222894) | 0.114507 ± 0.00050899 (W 0.000332557) | 🔵 colmat 1.25× faster than `faer` | · |  |
| `solve/n128/b1 [api-inclusive]` | 0.200224 ± 0.000707672 (W 0.00208584) | 0.154005 ± 0.000380802 (W 0.00175266) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.411527 ± 0.00142011 (W 0.00140061) | 0.599761 ± 0.00123872 (W 0.0107987) | 0.563082 ± 0.00145476 (W 0.00239572) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.822515 ± 0.00226431 (W 0.00665406) | 0.703558 ± 0.0108441 (W 0.0117241) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00901 ± 1e-05 (W 3.08269e-05) | 0.00719 ± 0.000124808 (W 3.79236e-05) | 0.007609 ± 2.52389e-05 (W 3.66906e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010559 ± 6.76782e-05 (W 4.04512e-05) | 0.008739 ± 1.00167e-05 (W 5.35938e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.90594 ± 0.00109692 (W 0.00486355) | 2.78631 ± 0.03947 (W 0.0491808) | 2.24067 ± 0.00154357 (W 0.00334415) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.39145 ± 0.00324459 (W 0.00491581) | 3.01499 ± 0.0233014 (W 0.0600156) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.031359 ± 2.08167e-05 (W 0.000137405) | 0.02842 ± 0.000407575 (W 0.000158524) | 0.032559 ± 3.4641e-05 (W 5.78792e-05) | 🔴 colmat 1.10× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035329 ± 8.14269e-05 (W 0.000187123) | 0.031599 ± 0.00012897 (W 6.36396e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062228 ± 0.000269072 (W 0.000581137) | 0.070457 ± 0.000125301 (W 0.00110155) | 0.082117 ± 0.000120611 (W 0.000148217) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.106186 ± 0.000505065 (W 0.00151834) | 0.077568 ± 0.000786611 (W 0.00139061) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131976 ± 0.00078373 (W 0.00144769) | 0.369748 ± 0.00334827 (W 0.0035391) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217643 ± 0.00141001 (W 0.00139298) | 0.182224 ± 0.000936609 (W 0.00102039) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.472335 ± 0.000311929 (W 0.00225949) | 2.73625 ± 0.0662575 (W 0.0799488) | - | 🔵 colmat 5.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.907511 ± 0.00418378 (W 0.00172821) | 1.23278 ± 0.125862 (W 0.0179557) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00933 ± 3.25115e-05 (W 5.28706e-05) | 0.0071 ± 3.4641e-05 (W 4.11971e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010959 ± 7.9689e-05 (W 5.41969e-05) | 0.00783 ± 3.60555e-05 (W 0.000124793) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.13179 ± 0.00702269 (W 0.00390242) | 10.828 ± 0.180175 (W 0.377567) | - | 🔵 colmat 5.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.74434 ± 0.0135167 (W 0.00422359) | 5.02671 ± 0.0605972 (W 0.0359655) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.037228 ± 0.000187609 (W 0.000290004) | 0.032629 ± 0.000465439 (W 0.000372626) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038429 ± 0.000252389 (W 0.000164737) | 0.031439 ± 2e-05 (W 0.000219386) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.079447 ± 0.00100246 (W 0.000851973) | 0.080448 ± 0.000629762 (W 0.00109497) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119386 ± 0.000655057 (W 0.00114591) | 0.076758 ± 0.00148162 (W 0.0016243) | - | 🔴 colmat 1.56× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.258802 ± 0.000632677 (W 0.00108593) | 0.517653 ± 0.00167003 (W 0.00403133) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.367428 ± 0.00169054 (W 0.00282814) | 0.510534 ± 0.0016376 (W 0.00294069) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19044 ± 0.0054245 (W 0.00391698) | 4.23247 ± 0.0287232 (W 0.00545578) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.58165 ± 0.00772325 (W 0.00594969) | 4.2188 ± 0.0334183 (W 0.00657848) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010169 ± 0.000160531 (W 3.32611e-05) | 0.0093 ± 7.0946e-05 (W 3.66783e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01317 ± 6.80686e-05 (W 8.92709e-05) | 0.01057 ± 0.000148863 (W 7.51086e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.88998 ± 0.0492948 (W 0.00565865) | 18.7714 ± 0.013753 (W 0.026398) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.19766 ± 0.0452739 (W 0.015365) | 19.5108 ± 0.336831 (W 0.286159) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.065018 ± 0.000407799 (W 0.000389679) | 0.056118 ± 0.000117758 (W 0.000139643) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076768 ± 0.000422177 (W 0.000451486) | 0.060749 ± 0.000264172 (W 0.000144395) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163045 ± 0.00118534 (W 0.000955059) | 0.171344 ± 0.000530535 (W 0.000768224) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.222903 ± 0.00168669 (W 0.00187539) | 0.176685 ± 0.00031628 (W 0.00105615) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.110656 ± 0.000618633 (W 0.000407732) | 0.255902 ± 0.000802247 (W 0.00272239) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.140326 ± 0.000324726 (W 0.000334288) | 0.177064 ± 0.0010437 (W 0.00170923) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.475045 ± 0.00401729 (W 0.00117395) | 2.132 ± 0.0197122 (W 0.0380394) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.557702 ± 0.00156091 (W 0.0014661) | 1.13943 ± 0.00296913 (W 0.00842555) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00949 ± 6.76782e-05 (W 4.58498e-05) | 0.00788 ± 0.000140524 (W 0.000110852) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012049 ± 1.00167e-05 (W 4.18127e-05) | 0.00883 ± 5.7735e-06 (W 9.6126e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.14447 ± 0.0219949 (W 0.00587804) | 8.56938 ± 0.103743 (W 0.285186) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.80525 ± 0.00509974 (W 0.017299) | 4.86131 ± 0.0539739 (W 0.0653227) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033169 ± 0.000445309 (W 0.000204988) | 0.033459 ± 0.000240901 (W 0.000378061) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040409 ± 0.000359212 (W 0.000130722) | 0.032699 ± 0.000190088 (W 0.000174442) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067588 ± 0.000405257 (W 0.00134914) | 0.080887 ± 0.00070739 (W 0.000866056) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080468 ± 0.000630933 (W 0.000250578) | 0.080538 ± 0.0008564 (W 0.000941117) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.040319 ± 0.000571781 (W 0.000343253) | 0.065608 ± 0.000372693 (W 0.00119177) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043859 ± 0.000306105 (W 0.000316666) | 0.072478 ± 0.00166563 (W 0.00123692) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129186 ± 0.000510686 (W 0.00086213) | 0.287771 ± 0.00131842 (W 0.00637567) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222263 ± 0.00101436 (W 0.0013825) | 0.3114 ± 0.00420949 (W 0.00521549) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00337 ± 4.72582e-05 (W 3.74166e-05) | 0.00365 ± 1.52753e-05 (W 2.70037e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0043 ± 1.52753e-05 (W 4.11485e-05) | 0.00447 ± 0.000104403 (W 8.82904e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.542703 ± 0.00177015 (W 0.00216952) | 1.17023 ± 0.00485615 (W 0.0453695) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.935791 ± 0.00868436 (W 0.00521765) | 1.25474 ± 0.00730026 (W 0.0425211) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01153 ± 7.02377e-05 (W 0.000110423) | 0.01407 ± 0.0001395 (W 0.000467722) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013159 ± 3.64737e-05 (W 0.000163338) | 0.01603 ± 0.000178858 (W 0.000486161) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02355 ± 0.000150766 (W 0.000260521) | 0.033489 ± 9.29157e-05 (W 0.000559303) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026639 ± 0.000164794 (W 8.97898e-05) | 0.036818 ± 0.000455496 (W 0.000478335) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134246 ± 0.000298581 (W 0.000330621) | 0.121846 ± 5.03322e-05 (W 0.00022924) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.138956 ± 0.000872233 (W 0.000770488) | 0.127256 ± 0.0013509 (W 0.000492159) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.536803 ± 0.00393215 (W 0.00252543) | 0.820145 ± 0.00398495 (W 0.00513482) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.601211 ± 0.00446419 (W 0.00116066) | 0.771666 ± 0.000805067 (W 0.0198849) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006449 ± 4.33628e-05 (W 1.9652e-05) | 0.00557 ± 3.21455e-05 (W 2.33067e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00733 ± 1.1547e-05 (W 7.30425e-05) | 0.00647 ± 2.3094e-05 (W 6.35232e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.15836 ± 0.00234509 (W 0.00914092) | 5.90073 ± 0.0275623 (W 0.0103148) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.40846 ± 0.00542448 (W 0.00697623) | 5.6297 ± 0.0116836 (W 0.00587911) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.023969 ± 0.00061818 (W 5.78386e-05) | 0.022509 ± 3.00056e-05 (W 5.83112e-05) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025649 ± 9.0185e-05 (W 0.000103466) | 0.024329 ± 0.000105357 (W 0.000118698) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059788 ± 0.000646297 (W 0.000989165) | 0.055698 ± 0.000166694 (W 0.000763588) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061488 ± 8.55395e-05 (W 8.74643e-05) | 0.058989 ± 0.000360417 (W 0.000114683) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040609 ± 0.00025268 (W 0.000238906) | 0.062808 ± 0.000772161 (W 0.000549472) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.046009 ± 0.000239813 (W 0.000579768) | 0.068268 ± 0.000289885 (W 0.000706774) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.122796 ± 0.000654319 (W 0.000966064) | 0.271982 ± 0.00162862 (W 0.00543804) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221563 ± 0.000682227 (W 0.00107394) | 0.290751 ± 0.00342885 (W 0.00325528) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0041 ± 3.21455e-05 (W 2.51237e-05) | 0.00405 ± 2e-05 (W 3.04828e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 1.09697e-05 (W 3.937e-05) | 0.005 ± 6.94286e-05 (W 0.000124817) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.482105 ± 0.00275921 (W 0.00341213) | 1.08105 ± 0.0153088 (W 0.0399252) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.920381 ± 0.00598052 (W 0.00360127) | 1.19324 ± 0.0358874 (W 0.0337999) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01211 ± 4.00042e-05 (W 9.27216e-05) | 0.01472 ± 0.000195986 (W 0.000307576) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.014099 ± 9.17987e-05 (W 8.56639e-05) | 0.01644 ± 0.000108167 (W 0.000616541) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024849 ± 0.000156558 (W 0.00028621) | 0.032659 ± 0.000196554 (W 0.000316938) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028029 ± 4.04145e-05 (W 0.000188733) | 0.036489 ± 0.000215423 (W 0.00038425) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056019 ± 0.00118407 (W 0.00139085) | 0.114387 ± 0.000554275 (W 0.00121371) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059308 ± 0.000329379 (W 0.000354893) | 0.076657 ± 0.0011563 (W 0.000963622) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.182754 ± 0.000102632 (W 0.00152434) | 0.941511 ± 0.00710684 (W 0.02872) | - | 🔵 colmat 5.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.288531 ± 0.00193273 (W 0.00280098) | 0.376008 ± 0.0034318 (W 0.00502677) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00428 ± 2e-05 (W 3.76855e-05) | 0.00507 ± 1.1547e-05 (W 2.58302e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00559 ± 7.37111e-05 (W 5.9466e-05) | 0.00473 ± 9.48174e-05 (W 0.00011242) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.686068 ± 0.00133715 (W 0.00324775) | 5.12573 ± 0.149308 (W 0.115746) | - | 🔵 colmat 7.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.21206 ± 0.00336963 (W 0.00404462) | 1.89308 ± 0.054641 (W 0.0419306) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.013039 ± 7.50355e-05 (W 5.18681e-05) | 0.02305 ± 0.00027324 (W 0.00025502) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01738 ± 7e-05 (W 0.000113403) | 0.01699 ± 6.62596e-05 (W 0.000114727) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035039 ± 0.000545008 (W 0.00045938) | 0.057988 ± 0.000311341 (W 0.000487699) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036519 ± 6.96443e-05 (W 0.000147683) | 0.039119 ± 0.000269506 (W 0.000550217) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132355 ± 0.00161543 (W 0.00050316) | 0.123296 ± 0.000810827 (W 0.000852485) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.156695 ± 0.000449778 (W 0.000704471) | 0.132696 ± 0.000565184 (W 0.000672815) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.593132 ± 0.00220385 (W 0.00257083) | 0.865412 ± 0.00752187 (W 0.00619409) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.673059 ± 0.00533262 (W 0.00274244) | 0.838743 ± 0.00127105 (W 0.00561147) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00688 ± 4.20357e-05 (W 2.66308e-05) | 0.00558 ± 5.47449e-05 (W 3.08221e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00863 ± 7.81025e-05 (W 4.69808e-05) | 0.00663 ± 5.85947e-05 (W 5.96842e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.35483 ± 0.0353749 (W 0.00608788) | 6.85658 ± 0.0205757 (W 0.016196) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.6961 ± 0.00129631 (W 0.00589383) | 6.38397 ± 0.131812 (W 0.01693) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025929 ± 6.80686e-05 (W 3.83823e-05) | 0.022569 ± 3.05505e-05 (W 4.98929e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030039 ± 3.56417e-05 (W 6.67083e-05) | 0.025109 ± 8.5049e-05 (W 0.000109395) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062908 ± 0.000147986 (W 8.56154e-05) | 0.055938 ± 0.000365965 (W 7.91214e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071328 ± 0.000311823 (W 7.41768e-05) | 0.060518 ± 0.00107379 (W 0.000134052) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045518 ± 0.000283691 (W 0.000549034) | 0.109367 ± 0.00174691 (W 0.00124099) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063018 ± 0.000300721 (W 0.000254106) | 0.074078 ± 0.00206413 (W 0.000719045) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.175874 ± 0.000635531 (W 0.00117506) | 0.688128 ± 0.0111994 (W 0.0115679) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212123 ± 0.000492375 (W 0.000697086) | 0.357929 ± 0.00499684 (W 0.00417935) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004919 ± 3.01164e-05 (W 3.28207e-05) | 0.005619 ± 6.08276e-06 (W 3.26221e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006599 ± 3.61985e-05 (W 3.79513e-05) | 0.005399 ± 0.000141139 (W 8.53475e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.681248 ± 0.00271734 (W 0.00461782) | 4.04774 ± 0.0516335 (W 0.101469) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.847853 ± 0.00358266 (W 0.00391571) | 1.84451 ± 0.168253 (W 0.0370112) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.01295 ± 6.22923e-05 (W 5.61097e-05) | 0.023769 ± 0.000352751 (W 0.000391459) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018549 ± 6.55744e-05 (W 0.000106959) | 0.017609 ± 9.06661e-05 (W 0.000464769) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029009 ± 0.00084664 (W 0.00056132) | 0.056079 ± 0.000761564 (W 0.000368285) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.038528 ± 0.000155017 (W 0.000148533) | 0.038418 ± 5.63057e-05 (W 0.000617544) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076477 ± 0.000518379 (W 0.000388275) | 0.100207 ± 0.000256028 (W 0.00152601) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082927 ± 0.000467582 (W 0.000294271) | 0.109777 ± 0.0012429 (W 0.0013843) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.290771 ± 0.00117205 (W 0.00149374) | 0.436857 ± 0.00472125 (W 0.00923185) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.479205 ± 0.000969484 (W 0.00190638) | 0.478795 ± 0.00509772 (W 0.00982524) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00629 ± 4e-05 (W 0.000100718) | 0.0054 ± 1.1547e-05 (W 4.7373e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0074 ± 5.45008e-05 (W 9.68463e-05) | 0.0064 ± 4.2194e-05 (W 3.44558e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.31717 ± 0.00433165 (W 0.00451294) | 1.9822 ± 0.0397233 (W 0.0425327) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.10174 ± 0.0111363 (W 0.00492239) | 2.03033 ± 0.0335268 (W 0.0345911) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02179 ± 0.000139644 (W 0.000100231) | 0.021879 ± 1.48436e-05 (W 0.00050034) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02417 ± 5.80259e-05 (W 0.000138727) | 0.02484 ± 0.000267564 (W 0.000197568) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045638 ± 0.000162973 (W 0.000903899) | 0.050118 ± 0.000549682 (W 0.000989349) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056549 ± 0.000894908 (W 0.000276223) | 0.060378 ± 0.000560744 (W 0.0010251) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.207403 ± 0.000972881 (W 0.000965081) | 0.231293 ± 0.000513907 (W 0.00136719) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.209453 ± 0.00121253 (W 0.00177185) | 0.236913 ± 0.000585978 (W 0.00085046) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.771795 ± 0.00128155 (W 0.00183174) | 2.06529 ± 0.00625476 (W 0.00631478) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.935901 ± 0.00410665 (W 0.00249666) | 2.06319 ± 0.00209956 (W 0.00525764) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.008449 ± 8.07486e-05 (W 2.26782e-05) | 0.00702 ± 2.64575e-05 (W 4.77828e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009519 ± 6.45523e-05 (W 3.46006e-05) | 0.00806 ± 2.51661e-05 (W 4.25229e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.79702 ± 0.00888281 (W 0.00665875) | 11.333 ± 0.021174 (W 0.0194759) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.46837 ± 0.00777904 (W 0.00333312) | 11.0694 ± 0.0357561 (W 0.0285313) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037859 ± 3.99625e-05 (W 4.61216e-05) | 0.034628 ± 8.63153e-05 (W 5.85662e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040219 ± 0.000115902 (W 8.54178e-05) | 0.037049 ± 3.72872e-05 (W 6.62359e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.117496 ± 0.000603075 (W 0.000418378) | 0.099537 ± 8.79223e-05 (W 9.01454e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127416 ± 0.000542801 (W 0.00180338) | 0.107507 ± 0.00012434 (W 0.00147699) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073577 ± 0.00061265 (W 0.00020205) | 0.099717 ± 0.00122198 (W 0.00194481) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.083397 ± 0.000253246 (W 0.000345862) | 0.107816 ± 0.00170629 (W 0.000841854) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.265071 ± 0.000772936 (W 0.00183475) | 0.404317 ± 0.00959961 (W 0.00789451) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30863 ± 0.000601083 (W 0.00189787) | 0.441846 ± 0.00317506 (W 0.00315197) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00699 ± 7.60723e-05 (W 4.96105e-05) | 0.00627 ± 2.04206e-05 (W 4.37287e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00815 ± 1.95021e-05 (W 7.22309e-05) | 0.00703 ± 2.3094e-05 (W 4.57296e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.1798 ± 0.00509571 (W 0.00379427) | 1.69795 ± 0.0168918 (W 0.026807) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.03602 ± 0.00834039 (W 0.00238071) | 1.82808 ± 0.0352554 (W 0.05108) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.023279 ± 0.000111267 (W 9.14341e-05) | 0.022999 ± 0.000109409 (W 0.000354727) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025749 ± 0.000164418 (W 0.00011683) | 0.02618 ± 8.50706e-05 (W 0.000117712) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.046078 ± 0.000196011 (W 0.000214624) | 0.050558 ± 0.000180103 (W 0.000245828) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058948 ± 0.00107482 (W 0.000293164) | 0.060378 ± 0.000240069 (W 0.00157419) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099817 ± 0.00120051 (W 0.000922035) | 0.200403 ± 0.000816493 (W 0.00281188) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100537 ± 0.000648999 (W 0.000323881) | 0.124196 ± 0.000484183 (W 0.00142739) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.348549 ± 0.00170317 (W 0.00134075) | 1.56009 ± 0.029056 (W 0.0400192) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.551123 ± 0.0051046 (W 0.00306813) | 0.563822 ± 0.00391592 (W 0.00605127) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00721 ± 4.72582e-05 (W 4.66283e-05) | 0.006769 ± 2.82902e-05 (W 3.3663e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00868 ± 7e-05 (W 7.76479e-05) | 0.00645 ± 4.04145e-05 (W 0.000166383) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.47406 ± 0.00256772 (W 0.00476835) | 9.85854 ± 0.249319 (W 0.296558) | - | 🔵 colmat 6.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.43297 ± 0.00763042 (W 0.0036848) | 4.06536 ± 0.0325087 (W 0.0528614) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029899 ± 0.00021 (W 0.000475051) | 0.030109 ± 0.000111355 (W 0.000300666) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02884 ± 0.000242199 (W 0.000136118) | 0.025819 ± 0.000208399 (W 0.000651234) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060438 ± 0.000958659 (W 0.000737042) | 0.073348 ± 0.000519798 (W 0.000857755) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.066958 ± 0.000212211 (W 0.00136449) | 0.061788 ± 0.00038515 (W 0.00164273) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.201644 ± 0.00155766 (W 0.00152776) | 0.233953 ± 0.0010887 (W 0.00137027) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.228843 ± 0.0016866 (W 0.00118218) | 0.252362 ± 0.000744468 (W 0.000857421) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.834423 ± 0.00220326 (W 0.0029663) | 2.24742 ± 0.00803228 (W 0.0169252) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01135 ± 0.00247364 (W 0.00210977) | 2.17118 ± 0.0052579 (W 0.00484739) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00823 ± 4.16333e-05 (W 2.53022e-05) | 0.00703 ± 1.58219e-05 (W 6.37989e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010839 ± 8.544e-05 (W 5.18199e-05) | 0.00827 ± 3.52184e-05 (W 0.000115448) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.9809 ± 0.0144413 (W 0.00362028) | 12.9906 ± 0.0642514 (W 0.0117802) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.78054 ± 0.0179242 (W 0.00900048) | 13.202 ± 0.684152 (W 0.0324599) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037439 ± 0.000215019 (W 9.1259e-05) | 0.034679 ± 6.08276e-06 (W 3.53553e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045159 ± 0.000237214 (W 0.000171486) | 0.037869 ± 5.85947e-05 (W 9.60895e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.112957 ± 0.000270463 (W 0.000351258) | 0.099617 ± 0.000199817 (W 0.000687299) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.136536 ± 0.00136447 (W 0.00122107) | 0.108706 ± 0.000177596 (W 0.00146866) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.079317 ± 6.97878e-05 (W 0.000407436) | 0.165414 ± 0.00364771 (W 0.00198822) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.100917 ± 0.000195021 (W 0.000438174) | 0.124956 ± 0.000497896 (W 0.00209554) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.33282 ± 0.000336135 (W 0.00136439) | 1.15433 ± 0.00167687 (W 0.0225109) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.380598 ± 0.00118888 (W 0.00128302) | 0.529104 ± 0.00435363 (W 0.00381945) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00787 ± 5.85947e-05 (W 9.16308e-05) | 0.00737 ± 3.23574e-05 (W 6.52779e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009579 ± 2.51064e-05 (W 7.56915e-05) | 0.00734 ± 2.64575e-05 (W 0.000109864) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.39356 ± 0.00393972 (W 0.00269386) | 7.04704 ± 0.245022 (W 0.208077) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.67138 ± 0.00113808 (W 0.00380186) | 3.83169 ± 0.0342688 (W 0.0219996) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027559 ± 0.000158178 (W 0.000402038) | 0.031439 ± 5.1316e-05 (W 0.000434131) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030579 ± 0.0001823 (W 0.000179388) | 0.027109 ± 0.000100351 (W 0.00013837) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052928 ± 0.000590675 (W 0.000409075) | 0.073128 ± 0.000345977 (W 0.000440212) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067768 ± 0.000297708 (W 0.0016681) | 0.061418 ± 0.000133167 (W 0.000342345) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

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
- measured binary SHA-256: `88b0cb4b5113b998a7ff22fe98bfb0a15584790388db971692d3c73061d654d3`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-4t-r1-j10279 --job-id 10279 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T003228Z-p378.1-516-before-gridsq-4t-r1-j10279/`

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
  - 4T: min 2000000 kHz, mean 2933805.276 kHz, median 2967897.0 kHz; max 39.5 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2365 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (188 sample(s) across 3 cell(s); recorded; run kept).**
</details>

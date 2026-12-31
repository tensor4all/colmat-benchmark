# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T02:18:46.768403Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.04%, worst 28.30% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 27 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049809 ± 0.000304517 (W 0.000514642) | 0.069738 ± 0.00038054 (W 0.00110006) | 0.078518 ± 0.000181596 (W 0.000148924) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057188 ± 0.00021362 (W 0.000539574) | 0.079367 ± 0.000883978 (W 0.000507634) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.174904 ± 0.000684855 (W 0.000850471) | 0.388798 ± 0.0139673 (W 0.0140678) | 0.215443 ± 0.000693765 (W 0.00212434) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.368748 ± 0.00268989 (W 0.0021685) | 0.417637 ± 0.0119339 (W 0.0126904) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.003699 ± 5.50485e-05 (W 5.26232e-05) | 0.00396 ± 6.08276e-06 (W 4.12941e-05) | 0.00472 ± 9.23598e-05 (W 6.47086e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00464 ± 3.66106e-05 (W 2.86217e-05) | 0.00483 ± 1.1547e-05 (W 3.77253e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.642539 ± 0.00511413 (W 0.00427204) | 1.75042 ± 0.0230964 (W 0.0570795) | 0.833264 ± 0.00537098 (W 0.00347044) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.427 ± 0.00213769 (W 0.00296207) | 1.86321 ± 0.0243891 (W 0.029537) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01439 ± 4.93288e-05 (W 0.000117814) | 0.016479 ± 0.000135769 (W 0.000136115) | 0.01835 ± 0.000134536 (W 5.47932e-05) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016649 ± 0.000115659 (W 0.000218425) | 0.0194 ± 0.000206108 (W 0.000140144) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027219 ± 0.00019193 (W 0.000162955) | 0.037779 ± 0.000262177 (W 0.000315091) | 0.040459 ± 0.000161948 (W 0.000120984) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032109 ± 4.04145e-05 (W 0.000172916) | 0.048198 ± 0.000207983 (W 0.00107565) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.189954 ± 0.0113093 (W 0.00104369) | 0.200304 ± 0.000170098 (W 0.00113828) | 0.906413 ± 0.00923957 (W 0.00201177) | · | 🔵 colmat 4.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.214304 ± 0.00167705 (W 0.00135913) | 0.191184 ± 0.000637364 (W 0.0010558) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.698419 ± 0.0012108 (W 0.00215934) | 1.85066 ± 0.00401172 (W 0.00792828) | 9.6401 ± 0.0123862 (W 0.00962674) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 13.80× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.853532 ± 0.00329874 (W 0.00253851) | 1.74814 ± 0.0145666 (W 0.00597223) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00645 ± 2.64575e-05 (W 3.57659e-05) | 0.00585 ± 5.11892e-05 (W 2.79857e-05) | 0.01441 ± 8.56757e-05 (W 4.98327e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007489 ± 3.19427e-05 (W 3.14038e-05) | 0.006939 ± 5.27289e-05 (W 8.6794e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.44819 ± 0.0201049 (W 0.00452158) | 9.7601 ± 0.014175 (W 0.0157483) | 281.211 ± 3.98706 (W 0.0875175) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 114.87× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.10743 ± 0.0092584 (W 0.0195597) | 9.40517 ± 0.0263164 (W 0.0127701) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.02945 ± 9.00019e-05 (W 4.08656e-05) | 0.028699 ± 0.0005866 (W 3.20936e-05) | 0.095637 ± 0.00022942 (W 7.31314e-05) | · | 🔵 colmat 3.25× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031729 ± 6.55744e-05 (W 6.76018e-05) | 0.030159 ± 0.000498932 (W 9.65919e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100467 ± 0.000784942 (W 0.000540468) | 0.085668 ± 0.000277308 (W 0.000152204) | 0.308791 ± 0.000215523 (W 0.00130847) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 3.07× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.112837 ± 0.00194167 (W 0.00118531) | 0.087677 ± 0.000201793 (W 0.00163223) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051619 ± 5.64535e-05 (W 0.000333869) | 0.067717 ± 0.000485445 (W 0.000660961) | 0.089586 ± 0.000952836 (W 0.00102145) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057318 ± 9.75244e-05 (W 0.000399895) | 0.074678 ± 0.000528072 (W 0.000522226) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165425 ± 0.00120381 (W 0.000919986) | 0.313627 ± 0.00116999 (W 0.013341) | 0.23248 ± 0.00167689 (W 0.00219029) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.197924 ± 0.000344327 (W 0.001576) | 0.348245 ± 0.000353653 (W 0.0152017) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004349 ± 3.4356e-05 (W 3.64582e-05) | 0.004229 ± 1.00167e-05 (W 3.11448e-05) | 0.00488 ± 5.1316e-05 (W 3.59611e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00542 ± 4.12351e-05 (W 6.54462e-05) | 0.00526 ± 1.1547e-05 (W 7.14787e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.596601 ± 0.000424396 (W 0.00438113) | 1.45549 ± 0.018181 (W 0.051288) | 0.833085 ± 0.0124799 (W 0.00543778) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 0.725087 ± 0.0010258 (W 0.00222177) | 1.60361 ± 0.0137968 (W 0.045531) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.0151 ± 0.000158904 (W 6.97374e-05) | 0.016599 ± 0.000175784 (W 0.000195962) | 0.017819 ± 0.000194131 (W 4.25359e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017519 ± 0.000103923 (W 0.00014732) | 0.019289 ± 0.000184481 (W 0.000199751) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029199 ± 8.88819e-05 (W 0.000117236) | 0.035959 ± 5.1316e-05 (W 0.00020693) | 0.040509 ± 4.04145e-05 (W 6.10025e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033929 ± 3.05505e-05 (W 0.000155145) | 0.045929 ± 0.000286235 (W 0.000434233) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076377 ± 0.000806918 (W 0.000821773) | 0.176645 ± 0.00124428 (W 0.0014646) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.069838 ± 0.000816021 (W 0.000395834) | 0.092757 ± 0.000598693 (W 0.00108605) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.192394 ± 0.000112947 (W 0.00131) | 1.50695 ± 0.0118527 (W 0.0212529) | - | 🔵 colmat 7.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.428506 ± 0.00474332 (W 0.00236863) | 0.500345 ± 0.00700429 (W 0.0134942) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00469 ± 6.08276e-05 (W 3.64692e-05) | 0.00525 ± 4.72582e-05 (W 3.30787e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005809 ± 2.6839e-05 (W 8.97285e-05) | 0.00496 ± 0.000146118 (W 5.35724e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.742216 ± 0.00165163 (W 0.00342229) | 8.65196 ± 0.192359 (W 0.0667137) | - | 🔵 colmat 11.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.72541 ± 0.0410122 (W 0.00892958) | 3.89682 ± 0.0307212 (W 0.0276756) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01744 ± 0.000141352 (W 0.00026908) | 0.024139 ± 0.000140215 (W 0.000159227) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020059 ± 8.99463e-05 (W 0.00013479) | 0.019979 ± 0.000120029 (W 0.000165497) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042919 ± 0.000747509 (W 0.000617459) | 0.059429 ± 0.000103636 (W 0.000415153) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040328 ± 0.000133929 (W 0.000225072) | 0.049279 ± 0.000106491 (W 0.0016046) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186875 ± 0.00124594 (W 0.00140697) | 0.203654 ± 0.000470567 (W 0.00143052) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.231572 ± 0.00145132 (W 0.00158497) | 0.207123 ± 0.000999248 (W 0.00126641) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.726737 ± 0.00337963 (W 0.00208439) | 2.04113 ± 0.00627604 (W 0.00478725) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.910881 ± 0.00980097 (W 0.00404751) | 1.83156 ± 0.0132573 (W 0.00592319) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00673 ± 6.18897e-05 (W 3.56258e-05) | 0.00587 ± 0.000260097 (W 2.68365e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00851 ± 3.21455e-05 (W 7.02581e-05) | 0.00714 ± 0.000311572 (W 0.000129955) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.37354 ± 0.003575 (W 0.00803726) | 11.6448 ± 0.057804 (W 0.022003) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.3692 ± 0.0283592 (W 0.0155777) | 12.5565 ± 0.768124 (W 0.0280558) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.029949 ± 0.000274955 (W 5.63028e-05) | 0.028389 ± 9.53939e-05 (W 3.21279e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035429 ± 0.000268062 (W 0.000112713) | 0.030659 ± 0.000105987 (W 0.000101735) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099617 ± 0.000391706 (W 0.000613842) | 0.085307 ± 0.000286927 (W 0.000110695) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.121606 ± 0.00144057 (W 0.00132434) | 0.088567 ± 0.000221886 (W 0.000116611) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.060878 ± 0.000548118 (W 0.000458017) | 0.143244 ± 0.000706133 (W 0.00165406) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070927 ± 0.000272666 (W 0.000264518) | 0.090317 ± 0.0001995 (W 0.000708096) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.197404 ± 0.000599134 (W 0.00209003) | 1.10476 ± 0.00604668 (W 0.015912) | - | 🔵 colmat 5.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253282 ± 0.00125101 (W 0.00140688) | 0.454946 ± 0.0297511 (W 0.016195) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00492 ± 3.51188e-05 (W 2.955e-05) | 0.00564 ± 3.05505e-05 (W 3.44413e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00664 ± 1.1547e-05 (W 4.9993e-05) | 0.00553 ± 5.54106e-05 (W 9.9102e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.686258 ± 0.00496439 (W 0.00219225) | 7.11612 ± 0.054621 (W 0.0726596) | - | 🔵 colmat 10.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.944941 ± 0.022273 (W 0.00136677) | 3.61257 ± 0.00972967 (W 0.0438478) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.017159 ± 0.000282135 (W 0.000532905) | 0.025249 ± 0.000313002 (W 0.000164225) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021549 ± 0.000115902 (W 0.000121722) | 0.0202 ± 0.000210801 (W 0.000214756) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034609 ± 0.000180103 (W 0.000406258) | 0.056139 ± 0.000359501 (W 0.000148732) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.042199 ± 8.49137e-05 (W 0.000106194) | 0.046869 ± 0.000169873 (W 0.000281745) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103707 ± 0.000535388 (W 0.000867828) | 0.139576 ± 0.000194844 (W 0.00128728) | 0.122446 ± 0.000305511 (W 0.00117159) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196464 ± 0.00261856 (W 0.00139122) | 0.151015 ± 0.000756907 (W 0.00165979) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.378168 ± 0.000232906 (W 0.0010408) | 0.694778 ± 0.00304742 (W 0.00690423) | 0.441326 ± 0.00283169 (W 0.00230509) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.785995 ± 0.00513325 (W 0.00318498) | 0.745126 ± 0.00482605 (W 0.00585618) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00835 ± 8.66025e-05 (W 4.21936e-05) | 0.00672 ± 6.50641e-05 (W 8.8381e-05) | 0.006849 ± 5.04017e-05 (W 6.76033e-05) | 🔴 colmat 1.24× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0097 ± 2.08167e-05 (W 3.17695e-05) | 0.007979 ± 6.95006e-05 (W 9.97011e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.41409 ± 0.00496652 (W 0.00329841) | 2.45391 ± 0.00348039 (W 0.0256623) | 1.36994 ± 0.0199229 (W 0.00570762) | 🔵 colmat 1.74× faster than `faer` | · |  |
| `lu/n512/b1 [api-inclusive]` | 2.94762 ± 0.0102919 (W 0.00334856) | 2.66913 ± 0.0149237 (W 0.0150115) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031029 ± 0.000200333 (W 0.000136675) | 0.026938 ± 0.000170735 (W 0.000282565) | 0.029888 ± 8.70881e-05 (W 0.000101327) | 🔴 colmat 1.15× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034269 ± 0.000135277 (W 0.000266207) | 0.030148 ± 0.000147751 (W 0.000108048) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060598 ± 0.000196299 (W 0.000367247) | 0.070217 ± 0.00012108 (W 0.000582925) | 0.076847 ± 0.000199149 (W 0.000125379) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107696 ± 0.00190894 (W 0.00110236) | 0.076797 ± 0.000199325 (W 0.000465821) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.277601 ± 0.00234251 (W 0.00100543) | 0.485505 ± 0.0012852 (W 0.00372623) | 13.7392 ± 0.00939274 (W 0.0150268) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 49.49× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.357309 ± 0.000912268 (W 0.00223159) | 0.487665 ± 0.0014746 (W 0.00303839) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.952801 ± 0.0101114 (W 0.00218335) | 3.86957 ± 0.0274727 (W 0.00884946) | 109.864 ± 0.169339 (W 0.0710802) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 115.31× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.34307 ± 0.0064594 (W 0.00349015) | 3.86254 ± 0.0487031 (W 0.00569585) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010299 ± 2.70247e-05 (W 4.72155e-05) | 0.009239 ± 3.66106e-05 (W 3.92709e-05) | 0.080647 ± 0.000121025 (W 4.34661e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 7.83× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01169 ± 2.52389e-05 (W 8.61005e-05) | 0.01046 ± 2.91605e-05 (W 5.11009e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.15729 ± 0.0160434 (W 0.0215652) | 15.4814 ± 0.0455519 (W 0.0222426) | 869.804 ± 22.6102 (W 3.78765) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 209.22× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.55774 ± 0.0120144 (W 0.00385934) | 14.8044 ± 0.301451 (W 0.0261365) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.068188 ± 3.05014e-05 (W 0.000219386) | 0.056678 ± 0.000180093 (W 0.00111706) | 1.67331 ± 0.00269625 (W 0.00191703) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.54× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.072438 ± 0.000370045 (W 0.000376869) | 0.059079 ± 0.000254893 (W 0.000269823) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.172455 ± 0.00195957 (W 0.000795598) | 0.170344 ± 0.00047267 (W 0.000277905) | 5.71958 ± 0.00159115 (W 0.00374123) | · | 🔵 colmat 33.17× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.216983 ± 0.000672632 (W 0.00199091) | 0.173934 ± 0.000336036 (W 0.000464483) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.100937 ± 0.000630006 (W 0.000731354) | 0.130516 ± 0.000810329 (W 0.00121905) | 0.122226 ± 0.00122146 (W 0.00132232) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.196054 ± 0.00153619 (W 0.00159249) | 0.144326 ± 0.000352179 (W 0.00133574) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.359808 ± 0.00267905 (W 0.00354628) | 0.618569 ± 0.00289845 (W 0.00760214) | 0.429836 ± 0.00171464 (W 0.00367558) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.779753 ± 0.00636364 (W 0.00326245) | 0.659218 ± 0.00263142 (W 0.00630618) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00899 ± 0.000144535 (W 8.22873e-05) | 0.00717 ± 0.000137961 (W 8.78533e-05) | 0.00764 ± 1.52753e-05 (W 5.01996e-05) | 🔴 colmat 1.25× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01041 ± 9.39521e-05 (W 3.76603e-05) | 0.00853 ± 3.51188e-05 (W 7.58235e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.38593 ± 0.00989936 (W 0.00310859) | 2.32336 ± 0.00383962 (W 0.012088) | 1.36437 ± 0.00985194 (W 0.00306354) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 2.88114 ± 0.012254 (W 0.010883) | 2.516 ± 0.0250321 (W 0.00656318) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.03191 ± 0.000198747 (W 0.000125579) | 0.02856 ± 0.000225123 (W 5.634e-05) | 0.032459 ± 6.9282e-05 (W 6.04152e-05) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035019 ± 0.000170587 (W 0.000239646) | 0.031159 ± 0.000113578 (W 7.36206e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.060638 ± 0.000194114 (W 0.000219135) | 0.073327 ± 0.000328801 (W 0.000471001) | 0.082088 ± 0.000305369 (W 0.000204993) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.068258 ± 0.000264575 (W 0.000492348) | 0.078657 ± 0.000253246 (W 0.000271817) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130836 ± 4.83873e-05 (W 0.00133696) | 0.362028 ± 0.00101326 (W 0.0030086) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.216721 ± 0.0133645 (W 0.00180819) | 0.171793 ± 0.00055472 (W 0.00181124) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.426677 ± 0.00173064 (W 0.00133161) | 2.7108 ± 0.0167644 (W 0.0203354) | - | 🔵 colmat 6.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.855265 ± 0.00265605 (W 0.00195418) | 1.03413 ± 0.0211749 (W 0.0111202) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00932 ± 4.45758e-05 (W 8.31396e-05) | 0.00716 ± 0.000148763 (W 0.000128869) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010989 ± 4.20357e-05 (W 9.10071e-05) | 0.007879 ± 6.32218e-05 (W 9.4299e-05) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.54941 ± 0.00156082 (W 0.00460397) | 9.02638 ± 0.132545 (W 0.165776) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.26714 ± 0.0100246 (W 0.0041653) | 4.50796 ± 0.540779 (W 0.0108686) | - | 🔵 colmat 1.38× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.037129 ± 0.000583301 (W 0.000640723) | 0.032619 ± 0.000269629 (W 0.00032548) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038659 ± 6.87047e-05 (W 0.000248972) | 0.031319 ± 0.000183394 (W 0.000396572) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080717 ± 0.00105618 (W 0.000628034) | 0.081638 ± 0.000439592 (W 0.000898442) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119495 ± 0.00165163 (W 0.000904053) | 0.078598 ± 0.000553179 (W 0.00110611) | - | 🔴 colmat 1.52× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.267332 ± 0.00304066 (W 0.000895264) | 0.516323 ± 0.000764764 (W 0.00333095) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.380169 ± 0.00172744 (W 0.00309621) | 0.512963 ± 0.00325884 (W 0.00396397) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.98391 ± 0.00541919 (W 0.00191166) | 4.25281 ± 0.0390727 (W 0.00745749) | - | 🔵 colmat 4.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.41267 ± 0.00936969 (W 0.00329353) | 4.3936 ± 0.0303808 (W 0.00777616) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0101 ± 4.50925e-05 (W 4.01908e-05) | 0.00924 ± 5.03322e-05 (W 3.12298e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.013129 ± 6.65833e-05 (W 0.000114093) | 0.01047 ± 0.000100002 (W 0.000121212) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.1324 ± 0.0159295 (W 0.00550267) | 17.0655 ± 0.271821 (W 0.0220692) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.91319 ± 0.0383084 (W 0.00908121) | 16.7097 ± 0.605054 (W 0.0164887) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.066907 ± 0.000300844 (W 0.000407636) | 0.056798 ± 0.000182483 (W 0.000170998) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077688 ± 0.000505012 (W 0.000329098) | 0.060648 ± 0.000246644 (W 0.000217647) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167204 ± 0.00099222 (W 0.000669276) | 0.170834 ± 0.000308383 (W 0.00066002) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.228813 ± 0.00217169 (W 0.00195778) | 0.175894 ± 0.00064697 (W 0.000377034) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.107376 ± 0.000180075 (W 0.000498478) | 0.246461 ± 0.00159685 (W 0.00149193) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.134906 ± 0.000638853 (W 0.000373001) | 0.165965 ± 0.000828633 (W 0.00150874) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.409208 ± 0.00214728 (W 0.00241988) | 2.09166 ± 0.0166511 (W 0.0131421) | - | 🔵 colmat 5.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.505923 ± 0.00170481 (W 0.00181649) | 1.07318 ± 0.152387 (W 0.00874351) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00949 ± 7.55667e-05 (W 4.35121e-05) | 0.008159 ± 4.16333e-05 (W 0.000193859) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01193 ± 2.51064e-05 (W 0.000105149) | 0.00868 ± 2.51661e-05 (W 4.95903e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.49662 ± 0.00376603 (W 0.00285496) | 7.81543 ± 0.341671 (W 0.07902) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.23642 ± 0.00671756 (W 0.012785) | 4.37624 ± 0.0888928 (W 0.0157595) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033049 ± 0.000226053 (W 0.000203642) | 0.033309 ± 0.000145717 (W 0.000335738) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040699 ± 0.000298664 (W 0.000154872) | 0.032579 ± 4.58258e-05 (W 0.000129692) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068578 ± 0.000777775 (W 0.00043673) | 0.082818 ± 0.000969371 (W 0.00122384) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.078738 ± 0.000320765 (W 0.000250424) | 0.080197 ± 0.00012822 (W 0.000652846) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039878 ± 0.000125766 (W 0.000249985) | 0.064078 ± 0.000330606 (W 0.000541295) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044108 ± 6.32218e-05 (W 0.000352215) | 0.069987 ± 0.00032078 (W 0.000537064) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.126466 ± 0.000249493 (W 0.000459902) | 0.28957 ± 0.00238763 (W 0.00848866) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.223133 ± 0.0032708 (W 0.00236109) | 0.312061 ± 0.00594242 (W 0.00746918) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00335 ± 7.17658e-05 (W 2.30217e-05) | 0.00364 ± 2.51661e-05 (W 3.64692e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00429 ± 4.39356e-05 (W 8.94271e-05) | 0.00441 ± 4.04145e-05 (W 4.83136e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.457464 ± 0.000270114 (W 0.00148383) | 1.19311 ± 0.0498775 (W 0.05574) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.853684 ± 0.00387897 (W 0.00185335) | 1.3008 ± 0.0225241 (W 0.0507647) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.011399 ± 5.68624e-05 (W 0.000129863) | 0.01447 ± 8.52467e-05 (W 0.000188524) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01316 ± 6.61085e-05 (W 0.000123342) | 0.016609 ± 0.000344602 (W 0.000200552) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02385 ± 0.000160521 (W 0.000106716) | 0.035949 ± 0.000340441 (W 0.00070305) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026449 ± 0.000372693 (W 0.000212415) | 0.038848 ± 0.000234458 (W 0.000412617) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137366 ± 0.000781243 (W 0.000676152) | 0.122536 ± 0.000375544 (W 0.00096541) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.142266 ± 0.0009517 (W 0.000371499) | 0.126446 ± 0.000329697 (W 0.000247649) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.56034 ± 0.0102791 (W 0.00129518) | 0.813475 ± 0.00260142 (W 0.00323775) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.627948 ± 0.0193027 (W 0.00302054) | 0.769144 ± 0.00175618 (W 0.00454966) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.00639 ± 2.91605e-05 (W 4.39568e-05) | 0.005509 ± 5.82266e-05 (W 2.17761e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.007309 ± 4.46132e-05 (W 8.05065e-05) | 0.00644 ± 3.52184e-05 (W 8.02322e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.85082 ± 0.0111427 (W 0.0041753) | 5.57402 ± 0.0104741 (W 0.00865927) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.16086 ± 0.0167574 (W 0.0123211) | 5.42681 ± 0.0306378 (W 0.0158502) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.02398 ± 0.000290844 (W 3.37224e-05) | 0.022699 ± 6.80686e-05 (W 3.05156e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025629 ± 0.000189297 (W 7.04982e-05) | 0.024279 ± 0.000117189 (W 6.41108e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059368 ± 4.87545e-05 (W 0.000940335) | 0.057408 ± 0.00082075 (W 0.000193554) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061178 ± 0.000130128 (W 0.000119708) | 0.058678 ± 0.000175605 (W 3.72465e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041239 ± 0.000216264 (W 0.000446182) | 0.061068 ± 0.000380044 (W 0.000422687) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044769 ± 0.000481349 (W 0.000258268) | 0.067448 ± 0.000427707 (W 0.000545001) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.129046 ± 0.000545509 (W 0.000902153) | 0.270842 ± 0.00508847 (W 0.00513635) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221824 ± 0.00212196 (W 0.00163577) | 0.290221 ± 0.00196574 (W 0.00728219) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00433 ± 3.21455e-05 (W 3.97492e-05) | 0.00403 ± 3.05505e-05 (W 2.76261e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00526 ± 4.58258e-05 (W 4.92565e-05) | 0.00504 ± 4e-05 (W 8.16346e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.425357 ± 0.000494439 (W 0.00209308) | 1.20625 ± 0.00916046 (W 0.0534535) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.834661 ± 0.00580491 (W 0.00288625) | 1.2314 ± 0.0189792 (W 0.0544027) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012129 ± 3.55012e-05 (W 7.45741e-05) | 0.01474 ± 5.74195e-05 (W 0.000155632) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013619 ± 9.31504e-05 (W 0.000104304) | 0.01685 ± 7.40968e-05 (W 0.000208771) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024659 ± 0.000562939 (W 0.000127593) | 0.033759 ± 0.000336056 (W 0.000299925) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028019 ± 8.55395e-05 (W 0.000248735) | 0.037579 ± 0.000360185 (W 0.000499422) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.057978 ± 0.0018791 (W 0.00192319) | 0.115156 ± 0.000563282 (W 0.000843557) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060088 ± 0.000296704 (W 0.000440233) | 0.075638 ± 0.00105155 (W 0.000867466) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.154014 ± 0.000790216 (W 0.00111357) | 0.968391 ± 0.0133362 (W 0.0145633) | - | 🔵 colmat 6.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.288851 ± 0.00236417 (W 0.00120775) | 0.374729 ± 0.00716565 (W 0.00472406) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00426 ± 3.78594e-05 (W 3.20936e-05) | 0.005099 ± 2.28108e-05 (W 3.6417e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00558 ± 4e-05 (W 5.73951e-05) | 0.00473 ± 7.37111e-05 (W 0.0001146) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.531344 ± 0.000990483 (W 0.00564152) | 4.94716 ± 0.0716595 (W 0.0988108) | - | 🔵 colmat 9.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.1343 ± 0.00640869 (W 0.00343657) | 2.24738 ± 0.278688 (W 0.0683383) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01301 ± 5.45619e-05 (W 6.20911e-05) | 0.02339 ± 0.000133418 (W 0.000231262) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017249 ± 0.000104739 (W 9.7336e-05) | 0.01747 ± 0.000239075 (W 0.000262789) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035659 ± 0.000540031 (W 0.000662027) | 0.059318 ± 0.000905778 (W 0.000457904) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036468 ± 5.87963e-05 (W 8.61974e-05) | 0.040679 ± 0.000223681 (W 0.000263936) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134765 ± 0.00152003 (W 0.00114047) | 0.123046 ± 0.000230153 (W 0.000237704) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.160646 ± 0.00120435 (W 0.000409207) | 0.132796 ± 0.00042147 (W 0.000252448) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.577852 ± 0.00438103 (W 0.00130559) | 0.8677 ± 0.00452019 (W 0.0094053) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.693309 ± 0.00352833 (W 0.00230501) | 0.837065 ± 0.00416477 (W 0.007422) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00689 ± 6.65833e-05 (W 3.1148e-05) | 0.0055 ± 3.60555e-05 (W 4.08069e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00854 ± 2.51661e-05 (W 5.41498e-05) | 0.00666 ± 1.1547e-05 (W 8.34877e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 1.85218 ± 0.00663463 (W 0.00454148) | 6.51455 ± 0.0165971 (W 0.0123251) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.43668 ± 0.00855796 (W 0.00658668) | 6.2067 ± 0.159144 (W 0.012359) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.02616 ± 0.000191051 (W 6.21555e-05) | 0.022699 ± 6.48614e-05 (W 4.31532e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030009 ± 6.55744e-05 (W 9.43992e-05) | 0.025219 ± 0.000190788 (W 6.77363e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062968 ± 0.00040464 (W 0.000933531) | 0.057368 ± 5.18684e-05 (W 0.000134098) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071247 ± 0.000299511 (W 8.38403e-05) | 0.060188 ± 0.000260832 (W 0.0001604) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046429 ± 0.000336125 (W 0.000711023) | 0.106947 ± 0.000509215 (W 0.00114226) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063018 ± 0.000278747 (W 0.000417648) | 0.073327 ± 0.000377916 (W 0.00106744) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.151194 ± 0.00105811 (W 0.000765145) | 0.721918 ± 0.01295 (W 0.00495158) | - | 🔵 colmat 4.77× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.208574 ± 0.000755705 (W 0.00190694) | 0.364117 ± 0.00693813 (W 0.00158188) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0049 ± 4.93288e-05 (W 4.18115e-05) | 0.00559 ± 4.6188e-05 (W 3.1132e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00657 ± 4.6188e-05 (W 4.8551e-05) | 0.00552 ± 0.000100167 (W 8.31757e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.514774 ± 0.0051105 (W 0.00233439) | 3.93039 ± 0.00396864 (W 0.0913156) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.770187 ± 0.00415467 (W 0.00253164) | 2.06312 ± 0.0926427 (W 0.0677908) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.012939 ± 0.000104403 (W 5.51661e-05) | 0.023999 ± 0.000135031 (W 0.00017604) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018259 ± 0.000122202 (W 6.35712e-05) | 0.01804 ± 0.00015308 (W 0.000135397) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029 ± 0.000320874 (W 0.000688208) | 0.056858 ± 0.000916642 (W 0.000204206) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037838 ± 0.000121533 (W 0.000173491) | 0.039649 ± 0.0001595 (W 0.000301288) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075178 ± 0.000365267 (W 0.000435639) | 0.094777 ± 0.000680612 (W 0.000861009) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.082348 ± 0.000347463 (W 0.000390173) | 0.105707 ± 0.000262584 (W 0.000455917) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.266472 ± 0.000782552 (W 0.0012426) | 0.430377 ± 0.013445 (W 0.0127871) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.462284 ± 0.00250648 (W 0.00274771) | 0.467385 ± 0.00273877 (W 0.0155192) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.006289 ± 1.51767e-05 (W 0.000107048) | 0.00542 ± 2.3094e-05 (W 3.37964e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00724 ± 5.7735e-05 (W 4.93184e-05) | 0.00636 ± 5.7735e-06 (W 2.97859e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.01103 ± 0.00157321 (W 0.00145649) | 1.84786 ± 0.0279882 (W 0.0456739) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.82618 ± 0.0103055 (W 0.00517093) | 1.90096 ± 0.0310937 (W 0.0416956) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021819 ± 3.21455e-05 (W 0.000208821) | 0.022039 ± 0.000124808 (W 0.000258833) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02416 ± 0.00018628 (W 0.000200363) | 0.02513 ± 0.000159061 (W 0.000115374) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044989 ± 0.000170392 (W 0.000370929) | 0.051508 ± 0.000378065 (W 0.00034561) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.048729 ± 0.000326951 (W 0.000246747) | 0.062168 ± 0.000208951 (W 0.00167001) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211363 ± 0.00897689 (W 0.00150213) | 0.231133 ± 0.00107093 (W 0.00161179) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.239352 ± 0.00218681 (W 0.0019043) | 0.235503 ± 0.000210792 (W 0.00114319) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.749127 ± 0.00399188 (W 0.00149227) | 2.06233 ± 0.00954775 (W 0.00594768) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.924882 ± 0.00861859 (W 0.00165367) | 2.05261 ± 0.00388216 (W 0.00408704) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00832 ± 2.51661e-05 (W 2.68198e-05) | 0.00708 ± 4.20357e-05 (W 4.84066e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00947 ± 2.52389e-05 (W 5.95844e-05) | 0.00814 ± 5.2915e-05 (W 4.57635e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.70561 ± 0.0999067 (W 0.0056464) | 10.4961 ± 0.0434102 (W 0.00988449) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.4543 ± 0.0183064 (W 0.00703238) | 10.2974 ± 0.0394319 (W 0.0184706) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037909 ± 0.000160084 (W 0.000914921) | 0.034789 ± 0.000140475 (W 6.42651e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040389 ± 0.000138601 (W 0.000130928) | 0.036929 ± 3.78594e-05 (W 7.75887e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118296 ± 0.000145145 (W 0.000543828) | 0.100787 ± 0.000249065 (W 9.27362e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.129955 ± 0.000939782 (W 0.00158672) | 0.107567 ± 0.000131112 (W 0.00148297) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076907 ± 0.000330061 (W 0.000556795) | 0.094537 ± 0.000502925 (W 0.000633932) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081987 ± 0.000294618 (W 0.000272629) | 0.102576 ± 0.000715046 (W 0.000517076) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.252992 ± 0.00127986 (W 0.00137605) | 0.396567 ± 0.0147512 (W 0.0111549) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.288621 ± 0.00049339 (W 0.00127259) | 0.424756 ± 0.0169128 (W 0.014368) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00708 ± 2.25167e-05 (W 5.96925e-05) | 0.005949 ± 1.48436e-05 (W 3.73791e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00817 ± 7.93725e-05 (W 5.41683e-05) | 0.00699 ± 9.50438e-06 (W 5.47376e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.921232 ± 0.00525985 (W 0.00241194) | 1.53312 ± 0.0389994 (W 0.0399119) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.75693 ± 0.00709251 (W 0.00222151) | 1.7296 ± 0.0282581 (W 0.0265859) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.023089 ± 6.82422e-05 (W 9.90974e-05) | 0.02308 ± 6.61589e-05 (W 0.000117198) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025539 ± 5e-05 (W 7.81614e-05) | 0.025889 ± 0.000121327 (W 0.000162715) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045449 ± 0.00028931 (W 0.000310287) | 0.050838 ± 6.18897e-05 (W 0.000185643) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057408 ± 0.00140945 (W 0.000212229) | 0.062108 ± 0.000101474 (W 0.00126591) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100737 ± 0.000729713 (W 0.00039132) | 0.195184 ± 0.00102846 (W 0.00145639) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099107 ± 0.00032201 (W 0.00031749) | 0.118476 ± 0.000497048 (W 0.00145769) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.303649 ± 0.00197842 (W 0.00122075) | 1.53124 ± 0.00749977 (W 0.0178565) | - | 🔵 colmat 5.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.529344 ± 0.00285342 (W 0.00225903) | 0.58162 ± 0.0188245 (W 0.0129719) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.007159 ± 2.70247e-05 (W 6.98441e-05) | 0.006759 ± 3.19427e-05 (W 3.21434e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0085 ± 8.14453e-05 (W 7.26581e-05) | 0.00644 ± 1.00167e-05 (W 4.06227e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.12926 ± 0.00258753 (W 0.0030874) | 8.43879 ± 0.0496392 (W 0.0799214) | - | 🔵 colmat 7.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.13228 ± 0.00587248 (W 0.00374592) | 3.92207 ± 0.0119866 (W 0.0398248) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.028859 ± 0.000230651 (W 0.000810525) | 0.030379 ± 0.000145029 (W 0.000182702) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029039 ± 2.08167e-05 (W 0.000201866) | 0.026 ± 0.000151064 (W 0.000166139) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061528 ± 0.00126295 (W 0.000909247) | 0.073988 ± 0.000505873 (W 0.000728662) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.059328 ± 0.00067471 (W 0.000224455) | 0.063768 ± 0.000341174 (W 0.000718909) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.202834 ± 0.000578129 (W 0.0015588) | 0.233863 ± 0.00192447 (W 0.00247266) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.259332 ± 0.00143587 (W 0.0016756) | 0.252172 ± 0.00015695 (W 0.000807293) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.785016 ± 0.00168548 (W 0.00155385) | 2.243 ± 0.00900288 (W 0.0108335) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.995318 ± 0.00340697 (W 0.00365246) | 2.16436 ± 0.0156005 (W 0.00654939) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.008199 ± 7.5831e-05 (W 3.65267e-05) | 0.007079 ± 2.58908e-05 (W 2.77345e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01076 ± 4.3589e-05 (W 6.10917e-05) | 0.008229 ± 5.67186e-05 (W 5.62512e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.74529 ± 0.0039081 (W 0.00808587) | 12.0845 ± 0.104041 (W 0.0120192) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.74721 ± 0.00803177 (W 0.0111603) | 12.3311 ± 0.018575 (W 0.0188369) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037239 ± 0.000119862 (W 0.000677884) | 0.034859 ± 0.000301054 (W 0.000734078) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044959 ± 2.13776e-05 (W 0.00015851) | 0.037729 ± 0.000388313 (W 8.6487e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114937 ± 0.000406899 (W 0.000473065) | 0.100817 ± 0.000514539 (W 0.000128974) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.139185 ± 0.000942507 (W 0.00153913) | 0.108366 ± 0.000400612 (W 0.000187108) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.086328 ± 0.00077655 (W 0.000684395) | 0.157535 ± 0.00143783 (W 0.00089175) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.099887 ± 0.000690604 (W 0.000316252) | 0.117316 ± 0.000305696 (W 0.000472139) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.286721 ± 0.000485833 (W 0.00124648) | 1.16978 ± 0.0102007 (W 0.0177422) | - | 🔵 colmat 4.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.355149 ± 0.00119249 (W 0.00183536) | 0.517215 ± 0.00606959 (W 0.00474819) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00788 ± 6.05007e-05 (W 7.13106e-05) | 0.00737 ± 4.58258e-05 (W 4.93072e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00957 ± 4.12351e-05 (W 0.000139647) | 0.00732 ± 1.95021e-05 (W 8.38821e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.02158 ± 0.000792187 (W 0.00217656) | 6.96226 ± 0.132971 (W 0.0473213) | - | 🔵 colmat 6.82× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.38564 ± 0.00312047 (W 0.00218939) | 3.74757 ± 0.00927851 (W 0.0432054) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027459 ± 0.000242693 (W 0.000298565) | 0.031919 ± 0.000268514 (W 0.000175699) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030489 ± 9.53939e-05 (W 6.80441e-05) | 0.0268 ± 0.000748532 (W 0.000211256) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.054579 ± 0.00022745 (W 0.00027536) | 0.072607 ± 0.000532416 (W 0.00026172) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067658 ± 0.000234031 (W 0.000345514) | 0.063508 ± 0.000102144 (W 0.00131357) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 8 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-8t-r1-j10281 --job-id 10281 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T020803Z-p378.1-516-before-gridsq-8t-r1-j10281/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2928813.34 kHz, median 2968348.0 kHz; max 43.75 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2387 sample(s))  **WARNING: run0-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (212 sample(s) across 3 cell(s); recorded; run kept).**
</details>

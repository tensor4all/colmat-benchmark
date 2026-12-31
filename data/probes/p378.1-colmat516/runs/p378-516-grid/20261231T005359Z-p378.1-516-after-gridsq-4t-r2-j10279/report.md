# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:04:36.657274Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.96%, worst 29.93% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 17 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.61%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049618 ± 0.000898165 (W 0.000284855) | 0.073318 ± 0.00185624 (W 0.00211601) | 0.077948 ± 0.000196723 (W 0.000140058) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057238 ± 0.000791594 (W 0.00039799) | 0.082547 ± 0.000843347 (W 0.00140004) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.189904 ± 0.00145658 (W 0.000765696) | 0.386708 ± 0.00658758 (W 0.0139629) | 0.237493 ± 0.00135153 (W 0.00123545) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.380088 ± 0.00500456 (W 0.00205928) | 0.411497 ± 0.00191234 (W 0.00299093) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00361 ± 2.64575e-05 (W 6.1887e-05) | 0.00391 ± 0 (W 3.37817e-05) | 0.004839 ± 5.70117e-05 (W 6.04913e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00463 ± 5.56776e-05 (W 5.82769e-05) | 0.00477 ± 5.03322e-05 (W 7.4761e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.791286 ± 0.000554887 (W 0.00274065) | 1.77289 ± 0.0230603 (W 0.0596648) | 1.16671 ± 0.00212021 (W 0.0028164) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.57907 ± 0.0026708 (W 0.00527352) | 1.88801 ± 0.00163829 (W 0.0322305) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01399 ± 7.17658e-05 (W 0.000116294) | 0.01613 ± 8.36082e-05 (W 0.000267769) | 0.01831 ± 0.000214663 (W 0.000115591) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01637 ± 4.07063e-05 (W 0.000166121) | 0.01878 ± 8.48548e-05 (W 0.000168078) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026739 ± 0.000119876 (W 0.000154726) | 0.036349 ± 0.000164418 (W 0.000419704) | 0.040828 ± 0.000211014 (W 0.000132948) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031619 ± 0.000225389 (W 0.00024954) | 0.046248 ± 0.000171989 (W 0.00119002) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186134 ± 0.00893847 (W 0.00137642) | 0.200134 ± 0.00100992 (W 0.000940346) | 0.888463 ± 0.0031281 (W 0.00432318) | · | 🔵 colmat 4.77× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.185564 ± 0.00188256 (W 0.00113122) | 0.191584 ± 0.000574572 (W 0.00134246) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.703248 ± 0.00577398 (W 0.0024868) | 1.8564 ± 0.00168671 (W 0.00324297) | 9.65889 ± 0.010349 (W 0.0104845) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 13.73× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.846344 ± 0.00527318 (W 0.0041985) | 1.75065 ± 0.0141638 (W 0.00535201) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006479 ± 5.7735e-05 (W 3.27292e-05) | 0.00583 ± 4e-05 (W 3.19374e-05) | 0.014389 ± 0.000112518 (W 4.05869e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00746 ± 3.4641e-05 (W 4.40023e-05) | 0.007 ± 8.83195e-05 (W 9.69753e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.35387 ± 0.0181855 (W 0.00974747) | 10.3885 ± 0.0278791 (W 0.00731623) | 426.829 ± 5.16441 (W 1.03873) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 127.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.83247 ± 0.0244955 (W 0.0123228) | 9.82506 ± 0.0495651 (W 0.0177307) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029419 ± 2.02567e-05 (W 4.84696e-05) | 0.027699 ± 0.000407226 (W 3.87195e-05) | 0.096257 ± 0.000198578 (W 0.000378744) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 3.27× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031649 ± 5.05008e-05 (W 0.00011929) | 0.030399 ± 0.000286764 (W 0.000116748) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099416 ± 0.00114916 (W 0.000479427) | 0.079788 ± 3.9879e-05 (W 0.000103016) | 0.308911 ± 0.000866862 (W 0.000651142) | 🔴 colmat 1.25× slower than `faer` | 🔵 colmat 3.11× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.108817 ± 0.000967175 (W 0.00157625) | 0.087528 ± 0.000278425 (W 0.00143166) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047568 ± 0.000228692 (W 0.000167118) | 0.070548 ± 0.00236765 (W 0.0018759) | 0.061998 ± 0.000370045 (W 0.000343555) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057049 ± 0.000239375 (W 0.000243912) | 0.077648 ± 0.00185945 (W 0.00257788) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.165335 ± 0.00017493 (W 0.00100634) | 0.335899 ± 0.0030896 (W 0.00651919) | 0.228543 ± 0.00050319 (W 0.00172579) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.380118 ± 0.00184609 (W 0.00242498) | 0.364468 ± 0.00388093 (W 0.00610048) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00432 ± 1.76163e-05 (W 2.36685e-05) | 0.00444 ± 2.08167e-05 (W 5.88829e-05) | 0.00485 ± 6.245e-05 (W 3.28512e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00543 ± 1.52753e-05 (W 4.11607e-05) | 0.005189 ± 3.05014e-05 (W 6.88854e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.687679 ± 0.00267736 (W 0.00232504) | 1.58839 ± 0.0253975 (W 0.0325455) | 1.14098 ± 0.00768922 (W 0.00403306) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.54463 ± 0.00438072 (W 0.00451323) | 1.64073 ± 0.0304861 (W 0.0317171) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015059 ± 6.60328e-05 (W 6.84493e-05) | 0.016479 ± 6.95725e-05 (W 0.000100431) | 0.018089 ± 0.000273922 (W 4.14644e-05) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017689 ± 5.08626e-05 (W 6.92192e-05) | 0.01909 ± 6.45006e-05 (W 0.00010996) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028759 ± 0.000147422 (W 0.000121161) | 0.035069 ± 0.000205994 (W 0.000264537) | 0.040499 ± 0.00011662 (W 0.000134273) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040729 ± 2.0664e-05 (W 0.00169459) | 0.044359 ± 0.000110259 (W 0.000571732) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074128 ± 0.000595735 (W 0.00136063) | 0.177124 ± 0.00159596 (W 0.0029787) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070527 ± 0.000379908 (W 0.000346501) | 0.095527 ± 0.00165268 (W 0.00185534) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.236493 ± 0.000933506 (W 0.00183747) | 1.53653 ± 0.00410519 (W 0.0413696) | - | 🔵 colmat 6.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.431796 ± 0.003291 (W 0.00335401) | 0.503924 ± 0.00451874 (W 0.00731131) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00448 ± 2e-05 (W 3.31662e-05) | 0.005189 ± 6.02246e-05 (W 3.64692e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00573 ± 2.64575e-05 (W 6.0895e-05) | 0.0049 ± 6.45781e-05 (W 5.48653e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.971249 ± 0.00478301 (W 0.00263166) | 9.52213 ± 0.117974 (W 0.334449) | - | 🔵 colmat 9.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80285 ± 0.00472315 (W 0.00644252) | 3.91794 ± 0.0318983 (W 0.0663917) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.017449 ± 0.000142479 (W 0.000243646) | 0.023639 ± 0.000159897 (W 0.000152841) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019939 ± 7.25282e-05 (W 0.000128021) | 0.019429 ± 8.95005e-05 (W 0.000241585) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.042969 ± 0.000616523 (W 0.000480761) | 0.057858 ± 0.000864812 (W 0.000841442) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.039929 ± 0.00015695 (W 0.000177049) | 0.047539 ± 0.000291685 (W 0.00117076) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.184804 ± 0.00968426 (W 0.000791656) | 0.205964 ± 0.000124231 (W 0.00101304) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.202024 ± 0.000978724 (W 0.001332) | 0.206114 ± 0.000507442 (W 0.00166502) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.759647 ± 0.00682524 (W 0.00231585) | 2.06054 ± 0.0016125 (W 0.00356976) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.899522 ± 0.00813695 (W 0.00398915) | 1.83337 ± 0.00773427 (W 0.00715321) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00674 ± 2.64575e-05 (W 2.60998e-05) | 0.00593 ± 7.59408e-05 (W 3.27109e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008529 ± 4.38216e-05 (W 7.56194e-05) | 0.00711 ± 9.02792e-05 (W 9.15871e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.52923 ± 0.0124646 (W 0.00553847) | 12.2945 ± 0.0413782 (W 0.0207737) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.06566 ± 0.0466982 (W 0.0169585) | 11.9073 ± 0.0618002 (W 0.0185649) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.030429 ± 0.000237978 (W 8.84308e-05) | 0.027719 ± 3e-05 (W 4.65747e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035459 ± 4.0501e-05 (W 7.40081e-05) | 0.030759 ± 0.000124231 (W 0.000202547) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.099827 ± 0.000726659 (W 0.000551471) | 0.079638 ± 0.000121244 (W 0.00115246) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.118217 ± 0.000292723 (W 0.00132595) | 0.088597 ± 8.73689e-05 (W 0.0014663) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052228 ± 0.000291994 (W 0.00015404) | 0.140586 ± 0.000884952 (W 0.00282206) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.072148 ± 0.000140678 (W 0.00029277) | 0.093727 ± 0.000702218 (W 0.00262261) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230293 ± 0.00137616 (W 0.00272135) | 1.13198 ± 0.0330644 (W 0.0316698) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.265462 ± 0.000262508 (W 0.000994964) | 0.458657 ± 0.00203388 (W 0.00629874) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.0049 ± 4.04145e-05 (W 1.93959e-05) | 0.00554 ± 1.47309e-05 (W 4.61107e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00674 ± 7.02377e-05 (W 3.56819e-05) | 0.00545 ± 5.83124e-05 (W 3.35291e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.903752 ± 0.00383907 (W 0.00274831) | 7.302 ± 0.264484 (W 0.118025) | - | 🔵 colmat 8.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.08261 ± 0.0027038 (W 0.00404681) | 3.60556 ± 0.0452864 (W 0.0430618) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.0169 ± 0.000215716 (W 0.000134318) | 0.02462 ± 0.000525624 (W 0.000129229) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.02191 ± 2.04206e-05 (W 0.00011647) | 0.019829 ± 0.000200816 (W 0.000113593) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034558 ± 0.000470288 (W 0.000442596) | 0.055639 ± 0.000313337 (W 0.000236361) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048819 ± 0.000310387 (W 0.00175872) | 0.045109 ± 9.57096e-05 (W 0.0016255) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.113547 ± 0.000424583 (W 0.000310618) | 0.143256 ± 0.00321801 (W 0.00242351) | 0.115107 ± 0.000331175 (W 0.00110714) | 🔵 colmat 1.26× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.203873 ± 0.00212571 (W 0.00198375) | 0.158385 ± 0.00141206 (W 0.00290132) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.440447 ± 0.00083133 (W 0.00154611) | 0.720127 ± 0.00869981 (W 0.00993934) | 0.564812 ± 0.00138121 (W 0.00158119) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.845384 ± 0.00915506 (W 0.00312681) | 0.767576 ± 0.0104701 (W 0.00905403) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.008599 ± 1.21244e-05 (W 5.36498e-05) | 0.00642 ± 6.65833e-05 (W 4.46229e-05) | 0.00679 ± 5.68624e-05 (W 5.87299e-05) | 🔴 colmat 1.34× slower than `faer` | 🔴 colmat 1.27× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009989 ± 5.74485e-05 (W 7.6565e-05) | 0.00748 ± 6.08276e-05 (W 5.98682e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.01527 ± 0.00514726 (W 0.00741823) | 3.03485 ± 0.0146527 (W 0.049471) | 2.23376 ± 0.00674474 (W 0.00316864) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.4617 ± 0.0221259 (W 0.00623648) | 3.198 ± 0.0446699 (W 0.0564675) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.031109 ± 0.000170392 (W 0.000154855) | 0.026069 ± 2.0502e-05 (W 3.94107e-05) | 0.030019 ± 9.29157e-05 (W 8.84308e-05) | 🔴 colmat 1.19× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034799 ± 0.000179258 (W 0.000143461) | 0.029589 ± 9.80833e-05 (W 0.000111041) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.063198 ± 0.000225722 (W 0.000471678) | 0.067918 ± 0.000630026 (W 0.000643606) | 0.076808 ± 7.5831e-05 (W 0.000195773) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108796 ± 0.000170978 (W 0.000767138) | 0.076008 ± 0.000320208 (W 0.00137139) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.265312 ± 0.000478557 (W 0.00142756) | 0.483625 ± 0.00287781 (W 0.00276624) | 13.7078 ± 0.0253451 (W 0.00949478) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 51.67× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.347499 ± 0.00143966 (W 0.00152946) | 0.489234 ± 0.00123633 (W 0.00360746) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13431 ± 0.00566565 (W 0.00317938) | 3.8778 ± 0.0486679 (W 0.00674564) | 109.353 ± 0.371438 (W 0.0738044) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 96.40× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.50823 ± 0.0119544 (W 0.00337717) | 3.88847 ± 0.017654 (W 0.00748361) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.010329 ± 6.39296e-05 (W 3.16259e-05) | 0.00925 ± 6.08276e-05 (W 4.5687e-05) | 0.080917 ± 0.00143393 (W 5.40768e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 7.83× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011749 ± 5.55608e-05 (W 6.46166e-05) | 0.01045 ± 5.48361e-05 (W 6.61007e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.68587 ± 0.0691387 (W 0.00724409) | 17.1605 ± 0.03474 (W 0.0275793) | 907.335 ± 23.5464 (W 0.533564) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 135.71× faster than `lapack-openblas` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.84767 ± 0.0352827 (W 0.0129886) | 16.3121 ± 0.0252221 (W 0.0141334) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067268 ± 0.00032 (W 0.000339731) | 0.055958 ± 0.000197569 (W 0.000956761) | 1.67486 ± 0.00243985 (W 0.00572268) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 24.90× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071758 ± 0.000131036 (W 0.000347511) | 0.059138 ± 9.55528e-05 (W 0.000177049) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.168255 ± 0.00246479 (W 0.000673533) | 0.170254 ± 0.000115023 (W 0.00076421) | 5.72247 ± 0.00616633 (W 0.0086848) | · | 🔵 colmat 34.01× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.213823 ± 0.00146942 (W 0.00176309) | 0.173355 ± 0.000376962 (W 0.000168271) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112757 ± 0.000188237 (W 0.000444534) | 0.137236 ± 0.00156042 (W 0.00308357) | 0.114286 ± 0.000150001 (W 0.000866851) | 🔵 colmat 1.22× faster than `faer` | · |  |
| `solve/n128/b1 [api-inclusive]` | 0.203664 ± 0.00191465 (W 0.0015184) | 0.152875 ± 0.00105945 (W 0.00162564) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.426917 ± 0.0025651 (W 0.00142199) | 0.61249 ± 0.00842732 (W 0.00992382) | 0.564653 ± 0.00151235 (W 0.00214524) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.840094 ± 0.00354386 (W 0.0022187) | 0.686349 ± 0.00400083 (W 0.00846188) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00933 ± 3.55949e-05 (W 4.33613e-05) | 0.00691 ± 3.78594e-05 (W 3.66633e-05) | 0.00762 ± 4.3589e-05 (W 5.17706e-05) | 🔴 colmat 1.35× slower than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010969 ± 8.02081e-05 (W 6.8273e-05) | 0.00839 ± 4.50925e-05 (W 3.22056e-05) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.95297 ± 0.0013555 (W 0.0035326) | 2.73322 ± 0.00791372 (W 0.0782545) | 2.23759 ± 0.00330817 (W 0.00279262) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.44184 ± 0.0156695 (W 0.00606338) | 3.07025 ± 0.0734735 (W 0.0422754) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032309 ± 0.000136504 (W 0.000152545) | 0.027849 ± 6.80686e-05 (W 5.04708e-05) | 0.032499 ± 7.63763e-05 (W 0.000100747) | 🔴 colmat 1.16× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035929 ± 0.000275222 (W 0.000270443) | 0.031069 ± 0.000865583 (W 0.000126293) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.064258 ± 3.05505e-05 (W 0.000859407) | 0.069657 ± 0.000147208 (W 0.000842957) | 0.082107 ± 0.00048007 (W 0.000125544) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.109307 ± 0.000520827 (W 0.00143017) | 0.078497 ± 0.000112962 (W 0.000940002) | - | 🔴 colmat 1.39× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.134136 ± 0.000917551 (W 0.00103019) | 0.367248 ± 0.00251537 (W 0.0050823) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.218583 ± 0.000661992 (W 0.00136926) | 0.180664 ± 0.00291482 (W 0.00223834) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.482845 ± 0.000653095 (W 0.00247003) | 2.87331 ± 0.00661578 (W 0.0802028) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.907152 ± 0.00116575 (W 0.00537454) | 1.19776 ± 0.121228 (W 0.0145442) | - | 🔵 colmat 1.32× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.0095 ± 5.72742e-05 (W 4.15488e-05) | 0.00701 ± 6.08276e-06 (W 3.12602e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011059 ± 6.46555e-05 (W 4.38896e-05) | 0.007439 ± 1.47309e-05 (W 4.72038e-05) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.17168 ± 0.000965956 (W 0.00515622) | 10.8616 ± 0.325903 (W 0.477294) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.75064 ± 0.0215127 (W 0.00530728) | 5.12936 ± 0.496005 (W 0.0624421) | - | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.037759 ± 0.000181302 (W 0.000323776) | 0.031239 ± 0.000103923 (W 0.00018) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038729 ± 6.35085e-05 (W 0.000153246) | 0.030769 ± 0.00010583 (W 0.00021) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080218 ± 0.00067655 (W 0.0013012) | 0.079257 ± 0.000178998 (W 0.000832641) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119296 ± 0.000268514 (W 0.000852119) | 0.076188 ± 0.00120504 (W 0.00140626) | - | 🔴 colmat 1.57× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.260191 ± 0.00510934 (W 0.00125703) | 0.519914 ± 0.00109144 (W 0.00421753) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.364509 ± 0.00136027 (W 0.00183175) | 0.509744 ± 0.000285365 (W 0.00290274) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.18907 ± 0.00364249 (W 0.00201639) | 4.25538 ± 0.0164239 (W 0.00549187) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.56801 ± 0.000948649 (W 0.00200916) | 4.19184 ± 0.0544221 (W 0.0046806) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01003 ± 9.39521e-05 (W 5.82349e-05) | 0.00922 ± 4.50925e-05 (W 5.30028e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01305 ± 0.000103184 (W 6.00358e-05) | 0.0104 ± 7.81025e-05 (W 7.13253e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.85439 ± 0.0533364 (W 0.00506768) | 18.8363 ± 0.040243 (W 0.0250623) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.16737 ± 0.0186238 (W 0.0109837) | 19.3538 ± 0.698214 (W 0.018227) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.065888 ± 0.000364737 (W 0.000556769) | 0.056018 ± 0.000160104 (W 0.00017556) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076398 ± 0.00015009 (W 0.000237214) | 0.060278 ± 0.000225019 (W 0.000256566) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.163504 ± 0.00118923 (W 0.000600126) | 0.170455 ± 0.000252151 (W 0.000334675) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.223523 ± 0.000784496 (W 0.00161386) | 0.175075 ± 0.000100732 (W 0.000854255) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.114937 ± 0.000242735 (W 0.000530924) | 0.248652 ± 0.00311701 (W 0.00234356) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.141956 ± 0.00113371 (W 0.000373956) | 0.175514 ± 0.00131654 (W 0.00114942) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.495394 ± 0.00654078 (W 0.00247942) | 2.13345 ± 0.0421522 (W 0.0390243) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.561072 ± 0.000813362 (W 0.00257107) | 0.94205 ± 0.120091 (W 0.00804677) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.00967 ± 5.85947e-05 (W 5.31159e-05) | 0.00755 ± 3.15753e-05 (W 2.73715e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.012329 ± 5.51392e-05 (W 4.6886e-05) | 0.008409 ± 5.70117e-05 (W 8.16529e-05) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.14615 ± 0.0179837 (W 0.00325249) | 8.65737 ± 0.087208 (W 0.213501) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.87731 ± 0.0289279 (W 0.0141225) | 4.87279 ± 0.0224415 (W 0.0786454) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.033259 ± 0.000222785 (W 0.000185284) | 0.032429 ± 0.00011537 (W 7.24928e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040348 ± 0.000276827 (W 0.000246713) | 0.032229 ± 6.1101e-05 (W 0.000225233) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.069087 ± 0.000525196 (W 0.000381924) | 0.080007 ± 0.000875007 (W 0.00115858) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080317 ± 0.000213417 (W 0.000117709) | 0.079967 ± 0.000637061 (W 0.00132482) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039349 ± 0.000104083 (W 0.000304953) | 0.064968 ± 0.00075647 (W 0.00112688) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043848 ± 0.0001455 (W 0.000349207) | 0.071568 ± 0.00121546 (W 0.00114824) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129676 ± 0.00065 (W 0.000731416) | 0.286301 ± 0.00264356 (W 0.00478715) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.220983 ± 0.00194116 (W 0.00194535) | 0.30655 ± 0.00399068 (W 0.00862208) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00324 ± 1e-05 (W 2.54951e-05) | 0.00366 ± 2.51661e-05 (W 3.03183e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00419 ± 4e-05 (W 8.72021e-05) | 0.00447 ± 4.3589e-05 (W 6.24115e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.546973 ± 0.0020729 (W 0.00212863) | 1.18527 ± 0.0268611 (W 0.0518426) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.936061 ± 0.00538303 (W 0.00393486) | 1.26615 ± 0.0241706 (W 0.0376189) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01138 ± 9.45357e-05 (W 0.000120068) | 0.014089 ± 5.45924e-05 (W 0.000464717) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01304 ± 9.86425e-05 (W 0.000169503) | 0.01609 ± 2.51661e-05 (W 0.00044501) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023549 ± 0.000401643 (W 0.000133106) | 0.033109 ± 0.000140475 (W 0.00045407) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026499 ± 0.000240563 (W 0.000169349) | 0.037389 ± 0.000370405 (W 0.000771158) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135296 ± 0.000281484 (W 0.000512417) | 0.122616 ± 0.000231589 (W 0.000727475) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.139346 ± 0.000997397 (W 0.000590768) | 0.127326 ± 2.51661e-05 (W 0.0013297) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.534094 ± 0.00655532 (W 0.00196759) | 0.818084 ± 0.00105223 (W 0.00374389) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.606411 ± 0.00480969 (W 0.00288818) | 0.777716 ± 0.00450577 (W 0.00357429) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0064 ± 4.04145e-05 (W 4.25464e-05) | 0.005589 ± 1.70392e-05 (W 2.19363e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00729 ± 2.51661e-05 (W 5.18189e-05) | 0.00651 ± 2.60832e-05 (W 3.83823e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.17355 ± 0.0166538 (W 0.00550213) | 5.92306 ± 0.0136017 (W 0.0100065) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.39201 ± 0.0127108 (W 0.00577427) | 5.64502 ± 0.00719562 (W 0.00902235) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024419 ± 0.000153731 (W 3.5975e-05) | 0.02293 ± 0.000100898 (W 3.994e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025829 ± 0.000142244 (W 0.000165219) | 0.024699 ± 7.57188e-05 (W 0.000106968) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.058918 ± 0.000183303 (W 0.000101465) | 0.056228 ± 0.000100947 (W 7.94053e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061618 ± 0.000261598 (W 0.000340044) | 0.060458 ± 0.000164521 (W 0.000405056) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040839 ± 0.000652822 (W 0.000255524) | 0.062068 ± 0.000432782 (W 0.000859669) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045028 ± 0.000224626 (W 0.000494126) | 0.071347 ± 0.00217992 (W 0.000605557) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.124247 ± 0.000494925 (W 0.000426781) | 0.274951 ± 0.00344281 (W 0.002913) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.224293 ± 0.00141271 (W 0.00150189) | 0.293091 ± 0.00146838 (W 0.00417042) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00407 ± 3.15753e-05 (W 3.1372e-05) | 0.00398 ± 1.73205e-05 (W 2.8217e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00517 ± 4.56107e-05 (W 2.07894e-05) | 0.004959 ± 2.00083e-05 (W 4.20714e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.487145 ± 0.00114422 (W 0.00203992) | 1.0977 ± 0.00729731 (W 0.0265902) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.920431 ± 0.00592249 (W 0.00174041) | 1.20509 ± 0.0163246 (W 0.0274662) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.01238 ± 0.000183222 (W 6.7248e-05) | 0.014669 ± 0.000332656 (W 0.000355842) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01389 ± 9.96845e-05 (W 7.92168e-05) | 0.016479 ± 8.98907e-05 (W 0.000161822) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024889 ± 0.000156205 (W 0.0001461) | 0.032339 ± 4.62637e-05 (W 0.000387389) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028409 ± 0.000205508 (W 0.000163463) | 0.036348 ± 0.000360417 (W 0.000299987) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055618 ± 0.000276551 (W 0.000638383) | 0.115357 ± 0.000437192 (W 0.00100613) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059249 ± 0.000122312 (W 0.000340572) | 0.077747 ± 0.00161678 (W 0.00103383) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.176575 ± 0.000427259 (W 0.00165116) | 0.95352 ± 0.0243828 (W 0.0231971) | - | 🔵 colmat 5.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.291091 ± 0.000341174 (W 0.00170788) | 0.375608 ± 0.00347405 (W 0.00838765) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00419 ± 1.18462e-05 (W 2.07364e-05) | 0.00508 ± 1.52753e-05 (W 3.44848e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005499 ± 3.06649e-05 (W 6.83315e-05) | 0.00479 ± 2.64575e-05 (W 0.000116431) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.684398 ± 0.00160764 (W 0.00287823) | 5.17044 ± 0.127677 (W 0.139054) | - | 🔵 colmat 7.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.22395 ± 0.00219722 (W 0.00437807) | 1.98805 ± 0.110637 (W 0.0450039) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.012979 ± 4.59384e-05 (W 5.36871e-05) | 0.023089 ± 0.000150444 (W 0.00039121) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01712 ± 5.19615e-05 (W 6.65004e-05) | 0.01697 ± 8e-05 (W 0.000469176) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.034599 ± 0.000217025 (W 0.000535565) | 0.058619 ± 0.000607363 (W 0.000455982) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036369 ± 4.72582e-05 (W 0.000226235) | 0.039059 ± 0.000198578 (W 0.00043225) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132626 ± 0.000798847 (W 0.000940423) | 0.123456 ± 0.00025501 (W 0.000219641) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.158295 ± 0.000830957 (W 0.000337208) | 0.132566 ± 0.000551392 (W 0.000352202) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.584982 ± 0.00151741 (W 0.00309321) | 0.871283 ± 0.00513008 (W 0.00798822) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.669909 ± 0.00312923 (W 0.00253988) | 0.838913 ± 0.00214256 (W 0.00339848) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00699 ± 3.56417e-05 (W 4.28742e-05) | 0.00558 ± 1.52753e-05 (W 2.07364e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00846 ± 4.93288e-05 (W 5.61445e-05) | 0.00669 ± 4.08697e-05 (W 0.000144731) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.35159 ± 0.00420259 (W 0.00874012) | 6.86843 ± 0.00986387 (W 0.0105319) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.68983 ± 0.0349951 (W 0.00967238) | 6.30295 ± 0.0505248 (W 0.00932594) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025369 ± 0.00047285 (W 4.29092e-05) | 0.022909 ± 0.000130767 (W 4.22635e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.03022 ± 0.000110485 (W 0.000112027) | 0.025549 ± 0.000110666 (W 7.14717e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061878 ± 0.000132791 (W 7.96869e-05) | 0.056308 ± 0.0001595 (W 0.00105722) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071258 ± 4.58258e-05 (W 0.000190794) | 0.061248 ± 0.000537153 (W 0.000418533) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045129 ± 0.000555932 (W 0.000687488) | 0.108407 ± 0.000661539 (W 0.000956373) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063638 ± 0.000606218 (W 0.000358288) | 0.076518 ± 0.00161039 (W 0.000882638) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.173585 ± 0.000205994 (W 0.00106694) | 0.685498 ± 0.00820547 (W 0.010117) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.213763 ± 0.000868792 (W 0.00128359) | 0.364469 ± 0.00193536 (W 0.00391299) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00485 ± 2.58908e-05 (W 1.22474e-05) | 0.00547 ± 2.02567e-05 (W 3.11641e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006589 ± 1.12694e-05 (W 3.27292e-05) | 0.00547 ± 2.08167e-05 (W 0.000111388) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.673559 ± 0.00219008 (W 0.00155691) | 4.04 ± 0.116963 (W 0.0969936) | - | 🔵 colmat 6.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.862013 ± 0.0063658 (W 0.00348682) | 1.99337 ± 0.304518 (W 0.0382241) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.013009 ± 2.0664e-05 (W 4.97122e-05) | 0.023679 ± 0.000396274 (W 0.00033308) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018529 ± 5.7735e-06 (W 6.81638e-05) | 0.017369 ± 7.45676e-05 (W 0.000466943) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02971 ± 0.000488556 (W 0.000379956) | 0.055978 ± 0.000387772 (W 0.000215546) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038308 ± 9.72471e-05 (W 0.000160335) | 0.038398 ± 0.000318968 (W 0.000303994) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075408 ± 0.000424166 (W 0.000558438) | 0.099366 ± 0.00197337 (W 0.00283719) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.083038 ± 0.000281798 (W 0.000254883) | 0.108896 ± 0.00253565 (W 0.00186769) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286511 ± 0.00184008 (W 0.00218488) | 0.433786 ± 0.00238607 (W 0.00326831) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.476725 ± 0.00297547 (W 0.00208817) | 0.460915 ± 0.00342186 (W 0.00872362) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00608 ± 2.88675e-05 (W 3.6086e-05) | 0.00534 ± 1e-05 (W 2.71514e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0071 ± 3.05505e-05 (W 7.20153e-05) | 0.00629 ± 5.7735e-06 (W 6.1198e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.31479 ± 0.00201974 (W 0.00397262) | 1.92707 ± 0.00852871 (W 0.0471569) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.1095 ± 0.0107098 (W 0.00437196) | 2.00012 ± 0.00400733 (W 0.0462822) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.021469 ± 0.000142339 (W 0.000115019) | 0.021899 ± 7.45676e-05 (W 0.000649476) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.023739 ± 0.000125261 (W 0.000103272) | 0.024839 ± 0.000128582 (W 0.00070254) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044679 ± 0.0003905 (W 0.000263936) | 0.049568 ± 0.000317857 (W 0.000738754) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056399 ± 0.000378731 (W 0.00142907) | 0.060198 ± 0.00036652 (W 0.000497331) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.210463 ± 0.00254473 (W 0.00142488) | 0.232103 ± 0.000900221 (W 0.00142942) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.211994 ± 0.00129534 (W 0.0010484) | 0.235722 ± 0.00088851 (W 0.00124324) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.782395 ± 0.00640328 (W 0.00191627) | 2.06866 ± 0.00663774 (W 0.00700811) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.948619 ± 0.0028259 (W 0.00277222) | 2.06502 ± 0.00157385 (W 0.004623) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00848 ± 3.01164e-05 (W 2.67264e-05) | 0.00704 ± 8.5773e-05 (W 5.8832e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00957 ± 6.71342e-05 (W 7.06272e-05) | 0.00794 ± 0.00010724 (W 4.795e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.84457 ± 0.0205661 (W 0.00425556) | 11.333 ± 0.0892273 (W 0.0120213) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.51146 ± 0.0133317 (W 0.00654256) | 11.0256 ± 0.0505571 (W 0.00820189) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037898 ± 0.000193124 (W 7.31109e-05) | 0.034629 ± 0.00010116 (W 6.54996e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040669 ± 0.000100167 (W 8.93935e-05) | 0.036899 ± 0.000262742 (W 4.50555e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.116276 ± 0.000348473 (W 0.000476854) | 0.099577 ± 0.000216564 (W 0.000666474) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127846 ± 0.00106719 (W 0.00160698) | 0.107767 ± 0.000342199 (W 0.000121541) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.073047 ± 0.000650554 (W 0.000303617) | 0.097747 ± 0.000712905 (W 0.0019624) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.082897 ± 0.000653937 (W 0.000383624) | 0.106997 ± 0.000998015 (W 0.00122294) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.260462 ± 0.000896456 (W 0.000823729) | 0.396847 ± 0.00615881 (W 0.009376) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.306931 ± 0.000740784 (W 0.00114516) | 0.430557 ± 0.00434821 (W 0.00476122) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00681 ± 2.04206e-05 (W 3.29575e-05) | 0.006209 ± 2.46374e-05 (W 8.16958e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00801 ± 5.7735e-07 (W 0.000165282) | 0.007109 ± 2.02567e-05 (W 6.39077e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.17841 ± 0.000711328 (W 0.00180721) | 1.66027 ± 0.00496697 (W 0.0422465) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.0343 ± 0.0118427 (W 0.00468438) | 1.78888 ± 0.0234326 (W 0.0388146) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.022799 ± 0.000171144 (W 0.000119601) | 0.022769 ± 8.96289e-05 (W 0.000294909) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025479 ± 0.000115326 (W 0.000146537) | 0.025889 ± 0.000165772 (W 0.000547809) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045058 ± 0.000469287 (W 0.000160391) | 0.050899 ± 0.000282064 (W 0.000346571) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057129 ± 0.000310452 (W 0.00171391) | 0.060048 ± 0.000243379 (W 0.00161766) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.102957 ± 0.00186398 (W 0.00150245) | 0.200533 ± 0.00190015 (W 0.00193084) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.102107 ± 0.00010583 (W 0.000353493) | 0.121856 ± 0.000622509 (W 0.00135968) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.351749 ± 0.000687047 (W 0.00152768) | 1.57145 ± 0.00661054 (W 0.0270013) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.556053 ± 0.00278418 (W 0.00283829) | 0.565923 ± 0.0136387 (W 0.00437448) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00697 ± 1.95021e-05 (W 4.07701e-05) | 0.00671 ± 1e-05 (W 2.94143e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.008509 ± 4.20357e-05 (W 5.84996e-05) | 0.00638 ± 3.05505e-05 (W 7.51212e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.4931 ± 0.0044645 (W 0.00364764) | 9.86352 ± 0.216262 (W 0.246005) | - | 🔵 colmat 6.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.47677 ± 0.00558652 (W 0.00505175) | 3.99347 ± 0.00989357 (W 0.0426619) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029759 ± 0.000294618 (W 0.000366511) | 0.030099 ± 8.5049e-05 (W 0.00017869) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029109 ± 0.000104403 (W 0.00013755) | 0.02563 ± 0.000140275 (W 0.000567045) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059788 ± 0.000195977 (W 0.000969733) | 0.073907 ± 0.0002855 (W 0.00177047) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067818 ± 0.00022797 (W 0.00142166) | 0.061458 ± 0.00061 (W 0.000434266) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.200014 ± 0.00091052 (W 0.00136365) | 0.234273 ± 0.000933654 (W 0.00137101) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.232652 ± 0.00213922 (W 0.00111522) | 0.252772 ± 0.00155395 (W 0.00173866) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.859422 ± 0.00859201 (W 0.00364275) | 2.25228 ± 0.0108297 (W 0.00899475) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.03156 ± 0.00300979 (W 0.00343167) | 2.16801 ± 0.00152839 (W 0.00273816) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00816 ± 0.000115326 (W 3.17364e-05) | 0.00693 ± 4.96689e-05 (W 5.18382e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0109 ± 4e-05 (W 4.51586e-05) | 0.008209 ± 2.51064e-05 (W 5.61088e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 4.05206 ± 0.00970609 (W 0.00642418) | 12.9286 ± 0.060944 (W 0.0140143) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.8612 ± 0.0142798 (W 0.00773116) | 14.1867 ± 0.64916 (W 0.0290717) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037279 ± 0.00028006 (W 8.02695e-05) | 0.034789 ± 0.000161401 (W 6.23635e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045638 ± 0.000222622 (W 9.42406e-05) | 0.037709 ± 5.47449e-05 (W 8.54295e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.113466 ± 0.00111014 (W 0.000549581) | 0.099457 ± 0.000113578 (W 0.000650453) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.138606 ± 0.000247502 (W 0.00158728) | 0.108356 ± 6.03352e-05 (W 0.00150534) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.081497 ± 0.00129594 (W 0.00110991) | 0.163244 ± 0.00152239 (W 0.0021107) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.102577 ± 0.000231157 (W 0.000258411) | 0.122606 ± 0.000803513 (W 0.00160215) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.334529 ± 0.00040207 (W 0.00154713) | 1.17445 ± 0.0221216 (W 0.0201297) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.386038 ± 0.000541972 (W 0.00184133) | 0.521744 ± 0.00616848 (W 0.00392362) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00792 ± 5.45924e-05 (W 0.000143081) | 0.00732 ± 1.52753e-05 (W 4.79708e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00953 ± 2e-05 (W 4.08693e-05) | 0.007389 ± 1.52753e-05 (W 0.000131428) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.40944 ± 0.0031889 (W 0.00239653) | 6.98577 ± 0.0506747 (W 0.174518) | - | 🔵 colmat 4.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.70226 ± 0.00556724 (W 0.00213097) | 3.80072 ± 0.0346265 (W 0.0449121) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.028109 ± 0.00035949 (W 0.000293036) | 0.031149 ± 0.000166233 (W 0.000338556) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030939 ± 0.000344287 (W 9.04434e-05) | 0.026909 ± 0.000153731 (W 0.000580861) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.054178 ± 0.000555176 (W 0.000896179) | 0.072238 ± 0.000287733 (W 0.000513081) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068307 ± 0.000281034 (W 0.00176671) | 0.061468 ± 6.02771e-05 (W 0.000382923) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `8e9b3404b5af6c915b0f43ce7e40a4011cd727c42d105b58fecc62414b6492d0`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-after --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-after-gridsq-4t-r2-j10279 --job-id 10279 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T005359Z-p378.1-516-after-gridsq-4t-r2-j10279/`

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
  - 4T: min 2000000 kHz, mean 2933096.158 kHz, median 2969676.5 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2364 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (191 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `p378-516-grid` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-31T01:15:19.662834Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.07%, worst 53.25% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 24 of 612 engine cells exceed 5% and carry `!`; median within-process relative SD 0.62%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050218 ± 0.000242934 (W 0.000370998) | 0.072278 ± 0.000929803 (W 0.00282586) | 0.077918 ± 0.000247508 (W 0.000142721) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057098 ± 0.000145248 (W 0.000400033) | 0.082708 ± 0.000399625 (W 0.0028443) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.189684 ± 0.000749947 (W 0.00160787) | 0.386538 ± 0.000727622 (W 0.00986565) | 0.238282 ± 0.00145695 (W 0.00152786) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.379328 ± 0.0011491 (W 0.00289257) | 0.403478 ± 0.00483588 (W 0.00553741) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.003729 ± 4.59384e-05 (W 6.19128e-05) | 0.004009 ± 5.51392e-05 (W 4.23698e-05) | 0.00485 ± 3.72872e-05 (W 6.50477e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0047 ± 4.3589e-05 (W 5.21536e-05) | 0.00483 ± 5.7735e-07 (W 7.96756e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.786755 ± 0.00163298 (W 0.00294239) | 1.76389 ± 0.0404926 (W 0.0613896) | 1.15025 ± 0.0102349 (W 0.00165391) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.60256 ± 0.0152264 (W 0.00380508) | 1.87133 ± 0.0317343 (W 0.0528432) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.0142 ± 0.000115036 (W 0.000147157) | 0.016179 ± 0.000219887 (W 0.00058898) | 0.01824 ± 6.51178e-05 (W 7.36634e-05) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016549 ± 0.000100732 (W 6.72555e-05) | 0.019109 ± 0.000179723 (W 0.000724596) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026929 ± 4.3589e-05 (W 0.000175585) | 0.036088 ± 0.000299734 (W 0.00119735) | 0.040449 ± 0.000140119 (W 7.87604e-05) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031889 ± 0.00015308 (W 0.000170059) | 0.046269 ± 0.000472864 (W 0.00157324) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.186454 ± 0.000870766 (W 0.00126783) | 0.199074 ± 0.000195065 (W 0.000871229) | 0.893422 ± 0.00588913 (W 0.00399488) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 4.79× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.185264 ± 0.000684741 (W 0.00146701) | 0.192164 ± 0.00133163 (W 0.00088407) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.704588 ± 0.0010679 (W 0.00249764) | 1.85511 ± 0.0156503 (W 0.00670043) | 9.66329 ± 0.0164056 (W 0.0083711) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 13.71× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.850123 ± 0.00609279 (W 0.00289015) | 1.74727 ± 0.00936719 (W 0.0067074) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0065 ± 5.1316e-05 (W 3.1148e-05) | 0.005779 ± 3.00056e-05 (W 2.95838e-05) | 0.01424 ± 9.48174e-05 (W 2.80589e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00755 ± 2.51064e-05 (W 5.46553e-05) | 0.00688 ± 6.45781e-05 (W 6.31443e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.35594 ± 0.00342825 (W 0.00812399) | 10.4616 ± 0.0422621 (W 0.0150974) | 276.839 ± 85.0656 (W 0.308936) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 82.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 3.83648 ± 0.0109553 (W 0.00964727) | 9.84635 ± 0.0469037 (W 0.0132974) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.029689 ± 0.000325935 (W 5.71594e-05) | 0.027679 ± 0.000111132 (W 2.13378e-05) | 0.095487 ± 0.000100664 (W 0.00018636) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 3.22× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031859 ± 0.000144222 (W 8.14248e-05) | 0.030279 ± 0.000516269 (W 8.1757e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.098787 ± 0.000432474 (W 0.000470385) | 0.079817 ± 0.0003646 (W 6.47248e-05) | 0.30853 ± 0.000596498 (W 0.00098579) | 🔴 colmat 1.24× slower than `faer` | 🔵 colmat 3.12× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.108477 ± 0.000616382 (W 0.001567) | 0.087337 ± 0.000627455 (W 0.00147012) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.047069 ± 0.000251462 (W 0.000148668) | 0.071648 ± 0.00222461 (W 0.00133941) | 0.062648 ± 0.000141892 (W 0.000378623) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057698 ± 0.000255343 (W 0.000274004) | 0.079498 ± 0.00108154 (W 0.00162934) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164255 ± 0.000135277 (W 0.00150252) | 0.331179 ± 0.000411518 (W 0.00942593) | 0.229473 ± 0.000180278 (W 0.000628412) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.377428 ± 0.00250405 (W 0.00216627) | 0.363608 ± 0.00359023 (W 0.00503036) | - | · | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00433 ± 1.47309e-05 (W 3.06627e-05) | 0.0045 ± 1.52753e-05 (W 3.36184e-05) | 0.00494 ± 5.7735e-06 (W 4.3359e-05) | · | 🔵 colmat 1.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00544 ± 7.15565e-05 (W 4.24288e-05) | 0.00521 ± 3.60555e-05 (W 7.29603e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.684129 ± 0.00190358 (W 0.0025077) | 1.5576 ± 0.0336739 (W 0.0507877) | 1.13543 ± 0.0143224 (W 0.00253542) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.54123 ± 0.0159375 (W 0.00411662) | 1.63476 ± 0.0260643 (W 0.0496712) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.015049 ± 2.00083e-05 (W 9.83326e-05) | 0.01656 ± 0.000543348 (W 0.000191949) | 0.018079 ± 0.000334321 (W 6.842e-05) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.64 of the difference) | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017729 ± 3.751e-05 (W 6.7936e-05) | 0.01938 ± 7.71168e-05 (W 0.00023737) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028979 ± 9.2376e-05 (W 9.83362e-05) | 0.035339 ± 1.73205e-05 (W 0.000212203) | 0.040668 ± 1.18462e-05 (W 0.000129824) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040959 ± 0.000378021 (W 0.000167109) | 0.043878 ± 0.000342977 (W 0.000415252) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073697 ± 0.00103137 (W 0.000996249) | 0.180344 ± 0.00240341 (W 0.00243494) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070248 ± 0.00052 (W 0.000310959) | 0.096347 ± 0.000565361 (W 0.00390539) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.237682 ± 0.00131664 (W 0.00159873) | 1.47105 ± 0.0295983 (W 0.0354846) | - | 🔵 colmat 6.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.436967 ± 0.00111932 (W 0.00407184) | 0.504024 ± 0.00454348 (W 0.011999) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00466 ± 4.50925e-05 (W 3.10032e-05) | 0.00521 ± 0.000103346 (W 2.48837e-05) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00578 ± 2.91605e-05 (W 3.12442e-05) | 0.00493 ± 8.3865e-05 (W 7.94053e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.97318 ± 0.00602894 (W 0.00289583) | 9.81226 ± 0.229135 (W 0.299584) | - | 🔵 colmat 10.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.80044 ± 0.00982911 (W 0.0161263) | 3.91177 ± 0.0306624 (W 0.0426423) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.017799 ± 0.000264575 (W 0.000183214) | 0.023679 ± 6.80686e-05 (W 0.000125049) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020249 ± 2.08167e-05 (W 0.000167622) | 0.01978 ± 0.00115052 (W 0.000803206) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.043218 ± 5.74485e-05 (W 0.000740732) | 0.057488 ± 0.000669054 (W 0.00075158) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.040179 ± 0.000582838 (W 0.000191643) | 0.047479 ± 0.000343123 (W 0.0020804) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.180365 ± 0.00207907 (W 0.000484147) | 0.205173 ± 0.000240375 (W 0.00117859) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.199994 ± 0.00239007 (W 0.00113708) | 0.207254 ± 0.00191384 (W 0.00188637) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.757146 ± 0.00584456 (W 0.00248438) | 2.04516 ± 0.0155006 (W 0.0068897) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.905212 ± 0.00847586 (W 0.00473665) | 1.83463 ± 0.0118437 (W 0.00450945) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.006779 ± 0.000116863 (W 4.06227e-05) | 0.00576 ± 1.09697e-05 (W 1.48728e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00861 ± 0.000196927 (W 5.27371e-05) | 0.00706 ± 0.000160728 (W 0.00014953) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.53081 ± 0.016411 (W 0.00840173) | 12.2339 ± 0.059261 (W 0.0195386) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.0856 ± 0.0110612 (W 0.00942404) | 11.9803 ± 0.0382028 (W 0.0516082) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.030049 ± 0.000323471 (W 5.77685e-05) | 0.027589 ± 4.16333e-05 (W 5.1139e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035439 ± 0.00020664 (W 0.000108941) | 0.030689 ± 0.000439659 (W 0.000264858) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.100037 ± 0.000415812 (W 0.000525623) | 0.079758 ± 0.000105879 (W 0.000977867) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.117666 ± 0.000397505 (W 0.000334324) | 0.088757 ± 0.00018679 (W 0.00139002) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.052319 ± 0.000803067 (W 0.000433275) | 0.140886 ± 0.00193595 (W 0.00287924) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071198 ± 0.00041509 (W 0.000228751) | 0.093328 ± 0.000857693 (W 0.00147741) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.230013 ± 0.00182033 (W 0.00145764) | 1.11597 ± 0.0178656 (W 0.0209549) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.268152 ± 0.00316348 (W 0.00170365) | 0.457745 ± 0.00796912 (W 0.00923134) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004899 ± 3.06649e-05 (W 2.28298e-05) | 0.005669 ± 1.95021e-05 (W 2.16379e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00666 ± 5.56776e-05 (W 3.15151e-05) | 0.00557 ± 3.60555e-05 (W 9.69546e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.902032 ± 0.000837397 (W 0.0020446) | 7.16646 ± 0.073821 (W 0.126012) | - | 🔵 colmat 7.94× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.07331 ± 0.0492917 (W 0.00251971) | 3.62968 ± 0.0155114 (W 0.047321) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.017129 ± 6.65833e-05 (W 0.000325242) | 0.02533 ± 0.000371672 (W 0.000511375) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021939 ± 6.18897e-05 (W 0.000140749) | 0.02028 ± 0.000155757 (W 0.000597562) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034879 ± 0.000212211 (W 0.000552567) | 0.055448 ± 0.00033828 (W 0.000236661) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048828 ± 0.000283161 (W 0.00162876) | 0.045579 ± 0.000238607 (W 0.000506248) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.109556 ± 0.0003105 (W 0.000477128) | 0.146335 ± 0.00153494 (W 0.00185917) | 0.115726 ± 0.000439811 (W 0.000211708) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.200624 ± 0.00164394 (W 0.00125722) | 0.159815 ± 0.00195517 (W 0.00187388) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.426247 ± 0.00213277 (W 0.00199456) | 0.708828 ± 0.0132897 (W 0.0128452) | 0.557972 ± 0.00541378 (W 0.00179425) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.827154 ± 0.00684062 (W 0.00205093) | 0.763456 ± 0.00505006 (W 0.0110017) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00827 ± 7.5831e-05 (W 4.60565e-05) | 0.0067 ± 0.00012822 (W 4.22398e-05) | 0.00681 ± 6.08276e-05 (W 6.76846e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00964 ± 6.97161e-05 (W 6.28991e-05) | 0.00791 ± 5.80259e-05 (W 6.54622e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.98871 ± 0.134202 (W 0.0131407) | 3.06363 ± 0.0214526 (W 0.0728259) | 2.21837 ± 0.007711 (W 0.00386502) | 🔵 colmat 1.54× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.42165 ± 0.00591816 (W 0.0117648) | 3.21192 ± 0.0347458 (W 0.0582966) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.03021 ± 0.000210001 (W 0.000141492) | 0.026549 ± 0.000537773 (W 3.78153e-05) | 0.029869 ± 5.1316e-05 (W 8.20366e-05) | 🔴 colmat 1.14× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034089 ± 5.68624e-05 (W 0.000226859) | 0.030129 ± 3.05505e-05 (W 9.61769e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061368 ± 0.000900463 (W 0.000327892) | 0.069878 ± 0.000133167 (W 0.00140654) | 0.076688 ± 0.000256158 (W 0.000164385) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107167 ± 0.00114701 (W 0.00117293) | 0.076737 ± 0.00179949 (W 0.000808454) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.266812 ± 0.00026727 (W 0.00198982) | 0.487285 ± 0.00386544 (W 0.00287464) | 13.7083 ± 0.0395022 (W 0.0187257) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 51.38× faster than `lapack-openblas` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.348179 ± 0.00181953 (W 0.00148011) | 0.489134 ± 0.00605152 (W 0.0024891) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.13196 ± 0.00923111 (W 0.00116526) | 3.89015 ± 0.0453358 (W 0.0145995) | 108.789 ± 0.0231308 (W 0.0766525) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 96.11× faster than `lapack-openblas` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.51077 ± 0.0124594 (W 0.00449361) | 3.88145 ± 0.0265056 (W 0.00386075) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.01033 ± 2.82902e-05 (W 6.56445e-05) | 0.00924 ± 1.52753e-05 (W 5.84149e-05) | 0.080478 ± 0.000691513 (W 4.55115e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 7.79× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01179 ± 0.000117758 (W 0.000106387) | 0.010439 ± 0.000184752 (W 9.97306e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.66024 ± 0.0236895 (W 0.00722596) | 17.1783 ± 0.031582 (W 0.0128222) | 883.524 ± 44.7675 (W 1.84147) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 132.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.85157 ± 0.0206624 (W 0.0169721) | 16.3484 ± 0.216372 (W 0.0307032) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.067768 ± 0.0003188 (W 0.000284928) | 0.056098 ± 5.7735e-05 (W 0.000300067) | 1.67907 ± 0.00280068 (W 0.00364287) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 24.78× faster than `lapack-openblas` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.071498 ± 0.000360971 (W 0.000341323) | 0.059289 ± 0.000115846 (W 0.000202611) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.167844 ± 0.00124438 (W 0.000482804) | 0.171005 ± 0.000404018 (W 0.000334826) | 5.72665 ± 0.00671905 (W 0.0160715) | · | 🔵 colmat 34.12× faster than `lapack-openblas` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.212673 ± 0.000708992 (W 0.0014716) | 0.174144 ± 6.89952e-05 (W 0.00020417) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108907 ± 0.000567178 (W 0.000527101) | 0.138286 ± 0.0018926 (W 0.00265635) | 0.114806 ± 0.000384318 (W 0.000669276) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.199764 ± 0.00121496 (W 0.00155289) | 0.154135 ± 0.000956609 (W 0.00183219) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.411657 ± 0.00341896 (W 0.00255426) | 0.614231 ± 0.00104538 (W 0.00721385) | 0.558303 ± 0.000933028 (W 0.00198272) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.827594 ± 0.00499666 (W 0.00414018) | 0.695718 ± 0.00850751 (W 0.00948512) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00893 ± 0.000105263 (W 4.93173e-05) | 0.00736 ± 1.18462e-05 (W 9.78994e-05) | 0.00764 ± 3.99625e-05 (W 3.20967e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010559 ± 2.04206e-05 (W 6.30183e-05) | 0.00873 ± 3.49333e-05 (W 5.9349e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.91264 ± 0.00129116 (W 0.00686491) | 2.75993 ± 0.0294915 (W 0.0331833) | 2.21915 ± 0.0145319 (W 0.00227409) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.39608 ± 0.00791062 (W 0.00764263) | 3.09275 ± 0.0130954 (W 0.0720879) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.031519 ± 2.64575e-05 (W 0.000219727) | 0.028249 ± 0.000126623 (W 5.65438e-05) | 0.032559 ± 6.15386e-05 (W 5.89915e-05) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035309 ± 0.000110604 (W 0.000254225) | 0.031669 ± 9.50438e-05 (W 0.000120706) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062258 ± 0.000103923 (W 0.000711712) | 0.069208 ± 0.000978485 (W 0.000977359) | 0.082388 ± 0.000115572 (W 0.000115127) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.106227 ± 0.000589947 (W 0.00193795) | 0.078797 ± 0.000997472 (W 0.00107478) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131736 ± 0.000704926 (W 0.00112304) | 0.370638 ± 0.00058046 (W 0.00371927) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217113 ± 0.00193647 (W 0.00148636) | 0.181104 ± 0.000669029 (W 0.00168633) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.471265 ± 0.00171219 (W 0.0020077) | 2.86634 ± 0.00859872 (W 0.0775719) | - | 🔵 colmat 6.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.907311 ± 0.00472275 (W 0.0016093) | 1.24522 ± 0.052823 (W 0.0144696) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.009329 ± 9.70069e-05 (W 6.27877e-05) | 0.00711 ± 0.000231229 (W 0.000111091) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011019 ± 4.07063e-05 (W 8.13468e-05) | 0.0078 ± 0.000154371 (W 0.00010146) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 2.13677 ± 0.00701907 (W 0.00220906) | 10.7376 ± 0.24594 (W 0.319943) | - | 🔵 colmat 5.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.74291 ± 0.0269532 (W 0.00660537) | 5.06862 ± 0.0557935 (W 0.0388975) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.036969 ± 0.000476278 (W 0.000282339) | 0.032759 ± 0.000561456 (W 0.000389782) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038728 ± 0.000228386 (W 0.000179581) | 0.031409 ± 9.64365e-05 (W 0.000149766) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077618 ± 0.000482735 (W 0.000466959) | 0.080747 ± 0.000448721 (W 0.000857819) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.118706 ± 0.000641171 (W 0.000853523) | 0.078937 ± 0.000490028 (W 0.000436045) | - | 🔴 colmat 1.50× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.257781 ± 0.000596546 (W 0.00163908) | 0.520294 ± 0.000500167 (W 0.00406366) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.370548 ± 0.00169544 (W 0.00139621) | 0.512304 ± 0.00206052 (W 0.0040202) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19308 ± 0.00617379 (W 0.005509) | 4.22404 ± 0.0323702 (W 0.00677345) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.58506 ± 0.00412614 (W 0.00334319) | 4.14325 ± 0.133417 (W 0.00858545) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.010149 ± 1.18462e-05 (W 6.23242e-05) | 0.00927 ± 9.62306e-05 (W 4.8859e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0133 ± 0.000117189 (W 5.81403e-05) | 0.01043 ± 8.32666e-05 (W 6.15004e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 6.86776 ± 0.0191278 (W 0.00836083) | 18.8693 ± 0.0718702 (W 0.020886) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.17359 ± 0.044302 (W 0.0165849) | 18.2595 ± 0.775267 (W 0.0137766) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.065628 ± 0.000661438 (W 0.000344632) | 0.056129 ± 0.000172917 (W 0.000183415) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.077217 ± 0.000307371 (W 0.000278787) | 0.060508 ± 0.000288848 (W 0.000166893) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.162795 ± 0.000856757 (W 0.00071895) | 0.170794 ± 0.000333797 (W 0.000379037) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.223233 ± 0.00228502 (W 0.00204331) | 0.176134 ± 0.000610017 (W 0.000584245) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.111847 ± 0.000391523 (W 0.000640737) | 0.252682 ± 0.00157754 (W 0.00419305) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.141055 ± 0.000989882 (W 0.000649721) | 0.177365 ± 0.00126529 (W 0.00259711) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.476895 ± 0.00244193 (W 0.00188172) | 2.14596 ± 0.0177391 (W 0.0227833) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.559852 ± 0.00213244 (W 0.00117047) | 1.09329 ± 0.145887 (W 0.0068909) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.009409 ± 4.53909e-05 (W 8.15672e-05) | 0.007819 ± 0.000211519 (W 0.000181937) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01209 ± 3.09892e-05 (W 6.95004e-05) | 0.00881 ± 2.3094e-05 (W 3.22056e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 2.13978 ± 0.00517515 (W 0.00480402) | 8.83687 ± 0.111717 (W 0.162777) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.78088 ± 0.00692826 (W 0.0322028) | 4.90662 ± 0.0199756 (W 0.0622275) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.032639 ± 0.000119304 (W 0.000274591) | 0.033339 ± 0.00012 (W 0.000364175) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.039929 ± 0.000171561 (W 0.000237142) | 0.032699 ± 0.000202073 (W 0.000271201) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.067448 ± 9.41293e-05 (W 0.00103891) | 0.081247 ± 0.000495127 (W 0.000615597) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.079637 ± 0.000249092 (W 0.000280354) | 0.080538 ± 0.000251019 (W 0.00103485) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.040029 ± 0.000346555 (W 0.000404339) | 0.063618 ± 0.00094733 (W 0.00121644) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044278 ± 0.00036555 (W 0.000473607) | 0.071858 ± 0.000711075 (W 0.000878133) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.128736 ± 0.000618897 (W 0.000997211) | 0.286751 ± 0.00419493 (W 0.0108043) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.220723 ± 0.00109974 (W 0.00168678) | 0.30911 ± 0.0050213 (W 0.00725385) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.003359 ± 3.4356e-05 (W 4.18951e-05) | 0.00364 ± 1.1547e-05 (W 2.34521e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00429 ± 3.05505e-05 (W 6.10737e-05) | 0.00442 ± 3.98372e-05 (W 6.45461e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.545993 ± 0.00440472 (W 0.00246397) | 1.15041 ± 0.00720933 (W 0.0475477) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.925801 ± 0.00452311 (W 0.00256219) | 1.25252 ± 0.0411266 (W 0.0304214) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1` | 0.01153 ± 8.3865e-05 (W 0.000120546) | 0.014029 ± 0.000441052 (W 0.000413084) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01319 ± 3.56417e-05 (W 0.000152054) | 0.01618 ± 0.000185608 (W 0.000344184) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023729 ± 0.000109302 (W 0.000172221) | 0.033139 ± 0.00044238 (W 0.00047244) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026499 ± 0.000176163 (W 0.000216721) | 0.037328 ± 0.00029502 (W 0.000590147) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.135326 ± 0.00115976 (W 0.00150616) | 0.121716 ± 0.000130128 (W 0.000821906) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.138606 ± 0.000793032 (W 0.000760651) | 0.126866 ± 0.000544273 (W 0.000169204) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.535103 ± 0.00156417 (W 0.00125322) | 0.816815 ± 0.00346331 (W 0.00268417) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.605481 ± 0.00495863 (W 0.00193199) | 0.771906 ± 0.00313412 (W 0.00361649) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.0064 ± 3.51188e-05 (W 2.60231e-05) | 0.005569 ± 4.7085e-05 (W 4.0289e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00733 ± 6.245e-05 (W 6.55614e-05) | 0.00647 ± 5.2915e-05 (W 2.93121e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.18123 ± 0.0152447 (W 0.0117836) | 5.90857 ± 0.0147334 (W 0.00910664) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.41932 ± 0.0108731 (W 0.00736646) | 5.65253 ± 0.0301577 (W 0.0140373) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.024069 ± 0.000155242 (W 7.05493e-05) | 0.022519 ± 0.000588252 (W 5.56076e-05) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025719 ± 7.0946e-05 (W 8.53885e-05) | 0.024359 ± 0.000249981 (W 0.000127166) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059838 ± 0.000310725 (W 0.000576016) | 0.055459 ± 8.34286e-05 (W 0.000808507) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061588 ± 0.000110604 (W 9.61936e-05) | 0.058778 ± 0.000277308 (W 7.42967e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041069 ± 0.000703612 (W 0.000345425) | 0.061648 ± 0.000238118 (W 0.00119297) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045799 ± 0.000548088 (W 0.000308989) | 0.068118 ± 0.00180831 (W 0.0017062) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.123236 ± 0.000549212 (W 0.000984393) | 0.273982 ± 0.00228835 (W 0.00536421) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.221293 ± 0.0010091 (W 0.00178384) | 0.29205 ± 0.00266089 (W 0.00713924) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00412 ± 4.50925e-05 (W 3.42053e-05) | 0.00403 ± 1e-05 (W 3.02853e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00525 ± 1.52753e-05 (W 3.29879e-05) | 0.00512 ± 4.2194e-05 (W 9.88291e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.481965 ± 0.0012178 (W 0.00168704) | 1.0713 ± 0.0191796 (W 0.0296252) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.914712 ± 0.00692962 (W 0.00482183) | 1.19065 ± 0.00457523 (W 0.032062) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.012169 ± 5.02693e-05 (W 6.83615e-05) | 0.014769 ± 7.37111e-05 (W 0.000347824) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01387 ± 6.62596e-05 (W 9.59078e-05) | 0.01654 ± 0.000135769 (W 0.000435512) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024829 ± 0.000277735 (W 0.000154393) | 0.032599 ± 0.000190788 (W 0.000311897) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028329 ± 0.000260256 (W 0.000206591) | 0.036309 ± 0.00016773 (W 0.000221518) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.056629 ± 0.00042145 (W 0.00156297) | 0.114777 ± 0.00140051 (W 0.00142859) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.060108 ± 0.000350048 (W 0.000245797) | 0.077598 ± 0.00115613 (W 0.00112408) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.183364 ± 0.000571052 (W 0.00132173) | 0.968449 ± 0.00262241 (W 0.0188316) | - | 🔵 colmat 5.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289161 ± 0.00178651 (W 0.00180264) | 0.376049 ± 0.00260884 (W 0.00601636) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.00422 ± 2.3094e-05 (W 3.93345e-05) | 0.00507 ± 5.50757e-05 (W 1.65288e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00556 ± 2e-05 (W 5.08547e-05) | 0.00467 ± 0.000143643 (W 0.00016331) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 0.688668 ± 0.000838057 (W 0.00349178) | 5.07966 ± 0.100042 (W 0.162393) | - | 🔵 colmat 7.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.21693 ± 0.00260355 (W 0.00350365) | 1.96712 ± 0.0359536 (W 0.0392943) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.01314 ± 0.000130512 (W 4.67793e-05) | 0.023039 ± 9.84886e-05 (W 0.000251816) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017259 ± 8.45399e-05 (W 9.60016e-05) | 0.01709 ± 0.000688573 (W 0.000216722) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035289 ± 0.000320468 (W 0.000749753) | 0.057909 ± 0.00015595 (W 0.000658113) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036469 ± 0.000221435 (W 0.00022354) | 0.038869 ± 0.00023084 (W 0.000767811) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.132876 ± 0.00166826 (W 0.000531204) | 0.122716 ± 0.000843267 (W 0.000199573) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.156485 ± 0.0171906 (W 0.000806499) | 0.133166 ± 0.000487579 (W 0.000371629) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.595791 ± 0.00110507 (W 0.00244904) | 0.863363 ± 0.00568531 (W 0.00339087) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.673198 ± 0.0218213 (W 0.00271294) | 0.843253 ± 0.0040359 (W 0.00609742) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n32/b1` | 0.0069 ± 1.52753e-05 (W 2.59654e-05) | 0.00555 ± 5.22526e-05 (W 2.18678e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.008519 ± 7.02163e-05 (W 5.68173e-05) | 0.00663 ± 4.04145e-05 (W 5.10118e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 2.35857 ± 0.000652763 (W 0.00954709) | 6.85778 ± 0.0100893 (W 0.0148852) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.7011 ± 0.0054298 (W 0.00777795) | 6.35683 ± 0.0479096 (W 0.00847129) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.025919 ± 0.000266271 (W 3.34993e-05) | 0.022579 ± 0.000710141 (W 2.73715e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.029979 ± 0.000157735 (W 0.000108458) | 0.024989 ± 0.000196571 (W 8.45529e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062868 ± 6.65833e-05 (W 5.84808e-05) | 0.055678 ± 0.00023516 (W 0.000145788) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071148 ± 0.000234706 (W 0.00011172) | 0.060468 ± 0.00043925 (W 0.000212885) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045619 ± 0.000230847 (W 0.000560311) | 0.108816 ± 0.00208848 (W 0.000868003) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062688 ± 0.000364737 (W 0.000279321) | 0.076987 ± 0.00159747 (W 0.000852707) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.175864 ± 0.000898263 (W 0.000825864) | 0.689219 ± 0.0106102 (W 0.0106085) | - | 🔵 colmat 3.92× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212624 ± 0.00143425 (W 0.00155745) | 0.359879 ± 0.00346056 (W 0.00403978) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.004899 ± 1.00167e-05 (W 2.07364e-05) | 0.00559 ± 1.73205e-05 (W 3.30333e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006609 ± 1.58219e-05 (W 4.3014e-05) | 0.00555 ± 0.000101933 (W 0.000107987) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 0.679518 ± 0.00198814 (W 0.00321366) | 4.03627 ± 0.103869 (W 0.142347) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.844803 ± 0.0028289 (W 0.00190272) | 1.80556 ± 0.162853 (W 0.0397824) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1` | 0.012949 ± 0.000109697 (W 8.43582e-05) | 0.023849 ± 0.00047585 (W 0.000426959) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018539 ± 8.90524e-05 (W 9.17785e-05) | 0.017629 ± 0.000167033 (W 8.83023e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029599 ± 0.000264651 (W 0.000504032) | 0.056158 ± 0.000277417 (W 0.000354752) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038459 ± 0.000308599 (W 0.000189948) | 0.038199 ± 0.000228546 (W 0.000205558) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076008 ± 0.000407308 (W 0.00049947) | 0.099777 ± 0.000551936 (W 0.0026032) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.083368 ± 0.000230261 (W 0.000551775) | 0.109757 ± 0.00147756 (W 0.00186511) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.288481 ± 0.000664304 (W 0.00143837) | 0.440116 ± 0.00290553 (W 0.00780463) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.477365 ± 0.00209624 (W 0.00286216) | 0.477125 ± 0.00219788 (W 0.00441768) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.006259 ± 2.51064e-05 (W 7.49747e-05) | 0.005379 ± 5.50757e-06 (W 4.41611e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00736 ± 0.000187172 (W 9.83362e-05) | 0.00635 ± 2.51661e-05 (W 5.44353e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.31405 ± 0.00317554 (W 0.00213086) | 1.97473 ± 0.0152154 (W 0.0348818) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.11322 ± 0.00458928 (W 0.00523508) | 2.02421 ± 0.00476133 (W 0.0474544) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.02204 ± 0.000209452 (W 0.00020044) | 0.022039 ± 0.000216796 (W 0.000149386) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024229 ± 2.08167e-05 (W 0.000147126) | 0.025059 ± 0.000158745 (W 0.000156446) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045538 ± 0.00028746 (W 0.00016919) | 0.050438 ± 0.000149634 (W 0.000303946) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.056628 ± 0.00010504 (W 0.00149585) | 0.060069 ± 0.000324993 (W 0.00141249) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.207554 ± 0.00289054 (W 0.00132597) | 0.231922 ± 0.000588368 (W 0.00146021) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.210583 ± 0.00139041 (W 0.00187254) | 0.235763 ± 0.000755447 (W 0.00112351) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.774335 ± 0.00122016 (W 0.00178976) | 2.06389 ± 0.00547712 (W 0.00866511) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.932211 ± 0.00950309 (W 0.00334926) | 2.06227 ± 0.0069009 (W 0.00293761) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00831 ± 3.56417e-05 (W 2.05985e-05) | 0.00705 ± 9.84395e-05 (W 4.53674e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00949 ± 5.47449e-05 (W 4.26533e-05) | 0.00814 ± 9e-05 (W 4.07578e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.80599 ± 0.0458107 (W 0.00426351) | 11.2778 ± 0.0710168 (W 0.0166001) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.45757 ± 0.00362335 (W 0.00579458) | 11.02 ± 0.0959846 (W 0.0148518) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.037829 ± 0.000320468 (W 0.00093268) | 0.034609 ± 6.55744e-05 (W 2.86217e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040259 ± 0.000221209 (W 7.72477e-05) | 0.036899 ± 0.000135769 (W 9.27804e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.117236 ± 0.000693657 (W 0.00050224) | 0.099527 ± 0.000115902 (W 0.000102025) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127886 ± 0.000671789 (W 0.0013591) | 0.107357 ± 0.000160407 (W 0.00139697) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.074097 ± 0.000332396 (W 0.000447727) | 0.097607 ± 0.00178225 (W 0.00195733) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.083157 ± 0.000436157 (W 0.000577742) | 0.108247 ± 0.000178551 (W 0.00129927) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.263962 ± 0.0003571 (W 0.00100423) | 0.399457 ± 0.00625799 (W 0.0100123) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30846 ± 0.000785326 (W 0.00107414) | 0.439167 ± 0.000577613 (W 0.00526652) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.00702 ± 7.13933e-05 (W 6.59864e-05) | 0.00621 ± 2.46374e-05 (W 5.03607e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00814 ± 3.01164e-05 (W 3.70702e-05) | 0.007049 ± 3.00056e-05 (W 3.58078e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.17841 ± 0.00341004 (W 0.00345388) | 1.68891 ± 0.0174857 (W 0.0272534) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.05327 ± 0.00494716 (W 0.00621766) | 1.81886 ± 0.0228408 (W 0.0398898) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.023109 ± 0.000100167 (W 9.3612e-05) | 0.022859 ± 0.000119304 (W 0.00031943) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025839 ± 3e-05 (W 0.000113209) | 0.025889 ± 0.000671044 (W 0.000599203) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045428 ± 0.000144639 (W 0.00020305) | 0.050688 ± 0.00016563 (W 0.000181338) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057749 ± 0.00142314 (W 0.00178254) | 0.060238 ± 0.000179156 (W 0.00174888) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/32`, `solve/512`, `solve/64`, `solve/96`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099477 ± 0.000522717 (W 0.0011003) | 0.200464 ± 0.00091057 (W 0.00267564) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.100036 ± 0.000231215 (W 0.000337194) | 0.123266 ± 0.00109208 (W 0.00184453) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.349159 ± 0.000720588 (W 0.0013709) | 1.5001 ± 0.0462764 (W 0.0291232) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.548673 ± 0.00569242 (W 0.00328912) | 0.570092 ± 0.00481422 (W 0.00717746) | - | · | - | `*` one row has no measurement here |
| `lu/n32/b1` | 0.007189 ± 7.95634e-05 (W 7.11632e-05) | 0.00676 ± 5.7735e-06 (W 2.63287e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00866 ± 6.05007e-05 (W 7.26037e-05) | 0.0064 ± 1.52753e-05 (W 0.00014271) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n512/b1` | 1.4757 ± 0.00130265 (W 0.0030723) | 9.8437 ± 0.242148 (W 0.348666) | - | 🔵 colmat 6.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.44634 ± 0.00777413 (W 0.00528006) | 4.01607 ± 0.0158002 (W 0.041479) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.029369 ± 0.00032187 (W 0.000554193) | 0.030139 ± 0.000141774 (W 0.000409475) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028939 ± 0.000190875 (W 0.000160057) | 0.02572 ± 0.000179862 (W 0.000349161) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059888 ± 0.000700643 (W 0.00133592) | 0.072798 ± 0.000886247 (W 0.00141522) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.067838 ± 0.000545583 (W 0.00167035) | 0.062358 ± 0.000108167 (W 0.00114036) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/32`, `lu/512`, `lu/64`, `lu/96`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.198434 ± 0.000435232 (W 0.00114672) | 0.232842 ± 0.000380307 (W 0.00178611) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.227443 ± 0.000777453 (W 0.00162285) | 0.252492 ± 0.00050659 (W 0.00121176) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.837854 ± 0.00486299 (W 0.00280772) | 2.25851 ± 0.00681539 (W 0.00858652) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.01431 ± 0.00359406 (W 0.00273523) | 2.17932 ± 0.00694069 (W 0.00636616) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.00824 ± 6.65833e-05 (W 2.38181e-05) | 0.00703 ± 7.80833e-05 (W 5.79845e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01079 ± 4.6694e-05 (W 5.71682e-05) | 0.00828 ± 0.000130128 (W 3.53313e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n512/b1` | 3.99814 ± 0.0731372 (W 0.00852559) | 12.964 ± 0.0609326 (W 0.0144032) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.7687 ± 0.0134757 (W 0.0132512) | 14.1447 ± 0.620881 (W 0.0157311) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.037449 ± 0.000141529 (W 0.000105053) | 0.034759 ± 0.000223681 (W 7.78601e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045028 ± 8.01686e-05 (W 0.000172039) | 0.037789 ± 0.000174738 (W 4.51021e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.112897 ± 0.000466112 (W 0.000415364) | 0.099437 ± 0.000208407 (W 0.000961694) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.137656 ± 0.00044112 (W 0.00160068) | 0.108626 ± 0.000223249 (W 0.00154448) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/32`, `full_piv_lu/512`, `full_piv_lu/64`, `full_piv_lu/96`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, square

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.079888 ± 0.000273332 (W 0.00379547) | 0.164085 ± 0.00136333 (W 0.00110221) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.100747 ± 0.000155885 (W 0.000327089) | 0.123246 ± 0.000844413 (W 0.00110355) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.33402 ± 0.000508744 (W 0.00166891) | 1.16629 ± 0.00972156 (W 0.0206789) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.378878 ± 0.00123488 (W 0.00126027) | 0.537553 ± 0.00586605 (W 0.00473504) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n32/b1` | 0.007869 ± 7.17658e-05 (W 5.81403e-05) | 0.00732 ± 5.80259e-05 (W 4.00649e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00956 ± 2.51661e-05 (W 0.000126824) | 0.0073 ± 0.00011576 (W 0.000136961) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n512/b1` | 1.39393 ± 0.00577093 (W 0.00182962) | 7.1651 ± 0.0933476 (W 0.146417) | - | 🔵 colmat 5.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.66999 ± 0.0160766 (W 0.00163945) | 3.84872 ± 0.00967525 (W 0.0393321) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.027439 ± 0.000223383 (W 0.000270213) | 0.031319 ± 6.02771e-05 (W 0.000325038) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030739 ± 0.000115326 (W 0.000111131) | 0.027039 ± 5.0797e-05 (W 0.000573742) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.052649 ± 0.00019975 (W 0.00060984) | 0.072538 ± 0.000617333 (W 0.000319758) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067678 ± 9.60902e-05 (W 0.0016848) | 0.061468 ± 0.000228546 (W 0.000468636) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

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
- command: `/home/shinaoka/work/p378.1-colmat516/harness/scripts/record_run.py evo2-zen5-16c-smt-off p378-516-grid --vendor openblas --checkout /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/colmat-before --upstream /home/shinaoka/projects/workers/evo-w13/p378.1-colmat516/upstream-faer --regimes square --threads 4 --engines colmat,faer,lapack-openblas --reps 5 --aa 3 --prime-ms 250 --label p378.1-516-before-gridsq-4t-r2-j10279 --job-id 10279 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/p378-516-grid/20261231T010444Z-p378.1-516-before-gridsq-4t-r2-j10279/`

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
  - 4T: min 2000000 kHz, mean 2927624.531 kHz, median 2969199.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 2355 sample(s))  **WARNING: run0-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-square-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (207 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:33:12.177180Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.81%, worst 6035.94% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 60 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00139 ± 2.51661e-05 (W 1.58114e-05) | 0.004869 ± 0.1696 (W 0.000629222) | 0.0009 ± 1.1547e-05 (W 2.70185e-05) | · | 🔴 colmat 1.54× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00293 ± 3.21455e-05 (W 5.98331e-05) | 0.00629 ± 0.000341223 (W 0.000413113) | 0.00333 ± 1.52753e-05 (W 3.81602e-05) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00603 ± 8.88819e-05 (W 0.000151136) | 0.010949 ± 0.00052017 (W 0.00055755) | 0.005019 ± 1.51767e-05 (W 7.22925e-05) | 🔵 colmat 1.82× faster than `faer` | 🔴 colmat 1.20× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00838 ± 0.000229129 (W 0.000336045) | 0.01557 ± 0.000331718 (W 0.000373305) | 0.00964 ± 6.55006e-05 (W 0.000469656) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015649 ± 0.000325054 (W 0.000205843) | 0.021389 ± 0.000398711 (W 0.000589718) | 0.01699 ± 0.000151659 (W 0.000231679) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030379 ± 0.000156312 (W 0.000276232) | 0.34198 ± 0.002783 (W 0.00421591) | 0.032209 ± 0.000315331 (W 0.000258418) | 🔵 colmat 11.26× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.088647 ± 0.00028746 (W 0.000402206) | 0.489664 ± 0.00106922 (W 0.00401179) | 0.093437 ± 0.0022263 (W 0.00144566) | 🔵 colmat 5.52× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` (marginal: spread 0.88 of the difference) |  |
| `gemm/512x512x512/b1` | 0.483375 ± 0.00465664 (W 0.00569247) | 0.796805 ± 0.00457902 (W 0.00840771) | 0.419757 ± 0.00458505 (W 0.00343572) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.3097 ± 0.0227601 (W 0.0618096) | 1.93256 ± 0.0165841 (W 0.0711346) | 0.698728 ± 0.0992247 (W 0.00229486) | 🔵 colmat 1.48× faster than `faer` | 🔴 colmat 1.87× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037329 ± 0.000154457 (W 0.000612953) | 0.210923 ± 0.00190154 (W 0.00231054) | 0.053688 ± 0.000740023 (W 0.00058568) | 🔵 colmat 5.65× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.071177 ± 0.000340216 (W 0.00176234) | 0.148235 ± 0.00135389 (W 0.00444838) | 0.072807 ± 0.00101649 (W 0.000784838) | 🔵 colmat 2.08× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038419 ± 0.000246516 (W 0.000536528) | 0.160174 ± 0.00270135 (W 0.0143309) | 0.038269 ± 0.000103923 (W 0.000335844) | 🔵 colmat 4.17× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034879 ± 0.000219561 (W 0.000345773) | 0.048109 ± 0.000575845 (W 0.00165873) | 0.041748 ± 0.00013631 (W 0.000445027) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 1e-05 (W 1.09545e-05) | 0.00486 ± 0.000260832 (W 0.000438787) | 0.0009 ± 5.7735e-06 (W 2.94958e-05) | 🔵 colmat 3.42× faster than `faer` | 🔴 colmat 1.58× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00314 ± 3.21455e-05 (W 4.03733e-05) | 0.00631 ± 0.000335107 (W 0.000545142) | 0.00334 ± 1.1547e-05 (W 9.39904e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005829 ± 6.05007e-05 (W 0.000144745) | 0.01151 ± 0.000454313 (W 0.000482266) | 0.00503 ± 4e-05 (W 7.10577e-05) | 🔵 colmat 1.97× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007729 ± 0.000127189 (W 0.000119479) | 0.015169 ± 0.000528025 (W 0.000514136) | 0.00974 ± 0.00033439 (W 0.000757237) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01498 ± 0.000201329 (W 0.000197221) | 0.021379 ± 0.000554695 (W 0.000417066) | 0.01707 ± 9.0813e-05 (W 0.000260033) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030399 ± 0.000257747 (W 0.000191755) | 0.344999 ± 0.00465733 (W 0.00506214) | 0.032079 ± 0.000260576 (W 0.000295263) | 🔵 colmat 11.35× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.086657 ± 0.000725505 (W 0.000396636) | 0.489884 ± 0.000941929 (W 0.00389006) | 0.091557 ± 0.00309065 (W 0.000426587) | 🔵 colmat 5.65× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.483974 ± 0.00262427 (W 0.00497317) | 0.792795 ± 0.0449697 (W 0.0357441) | 0.430146 ± 0.00764347 (W 0.00374661) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.33953 ± 0.0232067 (W 0.0572933) | 1.92531 ± 0.00946611 (W 0.0810756) | 0.728697 ± 0.0602198 (W 0.0227435) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.84× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029249 ± 6e-05 (W 0.000184391) | 0.080507 ± 0.0013287 (W 0.00277227) | 0.034309 ± 0.000252864 (W 0.000295093) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.074698 ± 0.00028969 (W 0.000713265) | 0.200114 ± 0.00483087 (W 0.00609943) | 0.125156 ± 0.00085002 (W 0.00136147) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.035488 ± 0.000272446 (W 0.00172086) | 0.049218 ± 0.00047543 (W 0.00169991) | 0.042098 ± 0.000340162 (W 0.00117839) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038609 ± 0.000136504 (W 0.00130757) | 0.159635 ± 0.00173172 (W 0.0146012) | 0.038168 ± 0.000152699 (W 0.000319772) | 🔵 colmat 4.13× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00216 ± 5.68624e-05 (W 4.63681e-05) | 0.00331 ± 0 (W 3.22676e-05) | 0.00294 ± 9.64365e-05 (W 8.41439e-05) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00585 ± 0.000107858 (W 0.000126591) | 0.012299 ± 0.00020459 (W 0.000389263) | 0.00586 ± 2e-05 (W 7.27269e-05) | 🔵 colmat 2.10× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009359 ± 8.73689e-05 (W 0.000129547) | 0.017969 ± 0.000454511 (W 0.000378285) | 0.01251 ± 0.000277549 (W 0.000253014) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016669 ± 0.000130577 (W 0.000152805) | 0.021829 ± 0.000112694 (W 0.000507627) | 0.020439 ± 0.000702503 (W 0.000262671) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044879 ± 0.000158652 (W 0.00017016) | 0.057698 ± 0.000313422 (W 0.00091191) | 0.055858 ± 0.000251462 (W 0.000411605) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.100177 ± 0.000557165 (W 0.0002652) | 0.402957 ± 0.00274924 (W 0.0171345) | 0.148496 ± 0.000450962 (W 0.00147041) | 🔵 colmat 4.02× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.65906 ± 0.0257029 (W 0.00949336) | 0.933621 ± 0.00359491 (W 0.00827999) | 0.381918 ± 0.00100286 (W 0.00132343) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.73× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.15838 ± 0.00511048 (W 0.00681879) | 1.35827 ± 0.043183 (W 0.142399) | 1.10618 ± 0.00383603 (W 0.0180091) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.71 of the difference) | · | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.12982 ± 0.0298183 (W 0.0603391) | 3.14758 ± 0.0138979 (W 0.0551876) | 3.35515 ± 0.00656996 (W 0.0046688) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111506 ± 8.68351e-05 (W 0.000332524) | 0.31567 ± 0.000575865 (W 0.00285455) | 0.140076 ± 0.00275802 (W 0.00137823) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.138726 ± 0.000850706 (W 0.00214315) | 0.271511 ± 0.00117195 (W 0.00623824) | 0.139095 ± 0.00121624 (W 0.00157631) | 🔵 colmat 1.96× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.098417 ± 0.000240278 (W 0.000175642) | 0.253112 ± 0.00565808 (W 0.0105425) | 0.104856 ± 0.0002405 (W 0.000376698) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100307 ± 0.000563116 (W 0.00118622) | 0.116057 ± 0.00311203 (W 0.00234736) | 0.127566 ± 0.000153731 (W 0.00126118) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00226 ± 2.08167e-05 (W 5.94138e-05) | 0.00333 ± 1.1547e-05 (W 3.11448e-05) | 0.00285 ± 7e-05 (W 0.000100624) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006079 ± 5.74485e-05 (W 0.00012836) | 0.01252 ± 0.000235727 (W 0.000482265) | 0.00591 ± 7.81025e-05 (W 4.60239e-05) | 🔵 colmat 2.06× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00906 ± 0.000205183 (W 0.000246875) | 0.017399 ± 0.000312623 (W 0.000918846) | 0.01222 ± 8.32666e-05 (W 0.000283558) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016219 ± 0.000273478 (W 0.000170776) | 0.02177 ± 0.000245988 (W 0.000476671) | 0.02059 ± 5.91636e-05 (W 0.000225236) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043679 ± 0.000205468 (W 0.000355095) | 0.057538 ± 0.000275741 (W 0.000426926) | 0.055729 ± 0.000214888 (W 0.000456372) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099317 ± 0.00183326 (W 0.000237811) | 0.402877 ± 0.00145342 (W 0.00505005) | 0.149675 ± 0.000815537 (W 0.00140745) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.655069 ± 0.00288566 (W 0.00440476) | 0.93327 ± 0.00968698 (W 0.0861941) | 0.389958 ± 0.00436104 (W 0.000727045) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.15965 ± 0.00762017 (W 0.0375629) | 1.29884 ± 0.156593 (W 0.125746) | 1.0827 ± 0.0189222 (W 0.00186009) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.11143 ± 0.0694999 (W 0.0453445) | 3.1427 ± 0.0125822 (W 0.0614003) | 3.3807 ± 0.0490731 (W 0.00426907) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101497 ± 0.00095115 (W 0.000626159) | 1.91676 ± 0.106446 (W 0.101288) | 0.123536 ± 0.00275951 (W 0.0012718) | 🔵 colmat 18.88× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.150545 ± 0.00199731 (W 0.00289059) | 0.33189 ± 0.00717339 (W 0.00792741) | 0.3156 ± 0.00128765 (W 0.00539421) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.099766 ± 0.000332315 (W 0.000979402) | 0.116626 ± 0.000119039 (W 0.00940365) | 0.128166 ± 0.000802994 (W 0.00170413) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098247 ± 0.000481802 (W 0.000269221) | 0.253862 ± 0.00652669 (W 0.0100483) | 0.105037 ± 0.000326354 (W 0.000847553) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 5.7735e-06 (W 3.49285e-05) | 0.00486 ± 0.000421604 (W 0.00027179) | 0.00659 ± 5.19615e-06 (W 0.000267918) | 🔵 colmat 7.48× faster than `faer` | 🔵 colmat 10.14× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00251 ± 3.60555e-05 (W 6.37966e-05) | 0.0051 ± 0.000303535 (W 0.00039119) | 0.006699 ± 0.000344515 (W 0.000652339) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0044 ± 7.20902e-05 (W 4.14729e-05) | 0.007 ± 0.000504777 (W 0.00054363) | 0.00807 ± 0.000317916 (W 0.000277883) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0071 ± 0.0001861 (W 0.000132001) | 0.01023 ± 0.000302176 (W 0.0005992) | 0.00929 ± 0.000213776 (W 0.000297791) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00915 ± 0.000162583 (W 7.48218e-05) | 0.019879 ± 0.000366279 (W 0.000752325) | 0.01315 ± 2.51661e-05 (W 0.00316054) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017929 ± 0.00030749 (W 0.000231705) | 0.395617 ± 0.00475642 (W 0.00724208) | 0.0188 ± 0.000144777 (W 0.000288746) | 🔵 colmat 22.07× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045628 ± 0.000199767 (W 0.000207076) | 0.64447 ± 0.00178777 (W 0.00879988) | 0.058158 ± 0.000231467 (W 0.00110287) | 🔵 colmat 14.12× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.105777 ± 0.00123913 (W 0.000344774) | 0.885792 ± 0.129835 (W 0.228314) | 0.138805 ± 0.00539032 (W 0.000896198) | 🔵 colmat 8.37× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.672328 ± 0.00335129 (W 0.00681463) | 1.15381 ± 0.00230219 (W 0.00629479) | 0.434766 ± 0.00106226 (W 0.00175786) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031239 ± 0.000215716 (W 0.000110318) | 0.198084 ± 0.00229095 (W 0.00256161) | 0.059988 ± 0.000299388 (W 0.000260429) | 🔵 colmat 6.34× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.053039 ± 0.000261496 (W 0.000273421) | 0.082368 ± 0.00232515 (W 0.00303337) | 0.057498 ± 0.000152753 (W 0.000449032) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.0193 ± 0.000495295 (W 0.000375714) | 0.084787 ± 0.000576799 (W 0.00144708) | 0.02126 ± 0.000312165 (W 0.000248806) | 🔵 colmat 4.39× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02289 ± 0.000170471 (W 0.000260064) | 0.025829 ± 0.00126374 (W 0.000613622) | 0.024509 ± 0.000234592 (W 0.000231282) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.79 of the difference) | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.52753e-05 (W 3.57771e-05) | 0.00484 ± 0.000185572 (W 0.000238856) | 0.00674 ± 4.72582e-05 (W 0.000366114) | 🔵 colmat 7.45× faster than `faer` | 🔵 colmat 10.37× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00244 ± 7.02377e-05 (W 7.44983e-05) | 0.00532 ± 8.3865e-05 (W 0.00042775) | 0.00686 ± 6.75056e-05 (W 0.000286439) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00327 ± 3.05505e-05 (W 4.09878e-05) | 0.00735 ± 0.000349619 (W 0.000551143) | 0.00808 ± 0.000157672 (W 0.000319996) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00617 ± 0.000282902 (W 0.000103938) | 0.011069 ± 0.000380145 (W 0.000962664) | 0.00928 ± 0.000255016 (W 0.000177486) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009109 ± 6.5041e-05 (W 0.000150835) | 0.01989 ± 0.000285553 (W 0.000565774) | 0.01315 ± 0.000121025 (W 0.000304249) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016739 ± 0.0001355 (W 0.000528137) | 0.393448 ± 0.00206214 (W 0.00534923) | 0.01878 ± 3.21455e-05 (W 0.000383495) | 🔵 colmat 23.50× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044268 ± 0.000273008 (W 0.000279572) | 0.640109 ± 0.00153237 (W 0.00417553) | 0.058348 ± 0.000670249 (W 0.00159739) | 🔵 colmat 14.46× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104366 ± 0.00013027 (W 0.000314592) | 0.768756 ± 0.0166659 (W 0.131084) | 0.136136 ± 0.00492787 (W 0.00183899) | 🔵 colmat 7.37× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.675059 ± 0.00183778 (W 0.00678786) | 1.15538 ± 0.00596314 (W 0.00539523) | 0.441056 ± 0.0052051 (W 0.00199877) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027189 ± 0.000391067 (W 0.000232) | 0.471705 ± 0.0176657 (W 0.0324886) | 0.038209 ± 0.000239653 (W 0.000280409) | 🔵 colmat 17.35× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.057258 ± 0.00300802 (W 0.00107948) | 0.074098 ± 0.00503637 (W 0.00900697) | 0.052019 ± 0.00187237 (W 0.0010515) | 🔵 colmat 1.29× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.02357 ± 0.000164895 (W 0.000400526) | 0.0272 ± 0.000693138 (W 0.000784443) | 0.024169 ± 0.000286182 (W 0.000600584) | 🔵 colmat 1.15× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01976 ± 0.000590218 (W 0.000831281) | 0.082798 ± 0.000752669 (W 0.00168046) | 0.020799 ± 0.000302379 (W 0.000309544) | 🔵 colmat 4.19× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00197 ± 8.66025e-05 (W 1.41421e-05) | 0.00495 ± 0.000268576 (W 0.000462839) | 0.00268 ± 2.64575e-05 (W 9.20326e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00492 ± 3e-05 (W 5.65703e-05) | 0.00953 ± 0.00018791 (W 0.000621913) | 0.003979 ± 2.28108e-05 (W 5.0052e-05) | 🔵 colmat 1.94× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00977 ± 0.000103184 (W 0.000255443) | 0.01735 ± 0.000523842 (W 0.000593053) | 0.009189 ± 0.000109409 (W 0.0002039) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010339 ± 0.000186897 (W 0.000167408) | 0.021239 ± 0.000175529 (W 0.000365906) | 0.012959 ± 0.000192147 (W 0.000265502) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024399 ± 0.000179536 (W 0.00178196) | 0.030639 ± 0.000495412 (W 0.000470776) | 0.02631 ± 7.78481e-05 (W 0.000347102) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.93 of the difference) |  |
| `gemm/256x256x256/b1` | 0.052048 ± 0.000443314 (W 0.000288999) | 0.351449 ± 0.00306347 (W 0.00608666) | 0.055218 ± 7.5368e-05 (W 0.000407333) | 🔵 colmat 6.75× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.161975 ± 0.000339554 (W 0.00133495) | 0.551732 ± 0.00169587 (W 0.00436472) | 0.163395 ± 0.00187089 (W 0.00130015) | 🔵 colmat 3.41× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.671889 ± 0.00479207 (W 0.00417696) | 0.966499 ± 0.0117849 (W 0.033011) | 0.998978 ± 0.0191166 (W 0.00375273) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.94503 ± 0.00225617 (W 0.0232847) | 2.5121 ± 0.00436753 (W 0.0669978) | 1.47778 ± 0.095247 (W 0.458159) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.32× slower than `lapack-aocl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064358 ± 0.000138684 (W 0.000393789) | 0.30699 ± 0.0006717 (W 0.00207626) | 0.068688 ± 0.00105458 (W 0.000463123) | 🔵 colmat 4.77× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.072217 ± 0.000548574 (W 0.00137854) | 0.153615 ± 0.00122826 (W 0.00211783) | 0.101497 ± 0.0103221 (W 0.00460806) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.053309 ± 0.000130908 (W 0.000187812) | 0.176804 ± 0.000346189 (W 0.0026818) | 0.053018 ± 0.000183576 (W 0.00039322) | 🔵 colmat 3.32× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052449 ± 0.000463908 (W 0.000176358) | 0.064518 ± 0.00202515 (W 0.0022976) | 0.069198 ± 0.000328938 (W 0.000516749) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 4.58258e-05 (W 1.78885e-05) | 0.0053 ± 0.000489531 (W 0.000488901) | 0.0027 ± 5.1316e-05 (W 0.000101833) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00367 ± 2.3094e-05 (W 3.47879e-05) | 0.009229 ± 0.000350072 (W 0.000587574) | 0.00392 ± 2.64575e-05 (W 5.44995e-05) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0068 ± 4.72582e-05 (W 9.99165e-05) | 0.01722 ± 0.00066955 (W 0.00281067) | 0.009329 ± 0.000172357 (W 0.000285144) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010139 ± 0.000198369 (W 0.000221459) | 0.021309 ± 0.0004395 (W 0.000650925) | 0.01315 ± 9.54481e-05 (W 0.000133706) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023729 ± 0.000135303 (W 0.000251361) | 0.030699 ± 0.000284312 (W 0.000384096) | 0.02649 ± 0.000273862 (W 0.000431068) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051839 ± 0.000224589 (W 0.000203225) | 0.351229 ± 0.0014095 (W 0.00659362) | 0.055468 ± 0.00209242 (W 0.00115071) | 🔵 colmat 6.78× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158125 ± 0.000470142 (W 0.00120427) | 0.552813 ± 0.000742316 (W 0.00344533) | 0.162595 ± 7.93725e-05 (W 0.0014667) | 🔵 colmat 3.50× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.668279 ± 0.000719328 (W 0.00345207) | 0.969009 ± 0.00506696 (W 0.0494821) | 1.00332 ± 0.00770552 (W 0.00359458) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.94443 ± 0.00253602 (W 0.0126889) | 2.50694 ± 0.0809821 (W 0.0190592) | 1.45712 ± 0.00715361 (W 0.0430454) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059239 ± 0.000699643 (W 0.000666423) | 0.955039 ± 0.0656329 (W 0.0474942) | 0.054218 ± 0.00019 (W 0.000286096) | 🔵 colmat 16.12× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074208 ± 9.80833e-05 (W 0.00165165) | 0.197894 ± 0.001495 (W 0.00651925) | 0.144815 ± 0.00175054 (W 0.0054708) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.052538 ± 0.000665117 (W 9.60849e-05) | 0.061338 ± 0.00119102 (W 0.00183024) | 0.068838 ± 0.000311769 (W 0.000356158) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053468 ± 0.000209588 (W 0.000223594) | 0.177164 ± 0.00164057 (W 0.016878) | 0.053198 ± 0.000127017 (W 0.00083966) | 🔵 colmat 3.31× faster than `faer` | · |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `eb5509c3976afe7b48d8090cf6605e40765cc2b8`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `ff1239845dfe968ccdac4f8e259b5831453b98197135a1b72873e3f95759bd5d`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-aocl-16t --job-id 10957 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T042707Z-p281.6-after-colmat-kernels-aocl-16t/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2957064.87 kHz, median 2972325.0 kHz; max 56.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1129 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (46 sample(s) across 7 cell(s); recorded; run kept).**
</details>

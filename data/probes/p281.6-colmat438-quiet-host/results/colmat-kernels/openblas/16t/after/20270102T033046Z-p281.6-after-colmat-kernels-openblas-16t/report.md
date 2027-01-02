# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:37:22.889166Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.63%, worst 547.95% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 57 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.58%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00149 ± 1.48436e-05 (W 1.51658e-05) | 0.00544 ± 0.0004386 (W 0.000370319) | 0.00078 ± 1e-05 (W 2.38747e-05) | 🔵 colmat 3.65× faster than `faer` | 🔴 colmat 1.91× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00308 ± 0.000259808 (W 0.000417433) | 0.00673 ± 0.00048182 (W 0.000706351) | 0.00576 ± 2.58908e-05 (W 2.59654e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00575 ± 8.5049e-05 (W 0.000142791) | 0.011159 ± 0.000260826 (W 0.000522804) | 0.019349 ± 0.000116477 (W 5.33507e-05) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007999 ± 8.12219e-05 (W 0.000214444) | 0.0152 ± 0.000190526 (W 0.000500241) | 0.013939 ± 0.000550009 (W 0.000418379) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015739 ± 0.000381838 (W 0.000308054) | 0.021599 ± 0.000277909 (W 0.000521751) | 0.030259 ± 0.000553444 (W 0.00078508) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030709 ± 0.000149778 (W 0.000253041) | 0.343309 ± 0.00164044 (W 0.00495841) | 0.047928 ± 0.000414769 (W 0.000510745) | 🔵 colmat 11.18× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.089217 ± 0.000234592 (W 0.000169665) | 0.489525 ± 0.00181414 (W 0.00447508) | 0.128796 ± 0.000639062 (W 0.00145819) | 🔵 colmat 5.49× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.483904 ± 0.00265006 (W 0.00415533) | 0.791445 ± 0.00820527 (W 0.0330121) | 0.29188 ± 0.00122974 (W 0.00229361) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.37078 ± 0.0102927 (W 0.0214419) | 1.9266 ± 0.00714724 (W 0.0706928) | 0.828044 ± 0.00474204 (W 0.00319574) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037749 ± 0.000389423 (W 0.000822834) | 0.209094 ± 0.0031627 (W 0.00271793) | 0.129126 ± 0.000602246 (W 0.000565906) | 🔵 colmat 5.54× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.071578 ± 0.000181678 (W 0.000899622) | 0.148185 ± 0.000370045 (W 0.00489914) | 0.074948 ± 0.000104835 (W 0.000615089) | 🔵 colmat 2.07× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038459 ± 0.000411015 (W 0.00328728) | 0.161225 ± 0.0012154 (W 0.0029242) | 0.056458 ± 0.000187172 (W 0.000256671) | 🔵 colmat 4.19× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035849 ± 0.00151001 (W 0.00138771) | 0.048568 ± 0.000877172 (W 0.00173426) | 0.067128 ± 0.000945727 (W 0.00127457) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 2.64575e-05 (W 2.12132e-05) | 0.00501 ± 0.000221518 (W 0.000431215) | 0.00078 ± 1.52753e-05 (W 2.44949e-05) | 🔵 colmat 3.53× faster than `faer` | 🔴 colmat 1.82× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00314 ± 3.51188e-05 (W 0.000464177) | 0.00631 ± 0.00071143 (W 0.000535276) | 0.00577 ± 1.52753e-05 (W 3.15151e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00582 ± 0.000201329 (W 0.00020352) | 0.01148 ± 0.00028085 (W 0.000584604) | 0.01953 ± 0.00012822 (W 0.000957696) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007819 ± 0.000352435 (W 0.000136975) | 0.01464 ± 0.00074242 (W 0.000294904) | 0.014079 ± 0.000203929 (W 0.000334841) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015119 ± 0.000184057 (W 0.000197574) | 0.02127 ± 0.000270519 (W 0.000594765) | 0.030089 ± 0.000576628 (W 0.000383085) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.99× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030529 ± 8.02081e-05 (W 0.000201445) | 0.348719 ± 0.0016142 (W 0.00537773) | 0.048409 ± 0.000100167 (W 0.000405505) | 🔵 colmat 11.42× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.086937 ± 0.000525008 (W 0.000371433) | 0.487925 ± 0.00246277 (W 0.00308748) | 0.128606 ± 0.000386566 (W 0.000954866) | 🔵 colmat 5.61× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.486435 ± 0.00291097 (W 0.00510581) | 0.797955 ± 0.0038379 (W 0.0360076) | 0.293151 ± 0.00174969 (W 0.00117779) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.33942 ± 0.0264406 (W 0.0421043) | 1.93346 ± 0.0286308 (W 0.0503156) | 0.826724 ± 0.00388933 (W 0.110707) | 🔵 colmat 1.44× faster than `faer` | 🔴 colmat 1.62× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029699 ± 0.000522526 (W 0.000427376) | 0.080028 ± 0.00278079 (W 0.0017507) | 0.061988 ± 0.000222336 (W 0.000745842) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074088 ± 0.000600247 (W 0.00159125) | 0.195074 ± 0.00418181 (W 0.00921883) | 0.106907 ± 0.000540713 (W 0.00110737) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.035779 ± 0.00186118 (W 0.00221803) | 0.050339 ± 0.00107056 (W 0.000858648) | 0.066148 ± 0.000221886 (W 0.000296781) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038499 ± 0.000115902 (W 0.00284174) | 0.160635 ± 0.00178018 (W 0.0123816) | 0.056858 ± 0.000196554 (W 0.000280357) | 🔵 colmat 4.17× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00217 ± 5.50757e-05 (W 3.2912e-05) | 0.00326 ± 1.48436e-05 (W 3.00865e-05) | 0.00455 ± 2.0664e-05 (W 2.72433e-05) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.005769 ± 0.00012108 (W 0.000149794) | 0.012809 ± 0.000329257 (W 0.000511004) | 0.0108 ± 8.14269e-05 (W 0.000272984) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00946 ± 5.2915e-05 (W 0.000108808) | 0.01711 ± 0.000154457 (W 0.000950303) | 0.02252 ± 5.00033e-05 (W 0.000223182) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01667 ± 0.000219819 (W 0.000228316) | 0.022069 ± 0.000127671 (W 0.000368083) | 0.037579 ± 0.000485572 (W 0.000321888) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045229 ± 0.000104484 (W 0.000218994) | 0.059069 ± 0.000529132 (W 0.00077824) | 0.072808 ± 0.000263122 (W 0.000285151) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.100757 ± 0.000687895 (W 0.00125237) | 0.403027 ± 0.000575292 (W 0.0067284) | 0.154275 ± 0.000444725 (W 0.00107677) | 🔵 colmat 4.00× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.657449 ± 0.0233696 (W 0.00434091) | 0.935141 ± 0.00412174 (W 0.00352991) | 0.462795 ± 0.000616523 (W 0.00180439) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.16397 ± 0.00614902 (W 0.0329458) | 1.35877 ± 0.00332997 (W 0.116317) | 1.07071 ± 0.0018529 (W 0.00298049) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 3.1412 ± 0.0536503 (W 0.0614915) | 3.14021 ± 0.00897157 (W 0.0613421) | 3.33622 ± 0.017437 (W 0.00797922) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111257 ± 0.000970339 (W 0.000361358) | 0.316979 ± 0.00325839 (W 0.00464129) | 0.370648 ± 0.00160091 (W 0.00213524) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 3.33× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.138216 ± 0.00336918 (W 0.00366706) | 0.270981 ± 0.00263661 (W 0.00342677) | 0.284281 ± 0.0137999 (W 0.00461985) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099637 ± 0.000508436 (W 0.000230043) | 0.259492 ± 0.00689573 (W 0.0129192) | 0.178034 ± 0.000800744 (W 0.000839606) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.101317 ± 0.000556088 (W 0.000220817) | 0.116506 ± 0.00118133 (W 0.00141403) | 0.204023 ± 0.00186797 (W 0.00349001) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00217 ± 6.65833e-05 (W 3.08221e-05) | 0.003279 ± 5.19615e-06 (W 3.1356e-05) | 0.00455 ± 5.7735e-07 (W 1.94216e-05) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0062 ± 5.56776e-05 (W 0.000154972) | 0.01255 ± 0.000302253 (W 0.000417808) | 0.010719 ± 0.000120001 (W 0.000212229) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00938 ± 0.000201321 (W 0.000226729) | 0.01823 ± 0.000232451 (W 0.000254107) | 0.022679 ± 0.000269072 (W 0.00019224) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016779 ± 3.00056e-05 (W 0.000140689) | 0.021699 ± 0.000153657 (W 0.000595225) | 0.037709 ± 0.000300888 (W 0.000368319) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043849 ± 0.000307896 (W 0.000176525) | 0.057958 ± 0.000480729 (W 0.000511063) | 0.073038 ± 0.000176163 (W 0.000278399) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099697 ± 0.000520032 (W 0.000252569) | 0.403917 ± 0.00131978 (W 0.0220833) | 0.154016 ± 0.000297232 (W 0.00146558) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.65497 ± 0.00136668 (W 0.00692555) | 0.932941 ± 0.0030126 (W 0.0269846) | 0.461966 ± 0.000210658 (W 0.00206268) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.16048 ± 0.00299927 (W 0.0329653) | 1.35351 ± 0.00688083 (W 0.129075) | 1.06403 ± 0.00113262 (W 0.00549927) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.67 of the difference) | 🔴 colmat 1.09× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 3.0927 ± 0.0804194 (W 0.056874) | 3.16193 ± 0.0364447 (W 0.0652703) | 3.32429 ± 0.00777804 (W 0.00873296) | · | 🔵 colmat 1.07× faster than `lapack-openblas` (marginal: spread 0.60 of the difference) |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.103407 ± 0.000127017 (W 0.000932561) | 1.96549 ± 0.0458764 (W 0.29256) | 0.174904 ± 0.000370145 (W 0.0013453) | 🔵 colmat 19.01× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.148545 ± 0.00191008 (W 0.00303386) | 0.334339 ± 0.00473209 (W 0.010309) | 0.344949 ± 0.00343506 (W 0.0142815) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.101907 ± 7.50555e-05 (W 0.000499617) | 0.116197 ± 0.000783031 (W 0.00189287) | 0.204693 ± 0.00111456 (W 0.0024858) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099377 ± 0.000249092 (W 0.000343773) | 0.252852 ± 0.00593652 (W 0.0105788) | 0.177924 ± 0.000258529 (W 0.000942958) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1.52753e-05 (W 2.88097e-05) | 0.00498 ± 0.000236925 (W 0.000415054) | 0.00045 ± 5.7735e-06 (W 1.78885e-05) | 🔵 colmat 7.66× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00239 ± 0.000110151 (W 0.000710577) | 0.00524 ± 0.000188768 (W 0.000503766) | 0.00288 ± 5.7735e-06 (W 2.94958e-05) | 🔵 colmat 2.19× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00452 ± 8.5049e-05 (W 3.71484e-05) | 0.00672 ± 0.000255408 (W 0.00047277) | 0.009599 ± 2.12211e-05 (W 2.76641e-05) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00743 ± 0.000363658 (W 9.90571e-05) | 0.01041 ± 0.000345881 (W 0.000546629) | 0.00824 ± 0.00013 (W 0.000430039) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009229 ± 0.000104644 (W 9.9107e-05) | 0.01976 ± 0.000161577 (W 0.000614657) | 0.01986 ± 0.00116113 (W 0.00132764) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018219 ± 0.000185086 (W 0.000318274) | 0.395247 ± 0.00220954 (W 0.00574311) | 0.027329 ± 0.000542863 (W 0.000531818) | 🔵 colmat 21.69× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.046009 ± 0.000203634 (W 0.000373948) | 0.643349 ± 0.00162976 (W 0.00725668) | 0.063978 ± 0.000102144 (W 0.00101618) | 🔵 colmat 13.98× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104986 ± 0.000261598 (W 0.000193642) | 0.819094 ± 0.0431845 (W 0.128698) | 0.136485 ± 0.000993242 (W 0.000945504) | 🔵 colmat 7.80× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.676419 ± 0.00300562 (W 0.00583616) | 1.15623 ± 0.00732382 (W 0.0490354) | 0.377608 ± 0.0012079 (W 0.0035096) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.79× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031759 ± 0.100468 (W 0.152941) | 0.199014 ± 0.00507821 (W 0.00194869) | 0.066278 ± 0.000651639 (W 0.00125786) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.053498 ± 0.0154818 (W 0.000302141) | 0.084767 ± 0.0010061 (W 0.00242798) | 0.054249 ± 0.000204696 (W 0.000411193) | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.86 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.019479 ± 0.000221435 (W 0.000802892) | 0.082298 ± 0.00147818 (W 0.00257599) | 0.030319 ± 0.000225462 (W 0.000931628) | 🔵 colmat 4.22× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02383 ± 0.000230153 (W 0.000374802) | 0.026539 ± 0.000343948 (W 0.00109455) | 0.050198 ± 0.00087474 (W 0.00149167) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 4.3589e-05 (W 3.20936e-05) | 0.00528 ± 0.000272213 (W 0.000360874) | 0.00044 ± 5.7735e-06 (W 1.67332e-05) | 🔵 colmat 8.12× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00241 ± 8.62168e-05 (W 6.46529e-05) | 0.00572 ± 0.000372903 (W 0.000356534) | 0.00288 ± 1.09697e-05 (W 2.51635e-05) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0033 ± 6.02771e-05 (W 4.08069e-05) | 0.00717 ± 0.000581922 (W 0.000417433) | 0.00958 ± 0.00010116 (W 3.38275e-05) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0058 ± 0.000520577 (W 0.000243424) | 0.01063 ± 0.000369919 (W 0.000463683) | 0.00821 ± 0.000456326 (W 0.000858259) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009299 ± 0.00025756 (W 0.000325606) | 0.0199 ± 0.000487771 (W 0.000372735) | 0.018449 ± 0.000692517 (W 0.000936103) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.0169 ± 0.000103346 (W 0.000251651) | 0.397857 ± 0.000649333 (W 0.00442187) | 0.027009 ± 0.000122202 (W 0.000559017) | 🔵 colmat 23.54× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044899 ± 0.000264664 (W 0.000369977) | 0.645309 ± 0.0257694 (W 0.00735218) | 0.063878 ± 0.000262107 (W 0.00102286) | 🔵 colmat 14.37× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.105267 ± 0.000424617 (W 0.00039457) | 0.795255 ± 0.0312839 (W 0.112341) | 0.135365 ± 0.00122578 (W 0.000812791) | 🔵 colmat 7.55× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.677608 ± 0.00223482 (W 0.00492888) | 1.15844 ± 0.0068477 (W 0.0132577) | 0.376538 ± 0.000508462 (W 0.00129513) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027699 ± 0.000425793 (W 0.000234263) | 0.487424 ± 0.0142115 (W 0.0335162) | 0.032699 ± 0.00130024 (W 0.00103888) | 🔵 colmat 17.60× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053609 ± 0.000442199 (W 0.00119162) | 0.072077 ± 0.00101893 (W 0.00579249) | 0.092077 ± 0.00149089 (W 0.00479313) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.02315 ± 0.000317228 (W 0.000444913) | 0.02697 ± 0.000433002 (W 0.00102955) | 0.050698 ± 0.000250294 (W 0.000894351) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01973 ± 0.000236644 (W 0.000332038) | 0.083437 ± 0.000289194 (W 0.00236148) | 0.030209 ± 0.000157162 (W 0.00033877) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00203 ± 3.82143e-05 (W 2.38998e-05) | 0.0053 ± 0.000170392 (W 0.000346933) | 0.00228 ± 5.7735e-06 (W 1.92354e-05) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00489 ± 0.000381576 (W 8.10555e-05) | 0.01008 ± 0.000291433 (W 0.000361752) | 0.0052 ± 0.00015308 (W 0.000127194) | 🔵 colmat 2.06× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00973 ± 0.00013 (W 0.000173557) | 0.016609 ± 0.000533135 (W 0.000582058) | 0.01107 ± 6.40859e-05 (W 0.000139048) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0108 ± 0.000199249 (W 0.000198321) | 0.02151 ± 0.000718965 (W 0.000214917) | 0.01819 ± 3.84318e-05 (W 0.000308057) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02474 ± 0.000205029 (W 0.000125575) | 0.030759 ± 1.1547e-05 (W 0.000300716) | 0.036709 ± 0.000361156 (W 0.000628872) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052468 ± 0.000200716 (W 0.000134738) | 0.352289 ± 0.00227617 (W 0.00452918) | 0.068308 ± 0.000548489 (W 0.000485129) | 🔵 colmat 6.71× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.162194 ± 0.000147751 (W 0.00112193) | 0.552692 ± 0.00154991 (W 0.0030339) | 0.196243 ± 0.000434615 (W 0.00115688) | 🔵 colmat 3.41× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669999 ± 0.00125072 (W 0.00510613) | 0.973009 ± 0.0279735 (W 0.00747346) | 0.533963 ± 0.00123419 (W 0.00276999) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.25× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.94966 ± 0.00249754 (W 0.0565952) | 2.51744 ± 0.00533595 (W 0.0143353) | 1.37481 ± 0.00341215 (W 0.00306167) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064078 ± 0.000285365 (W 0.000431254) | 0.308721 ± 0.00256329 (W 0.00322306) | 0.160495 ± 0.000931146 (W 0.00154736) | 🔵 colmat 4.82× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.072688 ± 0.000911501 (W 0.00180086) | 0.156235 ± 0.00162488 (W 0.00294909) | 0.133076 ± 0.000542248 (W 0.00140088) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.053659 ± 0.000122882 (W 0.000288351) | 0.174725 ± 0.00113839 (W 0.00355344) | 0.084197 ± 0.000490847 (W 0.000441549) | 🔵 colmat 3.26× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052909 ± 0.000440038 (W 0.00035826) | 0.062238 ± 0.00254363 (W 0.00137832) | 0.107476 ± 0.00518037 (W 0.00196121) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00176 ± 3.05505e-05 (W 3.63318e-05) | 0.00549 ± 9.05005e-05 (W 0.000417106) | 0.00226 ± 5.7735e-06 (W 2.34521e-05) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00368 ± 4.10731e-05 (W 3.84708e-05) | 0.009839 ± 0.000406141 (W 0.00074619) | 0.0054 ± 3.05014e-05 (W 0.000135957) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00683 ± 0.000202978 (W 0.000120026) | 0.017069 ± 0.000222262 (W 0.000727097) | 0.011049 ± 6.30106e-05 (W 0.000225657) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010599 ± 0.000361156 (W 0.00014133) | 0.021399 ± 0.000744464 (W 0.000394484) | 0.018189 ± 0.000262945 (W 0.00018068) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024089 ± 0.00032991 (W 0.000238129) | 0.030939 ± 0.000217332 (W 0.000617722) | 0.036379 ± 0.000187705 (W 0.000424416) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.052068 ± 5.7735e-06 (W 0.000219646) | 0.354438 ± 0.00201155 (W 0.00910733) | 0.067598 ± 0.000138564 (W 0.000328481) | 🔵 colmat 6.81× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.159075 ± 0.171268 (W 0.095368) | 0.551663 ± 0.00197576 (W 0.00335244) | 0.196434 ± 0.000615922 (W 0.00108214) | 🔵 colmat 3.47× faster than `faer` (marginal: spread 0.76 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.668509 ± 0.00109801 (W 0.00246649) | 0.971769 ± 0.00657288 (W 0.00865752) | 0.494585 ± 0.00167285 (W 0.00314013) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.94843 ± 0.00745032 (W 0.0801131) | 2.51705 ± 0.00155558 (W 0.00735678) | 1.36549 ± 0.00738308 (W 0.00170594) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.43× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059938 ± 0.000505866 (W 0.000506577) | 0.92732 ± 0.0149127 (W 0.0759438) | 0.081558 ± 0.000632725 (W 0.000778205) | 🔵 colmat 15.47× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.074928 ± 0.000514516 (W 0.00154606) | 0.194833 ± 0.0041555 (W 0.00579456) | 0.158925 ± 0.0043453 (W 0.00736191) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053088 ± 0.000154759 (W 0.000241604) | 0.065498 ± 0.00208976 (W 0.00174231) | 0.102346 ± 0.00246715 (W 0.00210881) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053639 ± 0.000246901 (W 0.00014431) | 0.177834 ± 0.00150684 (W 0.00361151) | 0.084378 ± 4.74377e-05 (W 0.000995889) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `-` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `8237bb8201f196ad799a0f0598a8930057ef8da7`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `0d18e608948629055c717d52be3aa967871fe6513222a93888212cab416f772f`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-openblas-16t --job-id 10953 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T033046Z-p281.6-after-colmat-kernels-openblas-16t/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2899181.811 kHz, median 2970831.5 kHz; max 55.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1229 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (170 sample(s) across 9 cell(s); recorded; run kept).**
</details>

# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T21:54:05.557838Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.07%, worst 659.40% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 62 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.74%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 5.2915e-05 (W 5.1672e-05) | 0.00526 ± 0.000111355 (W 0.000447656) | 0.0009 ± 5.7735e-06 (W 2.38747e-05) | 🔵 colmat 5.48× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0035 ± 0.000140119 (W 0.000134425) | 0.006639 ± 0.00078905 (W 0.000570183) | 0.00318 ± 6.35085e-06 (W 6.90652e-05) | 🔵 colmat 1.90× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` (marginal: spread 0.84 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00434 ± 0.00138284 (W 0.000123714) | 0.01056 ± 0.000274646 (W 0.000682937) | 0.0049 ± 1.73205e-05 (W 0.00010532) | 🔵 colmat 2.43× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00658 ± 6.02522e-05 (W 0.000158582) | 0.014799 ± 0.000360051 (W 0.000398074) | 0.00893 ± 0.000157162 (W 0.000514101) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01514 ± 0.000259571 (W 0.000306909) | 0.0218 ± 0.00034451 (W 0.000693873) | 0.01602 ± 5.25389e-05 (W 0.000325822) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.029879 ± 0.000450444 (W 0.000286172) | 0.342629 ± 0.00178063 (W 0.00371427) | 0.031289 ± 0.000405257 (W 0.00126582) | 🔵 colmat 11.47× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.088157 ± 0.000444672 (W 0.000247348) | 0.488325 ± 0.00136487 (W 0.00400539) | 0.091597 ± 0.00272026 (W 0.000825633) | 🔵 colmat 5.54× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.484935 ± 0.00119098 (W 0.00445702) | 0.794225 ± 0.00400561 (W 0.0253386) | 0.427606 ± 0.00292308 (W 0.00327738) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.19485 ± 0.0058411 (W 0.00876391) | 1.9451 ± 0.0156506 (W 0.311447) | 0.845114 ± 0.0115807 (W 0.00190737) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037308 ± 0.000460066 (W 0.000576212) | 0.208254 ± 0.00144068 (W 0.0028075) | 0.052219 ± 0.000885368 (W 0.000282903) | 🔵 colmat 5.58× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.070438 ± 0.00047705 (W 0.00823253) | 0.149566 ± 0.00241293 (W 0.00418859) | 0.072368 ± 0.000380487 (W 0.00193015) | 🔵 colmat 2.12× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.037569 ± 0.000401149 (W 0.000425976) | 0.161575 ± 0.00166325 (W 0.00387102) | 0.037059 ± 0.000315647 (W 0.00034076) | 🔵 colmat 4.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034599 ± 0.000360046 (W 0.000331157) | 0.048869 ± 0.000882434 (W 0.000864786) | 0.040999 ± 0.000247023 (W 0.000487729) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 4.3589e-05 (W 3.20936e-05) | 0.00518 ± 0.0016481 (W 0.000337301) | 0.0009 ± 5.7735e-07 (W 2.96007e-05) | 🔵 colmat 5.34× faster than `faer` (marginal: spread 0.71 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00337 ± 7.63763e-05 (W 6.53085e-05) | 0.006589 ± 0.0005138 (W 0.000348364) | 0.00319 ± 4.04145e-05 (W 0.000130269) | 🔵 colmat 1.96× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0043 ± 0.000135277 (W 0.000112827) | 0.011399 ± 0.000404005 (W 0.000244578) | 0.00493 ± 5.7735e-06 (W 7.66368e-05) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00633 ± 5.85947e-05 (W 0.000159744) | 0.015099 ± 0.000270937 (W 0.000596497) | 0.00932 ± 0.000142116 (W 0.000432815) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014319 ± 4.33628e-05 (W 0.000201996) | 0.02134 ± 0.000135192 (W 0.000561761) | 0.016179 ± 0.000161122 (W 0.000323729) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030579 ± 0.000680392 (W 0.000180914) | 0.346489 ± 0.00320431 (W 0.00491218) | 0.031019 ± 0.00133551 (W 0.000356441) | 🔵 colmat 11.33× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.085437 ± 0.000122202 (W 0.000208967) | 0.486874 ± 0.0266874 (W 0.00767982) | 0.090137 ± 0.00192922 (W 0.00118345) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.488135 ± 0.00210488 (W 0.00369818) | 0.794645 ± 0.00122933 (W 0.0118182) | 0.424277 ± 0.00382107 (W 0.00610052) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.19539 ± 0.00368292 (W 0.00675761) | 1.91779 ± 0.01826 (W 0.0658662) | 0.845824 ± 0.00894289 (W 0.00226611) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028259 ± 0.000322335 (W 0.000146773) | 0.076268 ± 0.00298867 (W 0.00229438) | 0.032389 ± 0.00052259 (W 0.00030882) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.076278 ± 0.000446819 (W 0.00142029) | 0.198884 ± 0.00229053 (W 0.0114035) | 0.120886 ± 0.000644696 (W 0.001816) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.034919 ± 0.000222785 (W 0.000217488) | 0.049399 ± 0.000958713 (W 0.00178484) | 0.041309 ± 0.000196512 (W 0.000314492) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037398 ± 0.000257249 (W 0.00264229) | 0.157695 ± 0.00288578 (W 0.0169289) | 0.037269 ± 0.000591383 (W 0.000408757) | 🔵 colmat 4.22× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00306 ± 1e-05 (W 7.15136e-05) | 0.0033 ± 5.7735e-06 (W 2.03273e-05) | 0.00273 ± 5.50757e-05 (W 9.1214e-05) | 🔵 colmat 1.08× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00457 ± 8.49137e-05 (W 0.000134239) | 0.01242 ± 0.0472144 (W 0.000566909) | 0.00584 ± 3.21455e-05 (W 0.000184421) | · | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00842 ± 0.000187662 (W 0.000153311) | 0.01811 ± 3.61985e-05 (W 0.000726397) | 0.01177 ± 0.000610459 (W 0.000202902) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015919 ± 0.000228889 (W 0.000230335) | 0.021869 ± 8e-05 (W 0.000464471) | 0.01941 ± 0.0012137 (W 0.000387491) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044518 ± 0.000112429 (W 0.000215359) | 0.057758 ± 0.000486282 (W 0.000845086) | 0.054969 ± 0.000540303 (W 0.000586328) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099297 ± 0.000739617 (W 0.000350932) | 0.395998 ± 0.00687338 (W 0.0122949) | 0.150425 ± 0.00132515 (W 0.0011731) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.568163 ± 0.00253072 (W 0.00322758) | 0.934571 ± 0.0110381 (W 0.00594045) | 0.380648 ± 0.00521207 (W 0.00171935) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.09166 ± 0.00409727 (W 0.00486177) | 1.36111 ± 0.000565913 (W 0.124898) | 1.08956 ± 0.00380884 (W 0.00315387) | 🔵 colmat 1.25× faster than `faer` | · |  |
| `gemm/768x768x768/b1` | 3.15411 ± 0.047824 (W 0.0360887) | 3.16208 ± 0.049862 (W 0.0435793) | 3.33738 ± 0.00372882 (W 0.00810112) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110997 ± 0.000717379 (W 0.000447908) | 0.31742 ± 0.00227053 (W 0.00219876) | 0.141445 ± 0.00173506 (W 0.00121008) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.137615 ± 0.00209416 (W 0.00202869) | 0.270761 ± 0.0012778 (W 0.00149863) | 0.138475 ± 0.000280957 (W 0.0021177) | 🔵 colmat 1.97× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.097747 ± 0.000926841 (W 0.00116617) | 0.254632 ± 0.00283962 (W 0.0179878) | 0.104937 ± 0.00059864 (W 0.000666566) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099517 ± 0.000486433 (W 0.000442643) | 0.115877 ± 0.00108973 (W 0.00112503) | 0.126066 ± 0.000715052 (W 0.00115357) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00313 ± 6.4291e-05 (W 7.50333e-05) | 0.00331 ± 2.08167e-05 (W 2e-05) | 0.00284 ± 5.85947e-05 (W 6.06976e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.67 of the difference) | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00453 ± 7.13933e-05 (W 9.80418e-05) | 0.0117 ± 0.000804966 (W 0.000376452) | 0.00582 ± 5.56776e-05 (W 0.000144845) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00842 ± 0.000116863 (W 0.000102495) | 0.01698 ± 0.000955579 (W 0.00106982) | 0.011019 ± 4.33628e-05 (W 0.000530707) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01567 ± 9.32577e-05 (W 0.000113615) | 0.022189 ± 6.09945e-05 (W 0.000585675) | 0.01915 ± 0.000831419 (W 0.000625239) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043238 ± 0.000207823 (W 0.000302381) | 0.058608 ± 0.0472417 (W 0.00126234) | 0.055668 ± 0.000268664 (W 0.000639351) | · | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.099557 ± 0.000453578 (W 0.000253515) | 0.403027 ± 0.00279291 (W 0.0203742) | 0.149855 ± 0.000354373 (W 0.00157595) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.570112 ± 0.00156781 (W 0.00280979) | 0.930981 ± 0.0029611 (W 0.00884106) | 0.385558 ± 0.00503341 (W 0.00274896) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.09539 ± 0.00797547 (W 0.102635) | 1.30309 ± 0.0427614 (W 0.131176) | 1.09651 ± 0.0032843 (W 0.00643288) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.63 of the difference) | · | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.13994 ± 0.0435235 (W 0.0423584) | 3.16039 ± 0.0387641 (W 0.0463232) | 3.35074 ± 0.00354211 (W 0.0065039) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101226 ± 0.000606987 (W 0.000481508) | 1.89062 ± 0.054088 (W 0.103286) | 0.125826 ± 0.00300409 (W 0.00122686) | 🔵 colmat 18.68× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.148656 ± 0.000922052 (W 0.00286055) | 0.33215 ± 0.00652749 (W 0.00858275) | 0.31925 ± 0.00378857 (W 0.0107671) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.100067 ± 0.0011012 (W 0.00110269) | 0.115577 ± 0.00131195 (W 0.00113555) | 0.126706 ± 0.000605007 (W 0.00174933) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097547 ± 0.000514328 (W 0.000272452) | 0.256831 ± 0.0010379 (W 0.0111674) | 0.104806 ± 0.000156781 (W 0.00107602) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 2.08167e-05 (W 2.30217e-05) | 0.00497 ± 0.000224255 (W 0.000235765) | 0.005759 ± 0.000128791 (W 0.000300851) | 🔵 colmat 8.02× faster than `faer` | 🔵 colmat 9.29× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0032 ± 7.0406e-05 (W 9.31783e-05) | 0.00537 ± 0.000141892 (W 0.000357455) | 0.005819 ± 5.50485e-05 (W 0.000243531) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00416 ± 8.35484e-05 (W 0.000113737) | 0.00711 ± 4.41626e-05 (W 0.000709339) | 0.00696 ± 0.000466455 (W 0.000565218) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00476 ± 3.9879e-05 (W 0.000127817) | 0.010449 ± 0.000277849 (W 0.000414722) | 0.00866 ± 0.000116762 (W 0.000395196) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.0086 ± 0.000198033 (W 9.37934e-05) | 0.0201 ± 0.000227311 (W 0.000828328) | 0.012309 ± 0.000277543 (W 0.000397314) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017849 ± 0.000198016 (W 0.000365899) | 0.395267 ± 0.00295881 (W 0.00752708) | 0.01815 ± 0.000268962 (W 0.00028058) | 🔵 colmat 22.15× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045099 ± 6.86319e-05 (W 0.000274598) | 0.63886 ± 0.00522582 (W 0.110665) | 0.057728 ± 0.000138337 (W 0.000733164) | 🔵 colmat 14.17× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104776 ± 0.00058013 (W 0.000378242) | 0.786265 ± 0.0305163 (W 0.130324) | 0.141316 ± 0.00680699 (W 0.000611587) | 🔵 colmat 7.50× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.675398 ± 0.00317094 (W 0.00421817) | 1.1522 ± 0.00204559 (W 0.00736305) | 0.434666 ± 0.00378093 (W 0.00153531) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031849 ± 0.000662898 (W 0.000431648) | 0.197464 ± 0.000979473 (W 0.00170902) | 0.059418 ± 4.6188e-05 (W 0.000399278) | 🔵 colmat 6.20× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.052978 ± 0.000136504 (W 0.000239729) | 0.082157 ± 0.00137769 (W 0.00203385) | 0.055919 ± 0.000360583 (W 0.000418138) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.018829 ± 0.000661551 (W 0.000464035) | 0.082558 ± 0.000179723 (W 0.00192945) | 0.019959 ± 0.000164713 (W 0.000481924) | 🔵 colmat 4.38× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02259 ± 0.000306529 (W 0.00035813) | 0.02556 ± 0.000213589 (W 0.000677916) | 0.023019 ± 5.67186e-05 (W 0.000376375) | 🔵 colmat 1.13× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.73205e-05 (W 2.96648e-05) | 0.00492 ± 0.000211188 (W 0.000356877) | 0.0059 ± 0.000430581 (W 0.00016278) | 🔵 colmat 8.07× faster than `faer` | 🔵 colmat 9.67× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00326 ± 5.71577e-05 (W 6.34823e-05) | 0.00567 ± 0.000360879 (W 0.000417992) | 0.00604 ± 7.23418e-05 (W 0.000319068) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00395 ± 8.67583e-05 (W 6.01664e-05) | 0.00664 ± 0.000612699 (W 0.000287289) | 0.00719 ± 0.000406735 (W 0.000336098) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00486 ± 7.72679e-05 (W 0.000173396) | 0.01087 ± 0.000482735 (W 0.00060212) | 0.00841 ± 0.000172309 (W 0.000480762) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00858 ± 3.45977e-05 (W 9.38414e-05) | 0.019999 ± 0.000670099 (W 0.000634242) | 0.012279 ± 0.00012546 (W 0.000261796) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016279 ± 0.000104245 (W 0.000210182) | 0.388678 ± 0.00816208 (W 0.0125232) | 0.017819 ± 9.78621e-05 (W 0.000218818) | 🔵 colmat 23.88× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.043959 ± 0.000162143 (W 0.000211278) | 0.64326 ± 0.00364027 (W 0.0062589) | 0.057499 ± 0.00037877 (W 0.000859459) | 🔵 colmat 14.63× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104117 ± 0.000429108 (W 0.000420869) | 0.892012 ± 0.0604118 (W 0.114286) | 0.139326 ± 0.0034067 (W 0.000548248) | 🔵 colmat 8.57× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.674529 ± 0.00308857 (W 0.00381176) | 1.15091 ± 0.00358545 (W 0.0158699) | 0.433906 ± 0.00811044 (W 0.00210698) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.0273 ± 0.000353568 (W 0.000163034) | 0.475445 ± 0.0173122 (W 0.0197266) | 0.037859 ± 0.000228546 (W 0.00196348) | 🔵 colmat 17.42× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.055918 ± 0.0027594 (W 0.00129251) | 0.071998 ± 0.0018969 (W 0.006353) | 0.048859 ± 0.000133418 (W 0.00105029) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.022869 ± 0.000197384 (W 0.000380333) | 0.027189 ± 0.00187973 (W 0.00126391) | 0.023179 ± 0.000357911 (W 0.00038624) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.87 of the difference) | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018869 ± 0.000580121 (W 0.000369711) | 0.081858 ± 0.00102861 (W 0.00295657) | 0.02018 ± 0.000338984 (W 0.000545738) | 🔵 colmat 4.34× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002959 ± 6.56531e-05 (W 0.00011281) | 0.00472 ± 0.000463609 (W 0.000476061) | 0.00258 ± 3.15753e-05 (W 8.90461e-05) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0037 ± 0.000289367 (W 8.12404e-05) | 0.00918 ± 0.000161967 (W 0.000353955) | 0.00383 ± 2.08167e-05 (W 6.51936e-05) | 🔵 colmat 2.48× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00547 ± 2.64575e-05 (W 0.000112027) | 0.017009 ± 0.000652776 (W 0.000411375) | 0.008379 ± 0.000172917 (W 0.000293036) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00996 ± 0.000270167 (W 0.000147385) | 0.021369 ± 0.000315013 (W 0.000628688) | 0.01259 ± 0.00030654 (W 0.000383982) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02379 ± 0.000206108 (W 0.000198193) | 0.030559 ± 0.000150444 (W 0.000398221) | 0.02569 ± 0.0114515 (W 0.000340999) | 🔵 colmat 1.28× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051278 ± 0.0549531 (W 0.000409562) | 0.353049 ± 0.00412359 (W 0.00874552) | 0.054868 ± 0.00209921 (W 0.000491457) | 🔵 colmat 6.88× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.161065 ± 0.000338575 (W 0.000724705) | 0.549333 ± 0.016824 (W 0.0155993) | 0.162305 ± 0.00128161 (W 0.000914353) | 🔵 colmat 3.41× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.668769 ± 0.00267002 (W 0.00481072) | 0.96752 ± 0.00838929 (W 0.0237316) | 1.00121 ± 0.0034373 (W 0.0474989) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.85404 ± 0.00310423 (W 0.00760911) | 2.51462 ± 0.0286835 (W 0.0508459) | 1.47677 ± 0.170557 (W 0.0419151) | 🔵 colmat 1.36× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064048 ± 0.000263122 (W 0.000384096) | 0.30688 ± 0.00105235 (W 0.0378792) | 0.067478 ± 0.000680098 (W 0.0004386) | 🔵 colmat 4.79× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.070697 ± 0.000298893 (W 0.00105649) | 0.154395 ± 0.0159206 (W 0.00319466) | 0.107667 ± 0.0212482 (W 0.00400032) | 🔵 colmat 2.18× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052798 ± 0.0004 (W 0.000252268) | 0.174655 ± 0.0111893 (W 0.0158972) | 0.052958 ± 0.000652779 (W 0.000241742) | 🔵 colmat 3.31× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053298 ± 0.00114893 (W 0.0001702) | 0.065278 ± 0.00252989 (W 0.00122996) | 0.067808 ± 0.000492375 (W 0.00043025) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0027 ± 0.000158745 (W 8.56341e-05) | 0.00493 ± 0.000268514 (W 0.000667772) | 0.00264 ± 6.16468e-05 (W 5.77858e-05) | 🔵 colmat 1.83× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00402 ± 5.50757e-05 (W 0.000191199) | 0.009639 ± 0.000134389 (W 0.000372703) | 0.00388 ± 4.04145e-05 (W 5.40851e-05) | 🔵 colmat 2.40× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00521 ± 9.29157e-05 (W 6.80441e-05) | 0.016919 ± 0.000164794 (W 0.000596839) | 0.00848 ± 0.000296918 (W 0.000232698) | 🔵 colmat 3.25× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00972 ± 3.05505e-05 (W 0.000133174) | 0.022039 ± 4.6694e-05 (W 0.000726997) | 0.012539 ± 0.000225019 (W 0.000510224) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023369 ± 0.000104978 (W 0.000210381) | 0.030759 ± 0.000345012 (W 0.000502822) | 0.025559 ± 0.000282902 (W 0.000326542) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051178 ± 0.00029896 (W 0.00014343) | 0.356469 ± 0.0051676 (W 0.00496885) | 0.056618 ± 0.00198594 (W 0.00045635) | 🔵 colmat 6.97× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.157355 ± 0.000505008 (W 0.00123943) | 0.550843 ± 0.00128555 (W 0.00260461) | 0.164085 ± 0.00154384 (W 0.00150075) | 🔵 colmat 3.50× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.671239 ± 0.0039243 (W 0.00483227) | 0.968479 ± 0.00080993 (W 0.0193374) | 1.00182 ± 0.00216742 (W 0.00636291) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.85998 ± 0.00290872 (W 0.00642064) | 2.50834 ± 0.00511247 (W 0.0236894) | 1.47053 ± 0.0552292 (W 0.0533685) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058879 ± 0.000212431 (W 0.000509005) | 0.94677 ± 0.0430404 (W 0.0411511) | 0.053478 ± 0.000718527 (W 0.000337104) | 🔵 colmat 16.08× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.073937 ± 0.000546809 (W 0.00195613) | 0.192763 ± 0.00213219 (W 0.0122411) | 0.140375 ± 0.0011308 (W 0.00149239) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.053839 ± 0.00126031 (W 0.000194775) | 0.061858 ± 0.00235929 (W 0.0024372) | 0.067998 ± 0.00056205 (W 0.00122585) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052588 ± 0.000211266 (W 0.000140229) | 0.177724 ± 0.00184494 (W 0.0166299) | 0.052968 ± 0.000433978 (W 0.000292141) | 🔵 colmat 3.38× faster than `faer` | · |  |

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
- measured binary SHA-256: `f8c4cf40b70dbc7a7ece381832833e8eb1f9f98acc5c4068e24f244bdcb6bf27`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-aocl-16t --job-id 8740 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T214728Z-p281.5-before-colmat-kernels-aocl-16t/`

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
  - 16T: min 2000000 kHz, mean 2962495.079 kHz, median 2972596.0 kHz; max 54.375 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1124 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (23 sample(s) across 9 cell(s); recorded; run kept).**
</details>

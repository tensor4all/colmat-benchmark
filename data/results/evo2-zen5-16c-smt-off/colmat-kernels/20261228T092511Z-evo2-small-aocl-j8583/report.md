# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T10:29:08.714371Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.70%, worst 78.50% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 109 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.27%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 5.7735e-06 (W 3.03315e-05) | 0.00095 ± 1.1547e-05 (W 2.78424e-05) | 0.00088 ± 0 (W 3.03315e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00627 ± 1.47309e-05 (W 3.96257e-05) | 0.006279 ± 5.50757e-06 (W 0.000340861) | 0.00579 ± 2.64575e-05 (W 2.93292e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019909 ± 4.90951e-05 (W 4.17756e-05) | 0.01991 ± 5.89661e-05 (W 4.67579e-05) | 0.019379 ± 4.6188e-05 (W 6.7737e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047738 ± 8.98907e-05 (W 0.000507199) | 0.047869 ± 0.000130512 (W 8.362e-05) | 0.049108 ± 0.000100135 (W 7.1877e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160175 ± 0.000327159 (W 0.000392982) | 0.159445 ± 0.000274585 (W 0.00103716) | 0.165064 ± 0.000846765 (W 0.000907884) | · | · |  |
| `gemm/256x256x256/b1` | 0.378478 ± 0.00209295 (W 0.00132301) | 0.378678 ± 0.00232689 (W 0.00159836) | 0.398417 ± 0.0046492 (W 0.00227634) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.25173 ± 0.00133451 (W 0.00156114) | 1.25199 ± 0.00388738 (W 0.00120438) | 1.50568 ± 0.0247441 (W 0.0043636) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94208 ± 0.00634752 (W 0.000611012) | 2.94574 ± 0.00444244 (W 0.00201462) | 5.99516 ± 0.0871525 (W 0.011765) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0806 ± 0.0276719 (W 0.00505651) | 10.0804 ± 0.0568632 (W 0.00391181) | 10.3518 ± 1.05587 (W 0.00988598) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.531343 ± 0.00197859 (W 0.00249421) | 0.532243 ± 0.000971226 (W 0.00176332) | 0.362219 ± 0.00294626 (W 0.00179778) | · | 🔴 colmat 1.47× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.496305 ± 0.00246896 (W 0.00261871) | 0.501004 ± 0.00376147 (W 0.00435673) | 0.566522 ± 0.01037 (W 0.00626025) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.385528 ± 0.00107183 (W 0.00177584) | 0.387367 ± 0.000620113 (W 0.00120464) | 0.393358 ± 0.0025463 (W 0.000986369) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413017 ± 0.00183391 (W 0.00212366) | 0.414737 ± 0.0024112 (W 0.00142726) | 0.596761 ± 0.00433447 (W 0.00501682) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 1.52753e-05 (W 2.68328e-05) | 0.00095 ± 1.52753e-05 (W 2.19089e-05) | 0.0009 ± 1.1547e-05 (W 3.36155e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00624 ± 1.1547e-05 (W 5.94138e-05) | 0.006239 ± 4.33628e-05 (W 4.97916e-05) | 0.00581 ± 3e-05 (W 3.50599e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01973 ± 3.82143e-05 (W 0.00078674) | 0.019869 ± 0.00022053 (W 4.05993e-05) | 0.019359 ± 6.60328e-05 (W 5.95416e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047809 ± 0.000256028 (W 0.000575457) | 0.047678 ± 9.50281e-05 (W 0.000862329) | 0.049018 ± 2.09841e-05 (W 8.66851e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160035 ± 0.000659621 (W 0.00144354) | 0.160125 ± 0.000334714 (W 0.000753943) | 0.165365 ± 0.00166902 (W 0.000983136) | · | · |  |
| `gemm/256x256x256/b1` | 0.379668 ± 0.00334538 (W 0.00133715) | 0.383007 ± 0.00237966 (W 0.0013472) | 0.405637 ± 0.0235449 (W 0.0021585) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25758 ± 0.00467024 (W 0.00168693) | 1.25278 ± 0.00303461 (W 0.00157372) | 1.52633 ± 0.0205115 (W 0.00298699) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94163 ± 0.0032205 (W 0.000936815) | 2.94406 ± 0.00121712 (W 0.0025177) | 6.03421 ± 0.0512908 (W 0.0132165) | · | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.1049 ± 0.0204056 (W 0.00317384) | 10.0761 ± 0.0155633 (W 0.00463425) | 11.6181 ± 0.108859 (W 0.0206254) | · | 🔵 colmat 1.15× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.351899 ± 0.00259985 (W 0.00174581) | 0.355009 ± 0.000607481 (W 0.00121017) | 0.367189 ± 0.000723464 (W 0.00189535) | · | · |  |
| `gemm/4096x16x240/b1` | 0.513324 ± 0.00101073 (W 0.0047443) | 0.520424 ± 0.00300459 (W 0.00797593) | 0.530843 ± 0.00943349 (W 0.00672371) | · | · |  |
| `gemm/4096x64x64/b1` | 0.417177 ± 0.00254826 (W 0.00155628) | 0.416917 ± 0.00255175 (W 0.00165187) | 0.596921 ± 0.00438035 (W 0.00259723) | · | 🔵 colmat 1.43× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385498 ± 0.000820752 (W 0.0014254) | 0.385968 ± 0.00178197 (W 0.00211509) | 0.390198 ± 0.00469379 (W 0.000972739) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00332 ± 1.1547e-05 (W 2.60768e-05) | 0.00329 ± 2e-05 (W 2.34521e-05) | 0.003039 ± 7.72679e-05 (W 2.4984e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023479 ± 3.15753e-05 (W 4.05364e-05) | 0.02345 ± 5.56776e-05 (W 4.26404e-05) | 0.023679 ± 6.28517e-05 (W 6.97366e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077598 ± 9.00019e-05 (W 6.8799e-05) | 0.077698 ± 0.000142339 (W 0.000760618) | 0.076098 ± 0.000178429 (W 0.00032054) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185874 ± 0.00174422 (W 0.000979139) | 0.186674 ± 0.00076896 (W 0.000981315) | 0.181514 ± 0.000729971 (W 0.00140061) | · | · |  |
| `gemm/192x192x192/b1` | 0.61602 ± 0.00285261 (W 0.00112428) | 0.6199 ± 0.000678454 (W 0.00180957) | 0.61066 ± 0.00252218 (W 0.00217786) | · | · |  |
| `gemm/256x256x256/b1` | 1.47173 ± 0.00452496 (W 0.0011965) | 1.47324 ± 0.00375918 (W 0.00165066) | 1.98653 ± 0.00762044 (W 0.00223292) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.87091 ± 0.0162561 (W 0.00699323) | 4.86913 ± 0.00811239 (W 0.00498458) | 5.46711 ± 0.0359814 (W 0.00407242) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5529 ± 0.0280568 (W 0.0100915) | 11.5406 ± 0.0191113 (W 0.0124869) | 15.7278 ± 0.0581517 (W 0.00877797) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6851 ± 0.0397671 (W 0.0261187) | 39.7916 ± 0.0393102 (W 0.0299542) | 52.1967 ± 0.0866229 (W 0.0367922) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.48993 ± 0.0138127 (W 0.00389598) | 1.48629 ± 0.0178728 (W 0.00365496) | 1.42726 ± 0.00632547 (W 0.00119815) | · | · |  |
| `gemm/4096x16x240/b1` | 1.60829 ± 0.0142051 (W 0.0042713) | 1.60723 ± 0.0220185 (W 0.00368863) | 1.46707 ± 0.00272619 (W 0.00390252) | · | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.48586 ± 0.000995363 (W 0.0016462) | 1.49127 ± 0.00377236 (W 0.00174705) | 1.58325 ± 0.00266556 (W 0.00463321) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51402 ± 0.0044754 (W 0.00276494) | 1.51294 ± 0.0200489 (W 0.00165162) | 1.84845 ± 0.00689173 (W 0.00148273) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 0 (W 3.13241e-05) | 0.00327 ± 2.51661e-05 (W 2.87611e-05) | 0.00301 ± 7.57188e-05 (W 3.28634e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023469 ± 6.82422e-05 (W 4.65425e-05) | 0.023389 ± 5.55908e-05 (W 4.21224e-05) | 0.023749 ± 9.71253e-05 (W 8.98176e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077647 ± 8.14269e-05 (W 9.9691e-05) | 0.077417 ± 0.0001552 (W 0.000584051) | 0.075658 ± 0.000440148 (W 0.000215695) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186654 ± 0.000428766 (W 0.00061463) | 0.186774 ± 0.000890842 (W 0.000767548) | 0.180844 ± 0.000736274 (W 0.000644971) | · | · |  |
| `gemm/192x192x192/b1` | 0.617421 ± 0.00243519 (W 0.0019849) | 0.6179 ± 0.00369462 (W 0.00129067) | 0.610481 ± 0.0261022 (W 0.00185072) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 1.46877 ± 0.00448471 (W 0.00135158) | 1.47235 ± 0.00757477 (W 0.00101236) | 1.98909 ± 0.00460387 (W 0.00302935) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.88711 ± 0.0299576 (W 0.00320717) | 4.85427 ± 0.0117694 (W 0.00620611) | 5.44372 ± 0.0219245 (W 0.00417688) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5107 ± 0.0449423 (W 0.00392601) | 11.5205 ± 0.0191575 (W 0.00648198) | 15.711 ± 0.023368 (W 0.0144784) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6414 ± 0.158272 (W 0.0313732) | 39.696 ± 0.00392215 (W 0.0522802) | 51.9976 ± 0.197795 (W 0.0261944) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35494 ± 0.00126858 (W 0.0019453) | 1.35132 ± 0.00287096 (W 0.00174686) | 1.54391 ± 0.00505415 (W 0.00239179) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.60583 ± 0.00303967 (W 0.00363648) | 1.60475 ± 0.0141345 (W 0.00351384) | 1.58881 ± 0.00204167 (W 0.00250948) | · | · |  |
| `gemm/4096x64x64/b1` | 1.51859 ± 0.00167269 (W 0.00720781) | 1.5186 ± 0.00641639 (W 0.0033595) | 1.85399 ± 0.00829514 (W 0.00805872) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48616 ± 0.00446546 (W 0.00308803) | 1.48831 ± 0.00213069 (W 0.00179097) | 1.58966 ± 0.00575001 (W 0.0030926) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 1e-05 (W 2.52626e-05) | 0.00053 ± 5.7735e-06 (W 3.20936e-05) | 0.00131 ± 5.7735e-06 (W 3.78444e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.80 of the difference) | 🔵 colmat 2.30× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00308 ± 2.64575e-05 (W 2.97691e-05) | 0.00305 ± 1e-05 (W 2.72984e-05) | 0.003799 ± 5.50757e-06 (W 5.22494e-05) | · | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009859 ± 3.04467e-05 (W 4.3014e-05) | 0.00986 ± 1.52753e-05 (W 3.7554e-05) | 0.01051 ± 4.17971e-05 (W 4.1427e-05) | · | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024469 ± 3.05505e-05 (W 0.000172726) | 0.024589 ± 0.000165227 (W 0.000155262) | 0.02477 ± 6.08276e-06 (W 0.00108311) | · | · |  |
| `gemm/192x192x192/b1` | 0.077508 ± 0.000131721 (W 7.96072e-05) | 0.077528 ± 0.000366456 (W 4.9963e-05) | 0.078107 ± 7.5368e-05 (W 0.000236123) | · | · |  |
| `gemm/256x256x256/b1` | 0.186164 ± 0.000372424 (W 0.000900789) | 0.185844 ± 0.000402782 (W 0.000969521) | 0.187714 ± 0.000152753 (W 0.0012322) | · | · |  |
| `gemm/384x384x384/b1` | 0.620221 ± 0.000517543 (W 0.00145891) | 0.618621 ± 0.000768414 (W 0.00124801) | 0.621601 ± 0.000344771 (W 0.0012324) | · | · |  |
| `gemm/512x512x512/b1` | 1.463 ± 0.0034224 (W 0.00140865) | 1.46043 ± 0.00949792 (W 0.00125531) | 1.4604 ± 0.00166536 (W 0.00112863) | · | · |  |
| `gemm/768x768x768/b1` | 4.9928 ± 0.0249649 (W 0.00216096) | 5.01909 ± 0.0458347 (W 0.00243991) | 5.16058 ± 0.0134226 (W 0.00272596) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.236073 ± 0.000592079 (W 0.00109776) | 0.234552 ± 0.000732006 (W 0.000938373) | 0.194424 ± 0.00029 (W 0.00102746) | · | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.194084 ± 0.000367147 (W 0.000438782) | 0.197283 ± 0.00297586 (W 0.00117093) | 0.191324 ± 5.03322e-05 (W 0.000912425) | · | · |  |
| `gemm/4096x64x64/b1` | 0.185134 ± 0.0023567 (W 0.00117246) | 0.186164 ± 0.000244199 (W 0.001209) | 0.185514 ± 0.000595007 (W 0.00124805) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205834 ± 0.00133413 (W 0.00148787) | 0.206434 ± 0.000410342 (W 0.00106393) | 0.223663 ± 0.00106265 (W 0.000699478) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 5.7735e-06 (W 2.70185e-05) | 0.00052 ± 1.1547e-05 (W 3.27109e-05) | 0.00132 ± 2e-05 (W 4.96991e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 2.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00304 ± 5.7735e-06 (W 2.68328e-05) | 0.00305 ± 4.72582e-05 (W 1.92354e-05) | 0.00381 ± 3.51188e-05 (W 3.04959e-05) | · | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00983 ± 6.65833e-05 (W 3.01861e-05) | 0.00984 ± 2.00083e-05 (W 2.44193e-05) | 0.01047 ± 2.09841e-05 (W 3.10371e-05) | · | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024609 ± 0.000175586 (W 0.000101519) | 0.024419 ± 0.000236073 (W 0.000118491) | 0.024869 ± 5.7735e-06 (W 6.73365e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077458 ± 1.47309e-05 (W 8.73688e-05) | 0.077497 ± 0.000221473 (W 6.87481e-05) | 0.078368 ± 0.000226223 (W 0.000628475) | · | · |  |
| `gemm/256x256x256/b1` | 0.185634 ± 0.000296643 (W 0.00105989) | 0.186274 ± 0.00031241 (W 0.000882196) | 0.187814 ± 0.000122882 (W 0.000927669) | · | · |  |
| `gemm/384x384x384/b1` | 0.622471 ± 0.0140338 (W 0.00133715) | 0.62096 ± 0.000635925 (W 0.00149381) | 0.623061 ± 0.000956447 (W 0.00129481) | · | · |  |
| `gemm/512x512x512/b1` | 1.45956 ± 0.00157023 (W 0.00122173) | 1.45954 ± 0.000830018 (W 0.00130729) | 1.46104 ± 0.00277579 (W 0.00143199) | · | · |  |
| `gemm/768x768x768/b1` | 5.03391 ± 0.0587917 (W 0.00623686) | 5.00027 ± 0.0238162 (W 0.00391344) | 5.17399 ± 0.031998 (W 0.00769948) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.33407 ± 0.00233705 (W 0.00112368) | 0.335259 ± 0.000762575 (W 0.00130559) | 0.248732 ± 0.000825126 (W 0.000900083) | · | 🔴 colmat 1.34× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.217383 ± 0.000211369 (W 0.00141758) | 0.218463 ± 0.000778267 (W 0.00123804) | 0.241123 ± 0.00121706 (W 0.000589596) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.206574 ± 0.00904508 (W 0.00137445) | 0.205693 ± 0.00212746 (W 0.00133611) | 0.225703 ± 0.000885569 (W 0.000996249) | · | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.84 of the difference) | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184844 ± 0.000782901 (W 0.000939823) | 0.187074 ± 0.00116923 (W 0.0012788) | 0.185504 ± 0.000204932 (W 0.000859436) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 3.55696e-05) | 0.00162 ± 1e-05 (W 2.48998e-05) | 0.0017 ± 5.7735e-06 (W 2.94958e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012279 ± 1.12694e-05 (W 0.000980629) | 0.01218 ± 3.78594e-05 (W 3.80303e-05) | 0.01133 ± 1.73205e-05 (W 4.30267e-05) | · | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038758 ± 3.5171e-05 (W 2.95161e-05) | 0.038768 ± 0.000158336 (W 1.48762e-05) | 0.038979 ± 0.000101933 (W 5.72031e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091077 ± 0.000193418 (W 5.59929e-05) | 0.090917 ± 0.000145717 (W 0.000113262) | 0.094197 ± 0.000260576 (W 0.000258979) | · | · |  |
| `gemm/192x192x192/b1` | 0.305751 ± 0.000408241 (W 0.00101243) | 0.30664 ± 0.00107569 (W 0.00110043) | 0.30444 ± 0.000951278 (W 0.00152854) | · | · |  |
| `gemm/256x256x256/b1` | 0.731477 ± 0.00217997 (W 0.00119349) | 0.732007 ± 0.00181995 (W 0.000997269) | 0.724757 ± 0.00209433 (W 0.00104558) | · | · |  |
| `gemm/384x384x384/b1` | 2.43669 ± 0.0166317 (W 0.00121402) | 2.42925 ± 0.00239529 (W 0.00151184) | 2.42543 ± 0.00238101 (W 0.00300211) | · | · |  |
| `gemm/512x512x512/b1` | 5.73603 ± 0.0108308 (W 0.00351274) | 5.73069 ± 0.00615457 (W 0.00255376) | 14.6438 ± 0.0968624 (W 0.0380573) | · | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5744 ± 0.0311442 (W 0.0269955) | 19.5757 ± 0.0867292 (W 0.0169885) | 19.7515 ± 0.0148483 (W 0.00993868) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.760966 ± 0.00109 (W 0.001969) | 0.762276 ± 0.000841982 (W 0.00134687) | 0.682178 ± 0.00180532 (W 0.00176372) | · | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.804214 ± 0.013719 (W 0.00237241) | 0.800644 ± 0.00250764 (W 0.00234172) | 0.761836 ± 0.0210565 (W 0.00290471) | · | 🔴 colmat 1.06× slower than `lapack-aocl` (marginal: spread 0.99 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.771086 ± 0.00719829 (W 0.000985251) | 0.769095 ± 0.00220577 (W 0.0011621) | 0.726767 ± 0.00419238 (W 0.00101793) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.756906 ± 0.00724806 (W 0.00113068) | 0.761646 ± 0.00808057 (W 0.00191702) | 0.929082 ± 0.00718965 (W 0.00367925) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00168 ± 3.05505e-05 (W 3.22211e-05) | 0.00161 ± 1.73205e-05 (W 2.38747e-05) | 0.00171 ± 5.19615e-06 (W 3.21279e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012249 ± 3.00056e-05 (W 3.3216e-05) | 0.0122 ± 8.7178e-05 (W 7.27001e-05) | 0.01133 ± 1.1547e-05 (W 3.87208e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038759 ± 9.23598e-05 (W 3.38127e-05) | 0.038738 ± 3.56417e-05 (W 3.17222e-05) | 0.039128 ± 3.80832e-05 (W 7.52476e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091487 ± 0.000568888 (W 0.000168167) | 0.090847 ± 0.000180093 (W 8.48528e-05) | 0.093447 ± 0.000341955 (W 0.000375673) | · | · |  |
| `gemm/192x192x192/b1` | 0.305431 ± 0.000479479 (W 0.0010274) | 0.30525 ± 0.00034356 (W 0.00141794) | 0.3027 ± 0.00114587 (W 0.000861718) | · | · |  |
| `gemm/256x256x256/b1` | 0.731767 ± 0.00118419 (W 0.00127666) | 0.730627 ± 0.000995138 (W 0.00100263) | 0.730677 ± 0.0197509 (W 0.00212475) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 2.43513 ± 0.00625952 (W 0.00141794) | 2.43098 ± 0.00188906 (W 0.00145264) | 2.42969 ± 0.0209767 (W 0.00173166) | · | · |  |
| `gemm/512x512x512/b1` | 5.72369 ± 0.0165157 (W 0.00649977) | 5.73825 ± 0.00126425 (W 0.00841576) | 14.5839 ± 0.0197042 (W 0.0121711) | · | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5463 ± 0.0278394 (W 0.00599379) | 19.5708 ± 0.0361263 (W 0.00982884) | 19.7986 ± 0.0759035 (W 0.00962081) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.795795 ± 0.0039054 (W 0.00439461) | 0.794205 ± 0.00339955 (W 0.00218373) | 0.682739 ± 0.000863424 (W 0.00122206) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.805005 ± 0.000972547 (W 0.00828255) | 0.801255 ± 0.00614873 (W 0.00257313) | 0.846883 ± 0.011168 (W 0.00335329) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.761806 ± 0.000904212 (W 0.00171864) | 0.758356 ± 0.00661396 (W 0.00152239) | 0.908861 ± 0.00582259 (W 0.00450858) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.774275 ± 0.00677092 (W 0.00104183) | 0.770236 ± 0.00137863 (W 0.00179266) | 0.737477 ± 0.00671589 (W 0.00138836) | · | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00459 ± 1.73205e-05 (W 3.55978e-05) | 0.00529 ± 7.20208e-05 (W 2.43557e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0058 ± 0.000150997 (W 7.74868e-05) | 0.004929 ± 3.80832e-05 (W 5.4037e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01523 ± 4.59384e-05 (W 8.04444e-05) | 0.022129 ± 3.55012e-05 (W 8.71108e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01889 ± 0.00039088 (W 9.03676e-05) | 0.01716 ± 0.000175187 (W 0.000114299) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.033109 ± 9.2376e-05 (W 6.02495e-05) | 0.051858 ± 0.000317223 (W 0.000145699) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046998 ± 0.000835033 (W 0.00143587) | 0.041458 ± 9.88956e-05 (W 0.000210177) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.060788 ± 0.000108167 (W 0.000169912) | 0.167475 ± 0.000887299 (W 0.00208172) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.072558 ± 0.000138684 (W 0.000640407) | 0.080087 ± 0.00136199 (W 0.00115725) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286721 ± 0.000779851 (W 0.00137697) | 1.62716 ± 0.00352893 (W 0.00679428) | - | 🔵 colmat 5.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.532463 ± 0.00294419 (W 0.00258794) | 0.629949 ± 0.00836516 (W 0.00230494) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.90616 ± 0.0460597 (W 0.00324549) | 13.5272 ± 0.0165852 (W 0.0429596) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.71864 ± 0.019583 (W 0.00574658) | 5.31158 ± 0.0200112 (W 0.00552773) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.182264 ± 0.00137808 (W 0.00108176) | 0.548332 ± 0.00502542 (W 0.00367025) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.196804 ± 0.00412312 (W 0.00153759) | 0.283201 ± 0.000125033 (W 0.00301411) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.58045 ± 0.0107718 (W 0.0153331) | 25.105 ± 0.107666 (W 0.0315898) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.84049 ± 0.0300674 (W 0.0105907) | 10.0712 ± 0.0282215 (W 0.0193586) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.08871 ± 0.0113613 (W 0.00960701) | 71.0883 ± 1.62177 (W 0.151342) | - | 🔵 colmat 13.97× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.12677 ± 0.0673518 (W 0.0499332) | 12.817 ± 0.691731 (W 0.0190195) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.160625 ± 0.00041282 (W 0.0010187) | 2.09486 ± 0.0170022 (W 0.0172993) | - | 🔵 colmat 13.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.255472 ± 0.00392817 (W 0.00137347) | 0.31622 ± 0.000592284 (W 0.00113479) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00664 ± 1e-05 (W 4.2417e-05) | 0.00596 ± 3.05505e-05 (W 5.31996e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00854 ± 8.62168e-05 (W 0.00011831) | 0.00702 ± 3.45977e-05 (W 4.90326e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031229 ± 0.000215917 (W 5.27949e-05) | 0.02786 ± 8.16721e-05 (W 3.38556e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035459 ± 0.000110666 (W 0.000351667) | 0.031149 ± 0.000211266 (W 0.000233195) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.090607 ± 0.000474447 (W 0.00109667) | 0.080298 ± 0.00057714 (W 0.000132111) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.099317 ± 0.00056359 (W 0.00149984) | 0.090077 ± 0.000302379 (W 8.24087e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.203274 ± 0.00107098 (W 0.00106821) | 0.209681 ± 0.000348012 (W 0.000887817) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.201524 ± 0.00121562 (W 0.00238463) | 0.233372 ± 0.00155053 (W 0.00106412) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.32612 ± 0.00857929 (W 0.00251124) | 2.0817 ± 0.00853127 (W 0.00531073) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.431 ± 0.0109706 (W 0.00333396) | 1.99971 ± 0.00558987 (W 0.00769517) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 10.5764 ± 0.0601502 (W 0.0160791) | 17.1428 ± 0.0296371 (W 0.0159121) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.8809 ± 0.106605 (W 0.053559) | 18.3587 ± 0.00412896 (W 0.557647) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.575192 ± 0.00614952 (W 0.00144984) | 0.792356 ± 0.0261822 (W 0.00211941) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.498084 ± 0.005936 (W 0.00135385) | 0.542753 ± 0.0066381 (W 0.00629434) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.5726 ± 0.106714 (W 0.0586006) | 57.3641 ± 0.0840586 (W 0.0436486) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 28.5101 ± 0.154233 (W 0.323318) | 33.8721 ± 0.0443917 (W 0.038086) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 29.4616 ± 0.0470611 (W 0.0231052) | 31.0275 ± 0.0128545 (W 0.0238921) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 33.9675 ± 0.555794 (W 0.801781) | 46.8533 ± 0.687468 (W 0.0640397) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.448945 ± 0.00531636 (W 0.00140689) | 0.514874 ± 0.00223465 (W 0.00284533) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.747037 ± 0.00295769 (W 0.00179696) | 0.827152 ± 0.371204 (W 0.00444892) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00259 ± 5.7735e-06 (W 1.64317e-05) | 0.00268 ± 2.64575e-05 (W 1.64317e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00226 ± 1.1547e-05 (W 3.43395e-05) | 0.00237 ± 0.000102144 (W 2.49439e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00846 ± 0.000105987 (W 5.46287e-05) | 0.019609 ± 0.00636218 (W 1.08766e-05) | - | 🔵 colmat 2.32× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0075 ± 1.48436e-05 (W 5.8585e-05) | 0.01131 ± 0.000789437 (W 4.14765e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01783 ± 3.51188e-05 (W 5.84235e-05) | 0.101396 ± 7.50355e-05 (W 0.000855068) | - | 🔵 colmat 5.69× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016469 ± 5.71577e-05 (W 5.60741e-05) | 0.020409 ± 0.000925187 (W 6.47943e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.031669 ± 5.1316e-05 (W 8.61974e-05) | 0.181404 ± 0.000170471 (W 0.000789145) | - | 🔵 colmat 5.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.033729 ± 6.4291e-05 (W 0.000353537) | 0.039079 ± 4.3589e-05 (W 0.000175218) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.167043 ± 0.000232625 (W 0.000961135) | 0.474745 ± 0.000360551 (W 0.00210449) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.169734 ± 0.00221072 (W 0.00101559) | 0.211464 ± 0.00658345 (W 0.001325) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.04399 ± 0.00631687 (W 0.00211659) | 2.15483 ± 0.0107459 (W 0.00326287) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.01519 ± 0.00305551 (W 0.00202708) | 1.77363 ± 0.000937196 (W 0.00198242) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0005 ± 5.7735e-06 (W 1.81659e-05) | 0.00045 ± 1.1547e-05 (W 1.92354e-05) | 0.00063 ± 0 (W 2.07364e-05) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00111 ± 1.73205e-05 (W 2.48998e-05) | 0.00103 ± 1.52753e-05 (W 2.38747e-05) | 0.0012 ± 0 (W 2.34521e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00198 ± 0 (W 3.27109e-05) | 0.00186 ± 2.51661e-05 (W 3.96257e-05) | 0.00179 ± 1.1547e-05 (W 1.92354e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.11× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00302 ± 2.08167e-05 (W 5.1896e-05) | 0.00284 ± 2e-05 (W 2.58844e-05) | 0.002409 ± 5.50757e-06 (W 1.87083e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008 ± 6.65833e-05 (W 7.25134e-05) | 0.00765 ± 6.51178e-05 (W 4.32342e-05) | 0.00506 ± 3.78594e-05 (W 2.18906e-05) | · | 🔴 colmat 1.58× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.030679 ± 0.000480867 (W 0.000311721) | 0.029279 ± 2.51661e-05 (W 0.00105712) | 0.018869 ± 0.000782618 (W 0.000284164) | · | 🔴 colmat 1.63× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00472 ± 3.05505e-05 (W 2.87611e-05) | 0.00566 ± 2.08167e-05 (W 2.60768e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006549 ± 3.40637e-05 (W 3.14197e-05) | 0.005539 ± 4.62637e-05 (W 3.90922e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01422 ± 4.12351e-05 (W 6.3744e-05) | 0.022739 ± 6.65833e-05 (W 5.4765e-05) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01994 ± 0.00031042 (W 7.68525e-05) | 0.017539 ± 8.544e-05 (W 5.82177e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029619 ± 9.53939e-05 (W 9.81326e-05) | 0.051439 ± 0.000442064 (W 0.000151206) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.047818 ± 0.00119378 (W 0.00103018) | 0.041279 ± 0.000111447 (W 0.00159186) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.053528 ± 0.000286182 (W 0.00090678) | 0.123846 ± 0.00380582 (W 0.00175222) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.073638 ± 0.00128726 (W 0.000117334) | 0.107226 ± 0.0010275 (W 0.000434471) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.256951 ± 0.000828481 (W 0.00131859) | 1.18306 ± 0.00336784 (W 0.00520481) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.367979 ± 0.000946325 (W 0.00201328) | 0.60409 ± 0.00699878 (W 0.0018896) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.80988 ± 0.004971 (W 0.00232557) | 9.17897 ± 0.0224433 (W 0.0401028) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.97424 ± 0.00162883 (W 0.00672345) | 5.17534 ± 0.0115465 (W 0.0140854) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.012829 ± 0.000217025 (W 0.000118736) | 0.019079 ± 3.78594e-05 (W 0.000101584) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.045588 ± 0.0003504 (W 0.000112349) | 0.085168 ± 0.000210587 (W 0.000916616) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.087667 ± 0.000244759 (W 0.000747262) | 0.183624 ± 0.000356525 (W 0.000877898) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.150025 ± 0.000242137 (W 0.000957123) | 0.336969 ± 0.00166197 (W 0.00148799) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.798045 ± 0.0031298 (W 0.00147216) | 1.70584 ± 0.00984716 (W 0.00662941) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.17079 ± 0.0510404 (W 0.00643728) | 12.3645 ± 0.0446362 (W 0.0185119) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.492044 ± 0.00438207 (W 0.00266742) | 1.16337 ± 0.00089211 (W 0.00495248) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 12.8307 ± 0.0477041 (W 0.0423298) | 46.8362 ± 0.106984 (W 0.0484909) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.3209 ± 0.177865 (W 0.0168806) | 12.3773 ± 0.0492693 (W 0.0157992) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.567652 ± 0.00274694 (W 0.00250725) | 0.576761 ± 0.00131857 (W 0.00227313) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020739 ± 6.55006e-05 (W 0.000116358) | 0.026909 ± 0.000220681 (W 0.000122597) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01387 ± 7.75263e-05 (W 5.60473e-05) | 0.02156 ± 5.04017e-05 (W 0.000132239) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.068688 ± 0.00032187 (W 0.000642172) | 0.110027 ± 0.00031 (W 0.00022974) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.048648 ± 0.000146118 (W 7.87166e-05) | 0.075548 ± 0.000112073 (W 0.000190193) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.135455 ± 0.000258134 (W 0.000850857) | 0.233922 ± 0.000465758 (W 0.000955125) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.136616 ± 0.000640739 (W 0.00108239) | 0.183075 ± 0.000945003 (W 0.0018707) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.255802 ± 0.000863964 (W 0.000637346) | 0.435316 ± 0.00108786 (W 0.00165686) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.28455 ± 0.00559235 (W 0.00128541) | 0.343659 ± 0.00078515 (W 0.00188118) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.38224 ± 0.01283 (W 0.00350089) | 2.27358 ± 0.00804413 (W 0.00292982) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.54872 ± 0.0109599 (W 0.00258037) | 1.65102 ± 0.0149077 (W 0.00429675) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 9.85131 ± 0.0597993 (W 0.0121178) | 17.3645 ± 0.0367047 (W 0.0307595) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 8.92019 ± 0.0337114 (W 0.00948353) | 10.8126 ± 0.048561 (W 0.0102119) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.715007 ± 0.00437442 (W 0.00185771) | 1.38335 ± 0.0107411 (W 0.00243846) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.807575 ± 0.00889635 (W 0.00200317) | 0.94461 ± 0.00372087 (W 0.00385044) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 30.934 ± 0.14441 (W 0.0455203) | 60.4241 ± 1.15332 (W 0.371722) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 28.004 ± 0.107847 (W 0.0371602) | 31.6945 ± 0.0775555 (W 0.0335596) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 13.7369 ± 0.474273 (W 0.0399786) | 13.5999 ± 0.0686877 (W 0.0260172) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.0891 ± 0.137387 (W 0.127482) | 21.4563 ± 1.54929 (W 0.315976) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.58844 ± 0.00527511 (W 0.00360155) | 0.598941 ± 0.0026536 (W 0.00560521) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.367449 ± 0.000599016 (W 0.00162045) | 0.449245 ± 0.00244902 (W 0.0022565) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038869 ± 0.000219317 (W 4.92971e-05) | 0.093528 ± 0.000253746 (W 9.44987e-05) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039158 ± 0.000195577 (W 8.80415e-05) | 0.093637 ± 0.000202567 (W 0.000877286) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.139196 ± 0.000508167 (W 0.000135905) | 0.342579 ± 0.000205508 (W 0.00108487) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.139526 ± 0.000493275 (W 0.000844592) | 0.34275 ± 0.000536815 (W 0.00135203) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.3169 ± 0.000791981 (W 0.00130646) | 0.784725 ± 0.000927572 (W 0.00118319) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.317789 ± 0.000505084 (W 0.000896673) | 0.784495 ± 0.000555608 (W 0.00106809) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.61376 ± 0.00111288 (W 0.00157169) | 1.78157 ± 0.00330776 (W 0.00221367) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.613961 ± 0.000395918 (W 0.00103452) | 1.772 ± 0.00740387 (W 0.00369364) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.10577 ± 0.0107219 (W 0.0059568) | 8.18567 ± 0.00605612 (W 0.0069854) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.11185 ± 0.00876246 (W 0.0029254) | 8.18386 ± 0.0183083 (W 0.00746332) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.3334 ± 0.160612 (W 0.0225889) | 48.6775 ± 0.206719 (W 0.074055) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 22.1854 ± 0.100239 (W 0.0384631) | 48.4873 ± 0.0605291 (W 0.0539783) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.587202 ± 0.00343413 (W 0.00473861) | 0.894512 ± 0.00223518 (W 0.00374407) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.586061 ± 0.00990742 (W 0.00420158) | 0.898122 ± 0.00235579 (W 0.00255251) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.0505 ± 0.0386367 (W 0.0136036) | 23.6606 ± 0.0424535 (W 0.0326349) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.1055 ± 0.0154082 (W 0.0150578) | 23.6315 ± 0.0410274 (W 0.0133382) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.0426 ± 0.0135657 (W 0.0131142) | 19.5865 ± 0.0524314 (W 0.00750676) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.0518 ± 0.0187161 (W 0.0114785) | 19.5412 ± 0.154047 (W 0.0168189) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.532954 ± 0.00229943 (W 0.00153474) | 0.847411 ± 0.00270573 (W 0.0015692) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.532683 ± 0.0026228 (W 0.0018412) | 0.846733 ± 0.00141282 (W 0.00123626) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.094317 ± 0.000756395 (W 9.87482e-05) | 0.121616 ± 0.000647328 (W 0.000621772) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096847 ± 0.0011415 (W 0.00070401) | 0.121696 ± 0.000993093 (W 0.000673253) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.364788 ± 0.000275518 (W 0.00120098) | 0.599071 ± 0.00124069 (W 0.00118369) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.365479 ± 0.00037885 (W 0.000902723) | 0.61452 ± 0.001358 (W 0.00209714) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.808124 ± 0.00165153 (W 0.00130739) | 1.39998 ± 0.00626713 (W 0.00178228) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.811274 ± 0.00221559 (W 0.000898663) | 1.45574 ± 0.0026168 (W 0.00195552) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.48296 ± 0.00323195 (W 0.00306689) | 2.32712 ± 0.00466694 (W 0.00483577) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.48792 ± 0.00300979 (W 0.00175712) | 2.33685 ± 0.00467259 (W 0.00287907) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.17887 ± 0.0477496 (W 0.00784862) | 11.0902 ± 0.0357906 (W 0.00970643) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.17256 ± 0.00743696 (W 0.0034743) | 11.1376 ± 0.0377128 (W 0.00665881) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 43.9884 ± 0.686288 (W 0.102584) | 64.2153 ± 0.123649 (W 0.0564828) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 45.3822 ± 0.222761 (W 0.0694846) | 64.3549 ± 0.118039 (W 0.631982) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.00136 ± 0.00187198 (W 0.00375903) | 1.40678 ± 0.00208264 (W 0.00349225) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.00423 ± 0.00454767 (W 0.00408924) | 1.41134 ± 0.00389888 (W 0.00406601) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.3416 ± 0.099434 (W 0.0237589) | 39.6527 ± 0.0384494 (W 0.0290829) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 35.6385 ± 0.0564842 (W 0.0247772) | 39.7164 ± 0.0582589 (W 0.0333306) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 31.3831 ± 0.0732396 (W 0.0260287) | 35.8037 ± 0.0481781 (W 0.0290631) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 31.6777 ± 0.296261 (W 0.0371549) | 35.9171 ± 0.0604243 (W 0.0251078) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.949938 ± 0.00477062 (W 0.00138149) | 1.36803 ± 0.00259188 (W 0.00312792) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.955208 ± 0.00215997 (W 0.00107522) | 1.37529 ± 0.00602005 (W 0.00207322) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056109 ± 0.0001295 (W 8.07725e-05) | 0.074707 ± 0.000343206 (W 0.000133219) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056468 ± 5.80259e-05 (W 0.000166178) | 0.075218 ± 0.000401966 (W 0.000780789) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.172435 ± 0.00119785 (W 0.00092094) | 0.31991 ± 0.000434856 (W 0.000972024) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.177334 ± 0.000764775 (W 0.00110399) | 0.32042 ± 0.000380044 (W 0.00109873) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.357928 ± 0.000321118 (W 0.00106186) | 0.761866 ± 0.00215447 (W 0.00101088) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.358189 ± 0.000588586 (W 0.00136807) | 0.771016 ± 0.00094737 (W 0.00215551) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.631278 ± 0.000336887 (W 0.00120953) | 1.47123 ± 0.00258488 (W 0.00136909) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.634655 ± 0.0034417 (W 0.00167244) | 1.46868 ± 0.00345656 (W 0.00208167) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.9819 ± 0.0373941 (W 0.00386954) | 5.99422 ± 0.00261128 (W 0.00324746) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.97866 ± 0.0364626 (W 0.00256324) | 6.00645 ± 0.0176059 (W 0.00910889) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 17.1839 ± 0.150411 (W 0.0154789) | 29.1352 ± 0.116192 (W 0.0402712) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 16.8671 ± 0.0686332 (W 0.0338293) | 28.6708 ± 0.373386 (W 0.0394722) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.187194 ± 0.000293655 (W 0.00087814) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.916231 ± 0.00201728 (W 0.000738837) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.10446 ± 0.00725833 (W 0.00586541) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.13059 ± 0.00614288 (W 0.00380105) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 24.8747 ± 0.106804 (W 0.0329654) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 172.286 ± 0.400016 (W 0.0627916) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004529 ± 4.50592e-05 (W 3.64459e-05) | 0.00435 ± 5.7735e-06 (W 5.08547e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00454 ± 1.52753e-05 (W 3.40925e-05) | 0.00439 ± 2.51661e-05 (W 3.56371e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019289 ± 9.80833e-05 (W 6.12315e-05) | 0.019199 ± 0.000135192 (W 7.87166e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.0194 ± 4.59021e-05 (W 5.78991e-05) | 0.019149 ± 9.68005e-05 (W 9.79505e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.053859 ± 0.00029348 (W 0.0001582) | 0.053128 ± 0.000328684 (W 0.000162214) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054148 ± 0.000255343 (W 0.000977942) | 0.052898 ± 0.000179156 (W 0.000926418) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.111466 ± 0.000338979 (W 0.00043641) | 0.111746 ± 0.000467076 (W 0.00158855) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.111446 ± 0.000730767 (W 0.000267298) | 0.111066 ± 0.000607399 (W 0.000352989) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.847643 ± 0.010281 (W 0.000846355) | 0.795364 ± 0.00275044 (W 0.0017443) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.851873 ± 0.00710116 (W 0.00299882) | 0.796222 ± 0.0136946 (W 0.00232929) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 6.24451 ± 0.244458 (W 0.0073111) | 7.10319 ± 0.0159928 (W 0.00270983) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 6.72299 ± 0.140342 (W 0.0124202) | 7.12287 ± 0.0209462 (W 0.0123212) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.224683 ± 0.00345223 (W 0.00185514) | 0.223053 ± 0.00130031 (W 0.00200394) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.222772 ± 0.00132946 (W 0.00238009) | 0.221353 ± 0.000957701 (W 0.00184066) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.4516 ± 0.265552 (W 0.0215967) | 13.1996 ± 0.740492 (W 0.542542) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.6716 ± 0.233064 (W 0.0156809) | 14.2506 ± 0.648497 (W 0.150399) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.003649 ± 4.50592e-05 (W 4.49355e-05) | 0.00396 ± 3.51188e-05 (W 2.73861e-05) | 0.00288 ± 2.3094e-05 (W 4.26615e-05) | 🔵 colmat 1.09× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00454 ± 3e-05 (W 4.88794e-05) | 0.00488 ± 2.51661e-05 (W 3.99775e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01315 ± 0.000105642 (W 0.000179703) | 0.01407 ± 0.000113168 (W 9.20885e-05) | 0.017539 ± 0.000287536 (W 2.5774e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.015429 ± 7.89958e-05 (W 0.000187756) | 0.016509 ± 6.55515e-05 (W 6.94644e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.028919 ± 5.91636e-05 (W 0.000169204) | 0.030849 ± 6.4291e-05 (W 0.000109225) | 0.047069 ± 0.000159427 (W 0.000163099) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.037969 ± 0.000730023 (W 0.00157447) | 0.040128 ± 0.000160032 (W 0.00154431) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055408 ± 0.00055863 (W 0.000321159) | 0.059708 ± 0.0002498 (W 0.00028543) | 0.079398 ± 0.000227355 (W 9.84342e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.060488 ± 0.000525389 (W 0.000223101) | 0.066388 ± 0.000456877 (W 0.00021847) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.288331 ± 0.00107449 (W 0.00147708) | 0.363948 ± 0.000710023 (W 0.00161132) | 0.553583 ± 0.00269354 (W 0.0042351) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.469785 ± 0.00630405 (W 0.00126964) | 0.528393 ± 0.00953786 (W 0.00234745) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.68619 ± 0.0036915 (W 0.00174599) | 2.55498 ± 0.0280522 (W 0.00520616) | 5.86137 ± 0.031181 (W 0.00857884) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 3.48× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 2.4889 ± 0.0129945 (W 0.00396747) | 3.31709 ± 0.0333692 (W 0.00892974) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.123306 ± 0.000330807 (W 0.00065404) | 0.216614 ± 0.000590271 (W 0.00161908) | 0.142376 ± 0.000640625 (W 0.00177271) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.130065 ± 0.000599567 (W 0.0090807) | 0.224473 ± 0.000856874 (W 0.00142044) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.48559 ± 0.0180692 (W 0.00447685) | 5.81374 ± 0.00571551 (W 0.0128775) | 5.433 ± 0.0621745 (W 0.00875024) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.52296 ± 0.0148872 (W 0.00916718) | 5.91858 ± 0.00542007 (W 0.00942841) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.79929 ± 0.00990532 (W 0.00443864) | 7.238 ± 0.0359093 (W 0.00867586) | 14.7235 ± 0.0304538 (W 0.017406) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.92571 ± 0.0209456 (W 0.00548266) | 6.23767 ± 0.0196452 (W 0.0115724) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.178064 ± 0.000630215 (W 0.00142164) | 0.170934 ± 0.000291033 (W 0.00142566) | 0.136966 ± 0.00166544 (W 0.00122999) | · | 🔴 colmat 1.30× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.185885 ± 0.000584783 (W 0.00100772) | 0.179604 ± 0.000892767 (W 0.00125679) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00644 ± 7.02377e-05 (W 3.12922e-05) | 0.00596 ± 0.000177858 (W 4.05857e-05) | 0.02289 ± 8.50314e-05 (W 5.16943e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 3.55× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00739 ± 0.000100664 (W 0.000686954) | 0.007069 ± 0.000100732 (W 5.12172e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031109 ± 0.000318957 (W 0.000100648) | 0.028169 ± 0.0122101 (W 6.21305e-05) | 0.153995 ± 0.000291433 (W 0.000701819) | · | 🔵 colmat 4.95× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.031709 ± 0.000425245 (W 0.000934115) | 0.030389 ± 0.0001495 (W 0.000195959) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.088387 ± 0.000138264 (W 0.000782074) | 0.079307 ± 0.000410837 (W 0.000103234) | 0.501044 ± 0.00150568 (W 0.00117793) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 5.67× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.090417 ± 0.000471275 (W 0.00078125) | 0.088907 ± 0.00048451 (W 0.00186072) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205354 ± 0.00180046 (W 0.00141205) | 0.203982 ± 0.00332634 (W 0.00131535) | 1.18197 ± 0.00724475 (W 0.00103536) | · | 🔵 colmat 5.76× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.212903 ± 0.00113604 (W 0.000942676) | 0.217743 ± 0.000125544 (W 0.00135036) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.39011 ± 0.0277496 (W 0.00218394) | 1.88454 ± 0.00208674 (W 0.00789671) | 10.1813 ± 0.0131033 (W 0.0118624) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 7.32× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.37909 ± 0.00597761 (W 0.002908) | 1.89836 ± 0.000648812 (W 0.00615192) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 11.0304 ± 0.0324862 (W 0.0100124) | 15.3106 ± 0.0197494 (W 0.0199495) | 267.849 ± 0.804207 (W 0.215981) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 24.28× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 10.5934 ± 0.0853786 (W 0.01014) | 15.0252 ± 0.0364647 (W 0.0521619) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.477765 ± 0.000711632 (W 0.00135419) | 0.530533 ± 0.00833798 (W 0.00288289) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.434956 ± 0.00016547 (W 0.00131077) | 0.488275 ± 0.00264789 (W 0.00558369) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.9279 ± 0.0737566 (W 0.017611) | 30.849 ± 0.0782299 (W 0.0228925) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 26.7885 ± 0.0647316 (W 0.0290032) | 27.7932 ± 0.0738103 (W 0.0215477) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 37.4407 ± 0.532015 (W 0.0475573) | 48.1187 ± 0.198112 (W 0.0388938) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 30.8324 ± 0.875055 (W 0.0878642) | 40.2166 ± 0.161279 (W 0.0329928) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.775614 ± 0.0204442 (W 0.00146059) | 0.729107 ± 0.00439044 (W 0.00177953) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.713956 ± 0.0192997 (W 0.000900664) | 0.678278 ± 0.00257047 (W 0.00421999) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0017 ± 0.00012741 (W 1.22474e-05) | 0.00172 ± 0.000104403 (W 1.58114e-05) | 0.00167 ± 2.51661e-05 (W 3.11448e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00221 ± 0.000122882 (W 2.16795e-05) | 0.00223 ± 8.88819e-05 (W 0.000315642) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006169 ± 7.20902e-05 (W 3.15151e-05) | 0.00876 ± 0.000713185 (W 2.07437e-05) | 0.008459 ± 7.49689e-05 (W 6.70097e-05) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007569 ± 2.95014e-05 (W 4.84789e-05) | 0.01009 ± 0.000750267 (W 5.22236e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01369 ± 2.60832e-05 (W 4.8952e-05) | 0.016229 ± 0.00107095 (W 2.54617e-05) | 0.017 ± 6.55744e-05 (W 7.11779e-05) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.83 of the difference) | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.016509 ± 7.19745e-05 (W 4.85417e-05) | 0.019059 ± 0.00105315 (W 0.0008483) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025989 ± 0.000161967 (W 8.22022e-05) | 0.033959 ± 0.00140848 (W 6.37354e-05) | 0.031429 ± 0.00019975 (W 0.000137186) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030789 ± 5.03322e-05 (W 4.9295e-05) | 0.038248 ± 0.00156282 (W 8.54354e-05) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.136544 ± 0.000840013 (W 0.000957053) | 0.152255 ± 0.0023404 (W 0.0010873) | 0.145924 ± 0.000915484 (W 0.000936066) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.149165 ± 0.000173811 (W 0.000941095) | 0.165034 ± 0.00269593 (W 0.000627971) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.951069 ± 0.00925266 (W 0.00127107) | 0.969099 ± 0.00281941 (W 0.0018251) | 0.811106 ± 0.0046938 (W 0.000866874) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.948109 ± 0.0097252 (W 0.00137774) | 0.980159 ± 0.00709903 (W 0.00068963) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 5.7735e-06 (W 1.30384e-05) | 0.00051 ± 1.1547e-05 (W 8.94427e-06) | 0.00052 ± 1e-05 (W 1.41421e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00132 ± 1e-05 (W 1.54013e-05) | 0.00124 ± 1e-05 (W 1.30384e-05) | 0.00098 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00268 ± 4.6188e-05 (W 3.76829e-05) | 0.00253 ± 1.73205e-05 (W 1.93442e-05) | 0.00144 ± 1e-05 (W 1.48324e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.86× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00366 ± 2.51661e-05 (W 3.87195e-05) | 0.003499 ± 4.57202e-05 (W 3.05483e-05) | 0.00197 ± 2.08167e-05 (W 1.94216e-05) | · | 🔴 colmat 1.86× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00848 ± 0.000154662 (W 4.93883e-05) | 0.00815 ± 2.5697e-05 (W 4.93488e-05) | 0.00405 ± 8.96289e-05 (W 5.91456e-05) | · | 🔴 colmat 2.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.033199 ± 0.000780534 (W 0.000189048) | 0.032619 ± 0.000326241 (W 0.000228541) | 0.01704 ± 0.000286898 (W 0.000209669) | · | 🔴 colmat 1.95× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00416 ± 1.52753e-05 (W 3.75792e-05) | 0.00424 ± 5.05008e-05 (W 3.03315e-05) | 0.00319 ± 2.64575e-05 (W 2.86356e-05) | · | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00527 ± 1.58219e-05 (W 4.68743e-05) | 0.00526 ± 4.96689e-05 (W 1.92354e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013559 ± 6.40859e-05 (W 3.9323e-05) | 0.01412 ± 4.08697e-05 (W 3.98409e-05) | 0.01655 ± 0.000103828 (W 3.27613e-05) | · | 🔵 colmat 1.22× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.015709 ± 0.000149601 (W 0.000778378) | 0.016589 ± 0.000115544 (W 3.58092e-05) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029579 ± 4e-05 (W 8.04363e-05) | 0.030899 ± 0.000166233 (W 0.000140819) | 0.041699 ± 0.000158219 (W 0.000109198) | · | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039229 ± 0.00171586 (W 0.00162161) | 0.039779 ± 5.85947e-05 (W 0.00163251) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.054269 ± 0.000511254 (W 0.000190552) | 0.057558 ± 0.000257547 (W 0.00106549) | 0.069938 ± 0.000135795 (W 0.00011753) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.059128 ± 0.000626445 (W 0.000893801) | 0.090787 ± 0.000560833 (W 0.000224878) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.275831 ± 0.000524821 (W 0.00137453) | 0.312779 ± 0.00147539 (W 0.00103426) | 0.265011 ± 0.00144239 (W 0.000929446) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.30381 ± 0.000971772 (W 0.00140007) | 0.510113 ± 0.002705 (W 0.00217151) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.66872 ± 0.0106841 (W 0.0059957) | 2.40875 ± 0.00256216 (W 0.00493234) | 1.87659 ± 0.0462146 (W 0.00416233) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 1.74619 ± 0.0212252 (W 0.00240906) | 3.1415 ± 0.0210698 (W 0.00493833) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0057 ± 3e-05 (W 3.06301e-05) | 0.01231 ± 3.19427e-05 (W 8.46475e-05) | 0.00472 ± 2.08167e-05 (W 2.8464e-05) | 🔵 colmat 2.16× faster than `faer` | 🔴 colmat 1.21× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020749 ± 6.80686e-05 (W 3.9714e-05) | 0.049678 ± 9.60052e-05 (W 0.000113324) | 0.024999 ± 0.000181751 (W 0.000100021) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.052208 ± 0.000322894 (W 9.88494e-05) | 0.104637 ± 0.000386221 (W 0.000243432) | 0.075198 ± 0.000525008 (W 0.00021002) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108016 ± 0.00655278 (W 0.000153884) | 0.172615 ± 0.0008775 (W 0.000770955) | 0.408457 ± 0.00216577 (W 0.00117712) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 3.78× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.643669 ± 0.00128018 (W 0.0011136) | 0.701676 ± 0.00539451 (W 0.00139313) | 1.84222 ± 0.00609834 (W 0.00307893) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 3.4894 ± 0.00231275 (W 0.00298868) | 3.67949 ± 0.0334539 (W 0.00692495) | 9.44675 ± 0.0208378 (W 0.0145388) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.34015 ± 0.00155639 (W 0.00136889) | 0.436887 ± 0.00172056 (W 0.00128771) | 0.400627 ± 0.000739554 (W 0.00456362) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 10.2523 ± 0.0529054 (W 0.0081357) | 11.1515 ± 0.0279737 (W 0.00886295) | 12.9746 ± 0.0100521 (W 0.0207417) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.99548 ± 0.0510394 (W 0.00516875) | 9.89375 ± 0.045049 (W 0.0222221) | 53.5393 ± 0.0177305 (W 0.0686944) | · | 🔵 colmat 5.36× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.287311 ± 0.00211077 (W 0.00107923) | 0.278051 ± 0.0010057 (W 0.00116736) | 0.660709 ± 0.025876 (W 0.00493463) | · | 🔵 colmat 2.30× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011229 ± 0.000102031 (W 4.76046e-05) | 0.019909 ± 8.7409e-05 (W 9.81188e-05) | 0.011599 ± 7.50355e-05 (W 4.18951e-05) | 🔵 colmat 1.77× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012619 ± 9.13072e-05 (W 4.76057e-05) | 0.021559 ± 0.000231215 (W 9.96454e-05) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042478 ± 0.000427598 (W 4.9943e-05) | 0.070037 ± 0.000238426 (W 0.000111903) | 0.079567 ± 0.000504017 (W 0.000299164) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.045398 ± 0.000247286 (W 0.000125703) | 0.073588 ± 0.000184717 (W 0.000264042) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.105107 ± 0.000633193 (W 0.00142385) | 0.154695 ± 0.000398037 (W 0.000806598) | 0.170314 ± 7.93725e-05 (W 0.00100116) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.128576 ± 0.000344287 (W 0.00115933) | 0.179155 ± 0.000259577 (W 0.000869095) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.213303 ± 0.00157128 (W 0.00084983) | 0.275081 ± 0.000494342 (W 0.000915546) | 0.670298 ± 0.00225545 (W 0.00263284) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.268581 ± 0.00110453 (W 0.00146678) | 0.32923 ± 0.00113556 (W 0.00150195) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.20553 ± 0.00791915 (W 0.00168233) | 1.25959 ± 0.0040914 (W 0.00165226) | 3.25273 ± 0.0100093 (W 0.00546494) | · | 🔵 colmat 2.70× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 1.48813 ± 0.00260402 (W 0.00169508) | 1.55025 ± 0.00888375 (W 0.00259545) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 7.7157 ± 0.128739 (W 0.00717688) | 7.896 ± 0.162895 (W 0.00884484) | 20.8922 ± 0.04388 (W 0.0260126) | · | 🔵 colmat 2.71× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 8.66473 ± 0.0253329 (W 0.0125995) | 8.79779 ± 0.129001 (W 0.0112057) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.584281 ± 0.000675367 (W 0.00142684) | 0.673379 ± 0.00420312 (W 0.0017203) | 0.854502 ± 0.00157082 (W 0.00411583) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.745716 ± 0.0029166 (W 0.00165201) | 0.891502 ± 0.00798112 (W 0.00335406) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 24.687 ± 0.0727046 (W 0.0339213) | 24.0425 ± 0.0570571 (W 0.0201743) | 32.5817 ± 0.210977 (W 0.0211752) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.5693 ± 0.0531218 (W 0.0285859) | 27.3811 ± 0.0618694 (W 0.026524) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.5912 ± 0.0410984 (W 0.00633264) | 10.5007 ± 0.0434527 (W 0.00733254) | 54.732 ± 0.14168 (W 0.0755963) | · | 🔵 colmat 5.17× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.9675 ± 0.112394 (W 0.0104559) | 10.9413 ± 0.0225676 (W 0.0183162) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.30436 ± 0.00313932 (W 0.00152725) | 0.294551 ± 0.00201244 (W 0.00115748) | 0.717097 ± 0.00737285 (W 0.00659261) | · | 🔵 colmat 2.36× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.30877 ± 0.0013308 (W 0.00142237) | 0.302071 ± 0.00137332 (W 0.00146387) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039279 ± 0.000303991 (W 8.18975e-05) | 0.095097 ± 0.000138564 (W 9.42338e-05) | 0.079368 ± 8.02517e-05 (W 0.000807618) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.039559 ± 0.000381357 (W 8.45589e-05) | 0.095087 ± 0.000115902 (W 0.000743962) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.141006 ± 0.000827146 (W 0.000197021) | 0.356049 ± 0.000195679 (W 0.000962334) | 0.142535 ± 0.000244166 (W 0.000780019) | 🔵 colmat 2.53× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.141635 ± 0.000848729 (W 0.000985083) | 0.356009 ± 0.000196554 (W 0.000977908) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.32497 ± 0.000384357 (W 0.000855209) | 0.788615 ± 0.000530434 (W 0.0292872) | 0.34085 ± 0.000703247 (W 0.000822167) | 🔵 colmat 2.43× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.324429 ± 0.00107543 (W 0.0014208) | 0.788115 ± 0.000555698 (W 0.00103042) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.597861 ± 0.00137225 (W 0.000968817) | 1.72767 ± 0.00868693 (W 0.000846947) | 0.680818 ± 0.00216538 (W 0.00100953) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.60324 ± 0.00300787 (W 0.00133011) | 1.72464 ± 0.000322872 (W 0.0014895) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.01768 ± 0.00784504 (W 0.00299217) | 8.08716 ± 0.00735925 (W 0.0131247) | 3.97656 ± 0.0190661 (W 0.00812571) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.02077 ± 0.0108836 (W 0.00450225) | 8.06411 ± 0.00671097 (W 0.00674354) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 19.001 ± 0.0637531 (W 0.0143478) | 45.1965 ± 0.0613101 (W 0.0417138) | 30.6005 ± 0.519277 (W 0.256095) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 18.9684 ± 0.0342732 (W 0.0185074) | 45.4869 ± 0.753002 (W 0.0355929) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.534423 ± 0.00246958 (W 0.00125564) | 0.840993 ± 0.00238806 (W 0.00139954) | 0.61539 ± 0.00276339 (W 0.00296806) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.533653 ± 0.00244005 (W 0.00250314) | 0.838193 ± 0.000890635 (W 0.00156532) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.9733 ± 0.0140675 (W 0.0176765) | 19.5707 ± 0.000857962 (W 0.0137024) | 19.3879 ± 0.210069 (W 0.0417199) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.9783 ± 0.0116022 (W 0.0126014) | 19.5544 ± 0.0238714 (W 0.0167331) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 17.9989 ± 0.0186418 (W 0.0397722) | 23.6887 ± 0.055987 (W 0.0325322) | 41.291 ± 0.121022 (W 0.0453288) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 17.9984 ± 0.0194842 (W 0.0278356) | 23.639 ± 0.0326628 (W 0.0261868) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.577662 ± 0.00951738 (W 0.00543655) | 0.88605 ± 0.00242478 (W 0.0031505) | 1.35907 ± 0.00263919 (W 0.00639325) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.581412 ± 0.0140276 (W 0.004763) | 0.888722 ± 0.00626936 (W 0.0035188) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.096587 ± 0.000715472 (W 0.000820658) | 0.123017 ± 0.00178655 (W 0.000703825) | 0.112307 ± 0.000244166 (W 0.000814847) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.098847 ± 0.0113114 (W 0.0006496) | 0.123376 ± 0.000444335 (W 0.000815015) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.373448 ± 0.00209122 (W 0.00148058) | 0.62932 ± 0.00132333 (W 0.000835297) | 0.411177 ± 0.000698952 (W 0.00119401) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.372358 ± 0.00194824 (W 0.00143112) | 0.644389 ± 0.00252379 (W 0.00309555) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.816964 ± 0.00405542 (W 0.00108326) | 1.39865 ± 0.00562222 (W 0.00105447) | 0.870092 ± 0.00156989 (W 0.000795286) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.813185 ± 0.00601994 (W 0.00109356) | 1.4532 ± 0.00298658 (W 0.00186272) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.46636 ± 0.00919136 (W 0.001461) | 2.32824 ± 0.00545024 (W 0.00373321) | 1.72642 ± 0.00317717 (W 0.00381841) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.47001 ± 0.00360943 (W 0.00210089) | 2.33041 ± 0.00578769 (W 0.00401705) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.10131 ± 0.0107575 (W 0.00530008) | 11.0141 ± 0.00850468 (W 0.0101267) | 9.06268 ± 0.0119396 (W 0.0030866) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.1197 ± 0.00621853 (W 0.0141675) | 11.0273 ± 0.0341141 (W 0.0058313) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 41.8245 ± 0.187486 (W 0.095887) | 62.6315 ± 0.244373 (W 0.088873) | 67.7074 ± 1.99411 (W 0.0839459) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 42.0721 ± 0.0317393 (W 0.0604289) | 62.7367 ± 0.222496 (W 0.0703562) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.96131 ± 0.00300102 (W 0.00198857) | 1.37288 ± 0.00168719 (W 0.00193944) | 1.46132 ± 0.00756845 (W 0.00456364) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.967118 ± 0.00542336 (W 0.00177062) | 1.37594 ± 0.0026934 (W 0.00250088) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 31.9582 ± 0.382494 (W 0.0407778) | 35.8642 ± 0.0691645 (W 0.0322922) | 52.3436 ± 0.352924 (W 0.403842) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 31.8118 ± 0.331962 (W 0.0265334) | 35.9161 ± 0.0945113 (W 0.0311904) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.3362 ± 0.0765269 (W 0.0496792) | 39.6682 ± 0.0519075 (W 0.0255255) | 89.4984 ± 0.463835 (W 0.121376) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 35.5378 ± 0.0496456 (W 0.0353849) | 39.718 ± 0.0699688 (W 0.0382925) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.0045 ± 0.00423287 (W 0.00527162) | 1.41394 ± 0.00269836 (W 0.00896494) | 2.50475 ± 0.0111947 (W 0.00539261) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.00535 ± 0.00131487 (W 0.00331444) | 1.41416 ± 0.00588899 (W 0.00230005) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056309 ± 0.000101933 (W 0.000187918) | 0.074997 ± 0.000112829 (W 0.000822598) | 0.071698 ± 5.1316e-05 (W 9.66913e-05) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.056488 ± 0.000170978 (W 0.000153233) | 0.075488 ± 6.86319e-05 (W 0.000140852) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.171495 ± 0.000229064 (W 0.00091479) | 0.32057 ± 0.0014575 (W 0.00108374) | 0.474095 ± 0.00346189 (W 0.0010964) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.176985 ± 0.00133327 (W 0.000802777) | 0.320889 ± 0.001818 (W 0.0015199) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.356699 ± 0.000773938 (W 0.00139528) | 0.760615 ± 0.0018093 (W 0.000883308) | 0.568392 ± 0.00146603 (W 0.00125741) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.356919 ± 0.00121643 (W 0.000861402) | 0.770735 ± 0.000598106 (W 0.00252783) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.628318 ± 0.00286449 (W 0.00138002) | 1.46621 ± 0.00390588 (W 0.00197125) | 1.08561 ± 0.00125689 (W 0.00311947) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.629885 ± 0.00320701 (W 0.00114311) | 1.473 ± 0.00574869 (W 0.00158429) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.92921 ± 0.0392112 (W 0.00242648) | 5.95211 ± 0.00750653 (W 0.0107585) | 4.91179 ± 0.00924303 (W 0.00935602) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.94897 ± 0.023748 (W 0.00174659) | 5.96497 ± 0.0316541 (W 0.00142568) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 16.9492 ± 0.154909 (W 0.0128823) | 27.7537 ± 0.151341 (W 0.0144464) | 30.0349 ± 0.240778 (W 0.025443) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 16.8204 ± 0.0772406 (W 0.0740098) | 27.7963 ± 0.137285 (W 0.0296795) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.202503 ± 0.00033756 (W 0.000889887) | - | 0.200714 ± 0.000583866 (W 0.000903911) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.905712 ± 0.00192882 (W 0.000988473) | - | 0.918021 ± 0.00520779 (W 0.000382121) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 2.96326 ± 0.00773678 (W 0.00262831) | - | 4.04116 ± 0.0122948 (W 0.00600498) | - | 🔵 colmat 1.36× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 4.95944 ± 0.00210487 (W 0.00274738) | - | 7.62244 ± 0.0249274 (W 0.00532752) | - | 🔵 colmat 1.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 24.1139 ± 0.0283368 (W 0.0109884) | - | 26.3101 ± 0.0760893 (W 0.0144049) | - | 🔵 colmat 1.09× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 175.055 ± 0.155873 (W 0.0946334) | - | 334.078 ± 2.50379 (W 0.236455) | - | 🔵 colmat 1.91× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00444 ± 1e-05 (W 5.94138e-05) | 0.00441 ± 2.64575e-05 (W 5.55806e-05) | 0.01414 ± 3.56417e-05 (W 3.9323e-05) | · | 🔵 colmat 3.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00558 ± 6.55744e-05 (W 4.9295e-05) | 0.004389 ± 6.00028e-05 (W 3.74166e-05) | 0.00678 ± 7.99396e-05 (W 3.35142e-05) | 🔴 colmat 1.27× slower than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019409 ± 0.000112694 (W 0.000136126) | 0.019479 ± 0.000131936 (W 6.6282e-05) | 0.030679 ± 0.00015308 (W 6.87023e-05) | · | 🔵 colmat 1.58× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01923 ± 3.60555e-05 (W 7.30021e-05) | 0.019429 ± 0.000196044 (W 6.99092e-05) | 0.054049 ± 8.32887e-05 (W 7.44399e-05) | · | 🔵 colmat 2.81× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054468 ± 0.000272213 (W 0.000111536) | 0.054058 ± 0.000167033 (W 0.000115236) | 0.057849 ± 0.000576585 (W 0.000220459) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.055229 ± 0.000265161 (W 0.000569376) | 0.053928 ± 0.000280416 (W 8.33199e-05) | 0.095247 ± 0.000514328 (W 0.000717795) | · | 🔵 colmat 1.72× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110087 ± 0.000870912 (W 0.000226341) | 0.110667 ± 0.000240583 (W 0.00109839) | 0.224992 ± 0.00283486 (W 0.00455928) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.110257 ± 0.000414532 (W 0.000239934) | 0.111156 ± 0.000471933 (W 0.001221) | 0.262561 ± 0.00156759 (W 0.00419099) | · | 🔵 colmat 2.38× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.849773 ± 0.00358561 (W 0.00172941) | 0.793985 ± 0.0166028 (W 0.0025416) | 1.3939 ± 0.00693934 (W 0.00644022) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.849753 ± 0.0049219 (W 0.0013112) | 0.791515 ± 0.0157685 (W 0.00193125) | 1.43592 ± 0.00743629 (W 0.00374226) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.95833 ± 0.141256 (W 0.00769504) | 6.81144 ± 0.0119723 (W 0.0117268) | 11.4555 ± 0.0702657 (W 0.0195498) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 6.18082 ± 0.133649 (W 0.00612448) | 6.81089 ± 0.0192711 (W 0.00925095) | 11.5464 ± 0.0993296 (W 0.0181221) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.239812 ± 0.000656836 (W 0.00140336) | 0.238962 ± 0.00166692 (W 0.000976788) | 0.336099 ± 0.00704753 (W 0.0042521) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.239102 ± 0.0086004 (W 0.000910749) | 0.238173 ± 0.000644826 (W 0.00170756) | 0.460004 ± 0.00642968 (W 0.00459817) | · | 🔵 colmat 1.92× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.8332 ± 0.0306253 (W 0.0132979) | 12.8072 ± 0.0972442 (W 0.0198949) | 19.0239 ± 0.600135 (W 0.0920417) | · | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.8727 ± 0.0531697 (W 0.0162579) | 12.8595 ± 0.0622923 (W 0.0141104) | 19.2649 ± 0.515543 (W 0.125641) | · | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00934 ± 0.00010583 (W 6.44996e-05) | 0.0069 ± 0.000102504 (W 3.98397e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01095 ± 7.02377e-05 (W 4.14644e-05) | 0.007379 ± 1.53948e-05 (W 5.75517e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033439 ± 8.11193e-05 (W 0.000113886) | 0.031429 ± 0.000491528 (W 0.000166373) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039299 ± 0.000101933 (W 0.000106345) | 0.030639 ± 3e-05 (W 8.85788e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077227 ± 0.000410496 (W 0.000186851) | 0.077798 ± 0.000290804 (W 0.000885772) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.126076 ± 0.00147832 (W 0.00168387) | 0.105887 ± 0.000375868 (W 0.00114814) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.145496 ± 0.000121327 (W 0.00102676) | 0.359758 ± 0.00117672 (W 0.00304721) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.251882 ± 0.0033069 (W 0.00194247) | 0.243332 ± 0.00142162 (W 0.000795849) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.831783 ± 0.00328457 (W 0.00185471) | 3.28411 ± 0.0092545 (W 0.0105894) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 1.28598 ± 0.00818639 (W 0.00193856) | 1.57582 ± 0.0150839 (W 0.00256701) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.37729 ± 0.0158789 (W 0.00638382) | 17.3176 ± 0.0621855 (W 0.034484) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 6.92148 ± 0.0306677 (W 0.0112674) | 8.93512 ± 0.021478 (W 0.00950542) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.458385 ± 0.00224361 (W 0.00199746) | 0.821884 ± 0.0544962 (W 0.0113126) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.491504 ± 0.00135153 (W 0.00238566) | 0.532293 ± 0.00375274 (W 0.00146056) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 17.9475 ± 0.0188694 (W 0.0296303) | 50.5731 ± 0.146283 (W 0.111571) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.7504 ± 0.172483 (W 0.0595861) | 25.9341 ± 0.179589 (W 0.0349883) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.2643 ± 0.0643639 (W 0.0166732) | 82.2904 ± 1.06101 (W 0.0763262) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 20.8007 ± 0.0496869 (W 0.102665) | 22.4416 ± 0.209658 (W 0.0170083) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.448405 ± 0.00410213 (W 0.00127182) | 2.37268 ± 0.00593296 (W 0.00600296) | - | 🔵 colmat 5.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.537773 ± 0.00127525 (W 0.00147683) | 0.571421 ± 0.000540978 (W 0.00134125) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01006 ± 7.75263e-05 (W 5.82769e-05) | 0.00913 ± 1.52753e-05 (W 3.25469e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01299 ± 3.751e-05 (W 7.55798e-05) | 0.01054 ± 9.11062e-05 (W 0.000117086) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.057698 ± 0.000345302 (W 0.000149319) | 0.055348 ± 0.000224255 (W 0.000262565) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.067087 ± 0.000248731 (W 0.000174649) | 0.060538 ± 0.000301993 (W 0.000221427) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.173165 ± 0.000165973 (W 0.000727967) | 0.173845 ± 0.000530817 (W 0.00162847) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.227183 ± 0.00109409 (W 0.000986564) | 0.208164 ± 0.0013622 (W 0.00126135) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.417795 ± 0.0152905 (W 0.00129535) | 0.523304 ± 0.00301182 (W 0.00389209) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.411627 ± 0.000519142 (W 0.00192397) | 0.581231 ± 0.00202784 (W 0.00407567) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.97615 ± 0.0563973 (W 0.00178548) | 4.24912 ± 0.0351357 (W 0.00779057) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.32769 ± 0.0771044 (W 0.0219871) | 4.55234 ± 0.02376 (W 0.0155776) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 23.0681 ± 0.0985623 (W 0.244893) | 30.0386 ± 0.0974098 (W 0.0428383) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.9082 ± 0.0949174 (W 0.0814044) | 31.7328 ± 0.0625008 (W 0.326747) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.24144 ± 0.00314183 (W 0.00647139) | 1.78355 ± 0.0311969 (W 0.0212827) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.15176 ± 0.00255748 (W 0.0012894) | 1.19894 ± 0.00746651 (W 0.00301961) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 69.1825 ± 0.261799 (W 0.105207) | 111.905 ± 1.7263 (W 0.159381) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 66.7644 ± 0.269796 (W 0.0452157) | 73.3491 ± 0.10531 (W 0.0448736) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 66.4096 ± 0.24548 (W 0.180021) | 68.781 ± 0.0964964 (W 0.188444) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 76.7481 ± 1.41946 (W 0.843357) | 94.4599 ± 0.685468 (W 0.129128) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.02369 ± 0.00324298 (W 0.00119095) | 1.08509 ± 0.00820691 (W 0.00101019) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.37555 ± 0.00747992 (W 0.00135325) | 1.65889 ± 0.0562136 (W 0.011427) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00398 ± 0.000110151 (W 2.30911e-05) | 0.00689 ± 3e-05 (W 1.31985e-05) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00341 ± 5.85947e-05 (W 2.30217e-05) | 0.00351 ± 5.7735e-06 (W 4.30116e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018109 ± 0.00023918 (W 6.10434e-05) | 0.050178 ± 0.000155211 (W 0.0001106) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017049 ± 0.000161649 (W 8.92933e-05) | 0.020339 ± 9.02792e-05 (W 6.83103e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.045079 ± 0.000277308 (W 0.00012079) | 0.267582 ± 0.000289719 (W 0.00109469) | - | 🔵 colmat 5.94× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.043448 ± 0.000283655 (W 9.42141e-05) | 0.047598 ± 0.000228692 (W 0.000967395) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.089377 ± 0.00037679 (W 0.000173194) | 0.485903 ± 0.000788417 (W 0.00106896) | - | 🔵 colmat 5.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.092637 ± 0.000217025 (W 0.000982939) | 0.101097 ± 9.0185e-05 (W 0.000648317) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.515443 ± 0.00108357 (W 0.0018707) | 1.32676 ± 0.0012023 (W 0.00211148) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.512244 ± 0.00272932 (W 0.00144985) | 0.617079 ± 0.00598713 (W 0.00206074) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 3.08993 ± 0.0126154 (W 0.00145836) | 4.7115 ± 0.00854122 (W 0.00368137) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 3.27272 ± 0.0120655 (W 0.0643283) | 3.78595 ± 0.0134117 (W 0.0016309) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00083 ± 5.7735e-06 (W 1.51658e-05) | 0.0007 ± 1e-05 (W 1.51658e-05) | 0.00086 ± 5.7735e-06 (W 1.92354e-05) | 🔴 colmat 1.19× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00201 ± 2.08167e-05 (W 2.30217e-05) | 0.00176 ± 1e-05 (W 2.54951e-05) | 0.001789 ± 5.50757e-06 (W 1.87136e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00359 ± 1.76163e-05 (W 3.56371e-05) | 0.00323 ± 3.05505e-05 (W 2.68328e-05) | 0.00292 ± 1.73205e-05 (W 1.34164e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005289 ± 1.78979e-05 (W 3.34843e-05) | 0.004819 ± 5.11892e-05 (W 2.07654e-05) | 0.0042 ± 5.7735e-06 (W 2.19818e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.016379 ± 9.46942e-05 (W 0.000105282) | 0.015589 ± 0.00030348 (W 9.30554e-05) | 0.01165 ± 0.000222913 (W 4.7951e-05) | · | 🔴 colmat 1.41× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060458 ± 0.000184717 (W 0.000322924) | 0.057878 ± 0.000374139 (W 0.00025715) | 0.040549 ± 0.00103157 (W 0.00118005) | · | 🔴 colmat 1.49× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00955 ± 5.50757e-05 (W 4.77001e-05) | 0.00761 ± 6.02771e-05 (W 4.65425e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01197 ± 4.98698e-05 (W 3.85136e-05) | 0.00831 ± 7.00024e-05 (W 5.40944e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032349 ± 0.000104403 (W 5.97495e-05) | 0.032849 ± 0.000170098 (W 8.61394e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040959 ± 0.000410406 (W 0.000108859) | 0.032059 ± 0.000218251 (W 0.000104547) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.074228 ± 0.00044456 (W 0.000170089) | 0.079668 ± 0.000416197 (W 0.000887993) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.094747 ± 0.000962306 (W 0.000586626) | 0.107067 ± 0.000546855 (W 0.00241646) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.139125 ± 0.000850316 (W 0.000251058) | 0.248623 ± 0.00143366 (W 0.0024128) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.182015 ± 0.000564341 (W 0.000877317) | 0.239102 ± 0.00093297 (W 0.00153712) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.822264 ± 0.00102544 (W 0.00227296) | 2.50911 ± 0.0167634 (W 0.00845067) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.976489 ± 0.00728054 (W 0.00238301) | 1.52945 ± 0.0161805 (W 0.00566969) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.15668 ± 0.0101491 (W 0.00359171) | 13.0482 ± 0.0440465 (W 0.0253295) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 6.07647 ± 0.0449329 (W 0.0553922) | 8.80858 ± 0.0484594 (W 0.0115176) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02365 ± 0.000175548 (W 8.9695e-05) | 0.030119 ± 0.000298385 (W 0.000129538) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.086128 ± 0.000444478 (W 0.000310639) | 0.143696 ± 0.00053272 (W 0.000765092) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.184744 ± 0.0013517 (W 0.000860999) | 0.30856 ± 0.000188237 (W 0.000992925) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.340209 ± 0.00235979 (W 0.00112259) | 0.60124 ± 0.00172025 (W 0.00207414) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 2.14316 ± 0.00678601 (W 0.00198937) | 3.44712 ± 0.15382 (W 0.00422859) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 12.1625 ± 0.0712668 (W 0.0326779) | 19.0645 ± 1.84076 (W 0.0499013) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.10787 ± 0.0128439 (W 0.00241667) | 2.21324 ± 0.0630852 (W 0.0125184) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 39.1176 ± 0.141193 (W 0.108069) | 94.757 ± 2.41922 (W 1.16079) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 37.0719 ± 0.16936 (W 0.0404267) | 37.8469 ± 0.0976869 (W 0.069487) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.22166 ± 0.0144868 (W 0.00311496) | 1.26083 ± 0.0149443 (W 0.00616678) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.044198 ± 0.000102504 (W 0.000162786) | 0.051488 ± 0.000243106 (W 0.000324386) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02469 ± 3.00056e-05 (W 6.47086e-05) | 0.044919 ± 0.000111505 (W 0.000210937) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.156645 ± 0.00106522 (W 0.000752509) | 0.226783 ± 0.000585064 (W 0.00116034) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.145755 ± 0.00227077 (W 0.00154585) | 0.191664 ± 0.000755072 (W 0.00159006) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.340309 ± 0.000829478 (W 0.000797697) | 0.481135 ± 0.000661037 (W 0.00133357) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.385357 ± 0.00148382 (W 0.000303012) | 0.453336 ± 0.00179925 (W 0.00117763) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.671187 ± 0.00160221 (W 0.0014349) | 0.951839 ± 0.00433066 (W 0.00140529) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.803445 ± 0.00646286 (W 0.00095714) | 0.88875 ± 0.00424186 (W 0.00269979) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.41178 ± 0.0045562 (W 0.00440444) | 5.61919 ± 0.0259872 (W 0.00719254) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.77965 ± 0.00702807 (W 0.00216129) | 5.35467 ± 0.14961 (W 0.0101513) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 27.4991 ± 1.40752 (W 0.0562854) | 34.4307 ± 0.0254453 (W 0.0396776) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 28.3116 ± 0.0342547 (W 0.0327069) | 30.5977 ± 0.0914895 (W 0.0234401) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.97774 ± 0.0254448 (W 0.00357056) | 3.04995 ± 0.0963615 (W 0.0160923) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.22384 ± 0.00500953 (W 0.00355951) | 2.43906 ± 0.0176492 (W 0.0039403) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 98.9615 ± 1.64222 (W 0.165615) | 159.113 ± 2.13761 (W 0.971818) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 94.7682 ± 0.129958 (W 0.0657442) | 101.705 ± 0.371317 (W 0.384599) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 39.3553 ± 0.0910735 (W 0.038389) | 40.1035 ± 0.0445553 (W 0.0283952) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 40.3073 ± 0.152458 (W 0.0937081) | 42.4866 ± 0.0944062 (W 0.0526385) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.30077 ± 0.001757 (W 0.00377264) | 1.3299 ± 0.0118637 (W 0.00297939) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.15829 ± 0.00109866 (W 0.00236316) | 1.2116 ± 0.00324825 (W 0.00163025) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049518 ± 0.000125033 (W 7.25899e-05) | 0.106846 ± 0.000220636 (W 0.000781252) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049738 ± 0.000318497 (W 8.22697e-05) | 0.107176 ± 0.000217233 (W 0.000779796) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.206324 ± 0.0007695 (W 0.000888115) | 0.427597 ± 0.00144721 (W 0.00114647) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.206813 ± 0.000693998 (W 0.0008307) | 0.431406 ± 0.00190518 (W 0.00200127) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.531572 ± 0.00055984 (W 0.00106671) | 0.991978 ± 0.0015292 (W 0.00126323) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.532343 ± 0.000360185 (W 0.00141637) | 0.990589 ± 0.00211174 (W 0.000528839) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.10469 ± 0.00203116 (W 0.00186303) | 2.27848 ± 0.00390133 (W 0.00637749) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.1073 ± 0.00105781 (W 0.0025912) | 2.28226 ± 0.00366175 (W 0.00253007) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.51399 ± 0.166016 (W 0.0066667) | 12.9086 ± 0.222624 (W 0.0150713) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 6.5863 ± 0.178097 (W 0.00585305) | 12.8423 ± 0.222687 (W 0.0149468) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 41.6101 ± 0.668499 (W 0.278971) | 74.9652 ± 0.138133 (W 0.619727) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 41.1964 ± 0.392564 (W 0.0389829) | 74.8604 ± 0.243641 (W 0.317666) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.28443 ± 0.0174083 (W 0.00834871) | 1.63947 ± 0.0143296 (W 0.00489554) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.27895 ± 0.0140704 (W 0.00136504) | 1.65737 ± 0.010606 (W 0.00403257) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 48.8583 ± 0.0527115 (W 0.0263215) | 56.653 ± 0.156638 (W 0.0436213) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 48.832 ± 0.0788879 (W 0.0546596) | 56.4854 ± 0.126617 (W 0.0568672) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 40.1576 ± 0.0335961 (W 0.0429247) | 47.4679 ± 0.110234 (W 0.0293529) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 40.1695 ± 0.0134149 (W 0.0447231) | 47.5067 ± 0.0535365 (W 0.0247824) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.18363 ± 0.0107151 (W 0.00159442) | 1.57005 ± 0.00782918 (W 0.00199424) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.18133 ± 0.00250915 (W 0.0018037) | 1.57168 ± 0.00823165 (W 0.00422767) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125716 ± 0.00996121 (W 0.000125897) | 0.155735 ± 0.000966247 (W 0.000924054) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125516 ± 0.000257941 (W 0.00012973) | 0.155815 ± 0.00196869 (W 0.000646699) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.548983 ± 0.00585625 (W 0.00122902) | 0.766345 ± 0.00156655 (W 0.0011557) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.543423 ± 0.00178442 (W 0.00143187) | 0.768915 ± 0.00199575 (W 0.000856222) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.25857 ± 0.00223489 (W 0.00199984) | 1.9132 ± 0.00736492 (W 0.000873126) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 1.26199 ± 0.00220874 (W 0.00141998) | 1.91299 ± 0.00298391 (W 0.00232138) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.4839 ± 0.000349082 (W 0.00290954) | 3.38207 ± 0.00848224 (W 0.00390081) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 2.50312 ± 0.00641433 (W 0.00218251) | 3.38688 ± 0.00918382 (W 0.00191787) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.8055 ± 0.22004 (W 0.0069955) | 18.9772 ± 0.171548 (W 0.0213222) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 14.8209 ± 0.183032 (W 0.0113719) | 19.3095 ± 0.224598 (W 0.0401093) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 94.3074 ± 1.03659 (W 0.352067) | 112.925 ± 0.333895 (W 0.457382) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 94.2767 ± 0.0832154 (W 0.303613) | 113.697 ± 0.402527 (W 0.346526) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.4258 ± 0.0195341 (W 0.00388853) | 2.85717 ± 0.0143631 (W 0.00744537) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.43067 ± 0.0241521 (W 0.0022034) | 2.88327 ± 0.0130158 (W 0.00270823) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 108.488 ± 0.22036 (W 0.0668525) | 112.041 ± 0.168772 (W 0.0792208) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 113.235 ± 2.63659 (W 0.126169) | 112.61 ± 0.202122 (W 0.0920442) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 100.016 ± 0.242508 (W 0.0310474) | 103.595 ± 0.167152 (W 0.0527365) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 100.209 ± 0.197718 (W 0.080254) | 103.695 ± 0.17104 (W 0.0601662) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.3419 ± 0.0117196 (W 0.00873718) | 2.81558 ± 0.00969905 (W 0.00311682) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.35033 ± 0.0135438 (W 0.0022108) | 2.81843 ± 0.0159537 (W 0.00286981) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.065798 ± 0.000205183 (W 0.000123369) | 0.093527 ± 0.000297377 (W 0.000893851) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.065738 ± 0.000102144 (W 0.000797924) | 0.093537 ± 0.0001253 (W 0.000912206) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.252741 ± 0.000471233 (W 0.0009009) | 0.408727 ± 0.000102504 (W 0.00136201) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.253852 ± 6.55744e-05 (W 0.000869856) | 0.422107 ± 0.000989764 (W 0.00209597) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.566472 ± 0.000928565 (W 0.00125399) | 0.990558 ± 0.00220257 (W 0.000698955) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.567062 ± 0.00167309 (W 0.00106329) | 0.991758 ± 0.00780074 (W 0.00115508) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.11591 ± 0.00575836 (W 0.00133433) | 1.98225 ± 0.00437646 (W 0.00199571) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.11736 ± 0.0030014 (W 0.00495348) | 1.98597 ± 0.00417155 (W 0.0014931) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.62941 ± 0.010935 (W 0.00234385) | 9.80967 ± 0.0353781 (W 0.0130644) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 6.66829 ± 0.0277999 (W 0.00651275) | 9.80608 ± 0.0210979 (W 0.00557234) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 44.2227 ± 0.0940484 (W 0.0390467) | 56.9233 ± 0.205523 (W 0.105858) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 44.3628 ± 0.071411 (W 0.0455963) | 56.5237 ± 0.0319378 (W 0.0628445) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.404628 ± 0.00108254 (W 0.00103297) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21153 ± 0.00422154 (W 0.00164213) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.55188 ± 0.00622358 (W 0.00774176) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1137 ± 0.0144715 (W 0.0104165) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 57.0697 ± 0.116025 (W 0.0835456) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 280.987 ± 1.46132 (W 0.200803) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.012849 ± 7.84241e-05 (W 4.66401e-05) | 0.0136 ± 1.47309e-05 (W 6.65222e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.012859 ± 7.50355e-05 (W 6.99593e-05) | 0.013599 ± 2.94449e-05 (W 2.81656e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065658 ± 6.55744e-05 (W 0.000100981) | 0.069948 ± 0.000170098 (W 0.000238998) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065738 ± 0.000239653 (W 0.000943864) | 0.069908 ± 3.51188e-05 (W 9.17889e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.186824 ± 0.00136398 (W 0.00147551) | 0.195004 ± 0.000210792 (W 0.00099533) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.186664 ± 0.00143438 (W 0.000816933) | 0.194714 ± 0.000326241 (W 0.00098182) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.432506 ± 0.00125553 (W 0.000923486) | 0.424707 ± 0.00162945 (W 0.00134324) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.430546 ± 0.00141587 (W 0.000460906) | 0.424716 ± 0.000980602 (W 0.00163285) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.91205 ± 0.00372186 (W 0.00134295) | 2.90492 ± 0.00797621 (W 0.00247613) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.91762 ± 0.00833427 (W 0.00229706) | 2.90621 ± 0.00128566 (W 0.00117321) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.7582 ± 0.623539 (W 0.0155273) | 20.7035 ± 0.725563 (W 0.0182054) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.7671 ± 0.623496 (W 0.0153662) | 20.8113 ± 0.780843 (W 0.0223752) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.774406 ± 0.00357061 (W 0.00132453) | 0.808983 ± 0.0193552 (W 0.00231402) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.775386 ± 0.00121826 (W 0.000952985) | 0.781854 ± 0.0211815 (W 0.000634211) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 49.3458 ± 0.0838803 (W 0.0280056) | 48.7994 ± 0.20218 (W 0.0396399) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.4603 ± 0.0931288 (W 0.039989) | 48.7998 ± 0.141275 (W 0.0816924) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00829 ± 6.39296e-05 (W 3.5457e-05) | 0.00633 ± 1.18462e-05 (W 4.84066e-05) | 0.00454 ± 2.51661e-05 (W 3.57099e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.83× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00961 ± 3.09892e-05 (W 6.2946e-05) | 0.00746 ± 7.81025e-05 (W 6.20741e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030479 ± 0.000134536 (W 0.000737157) | 0.026039 ± 0.000185023 (W 8.89281e-05) | 0.021219 ± 0.00046694 (W 0.000110355) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034079 ± 0.000100167 (W 0.000107048) | 0.029569 ± 7.93725e-05 (W 7.85493e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.072538 ± 0.000335609 (W 0.000905343) | 0.066568 ± 0.000112398 (W 0.000146014) | 0.051068 ± 0.000365559 (W 0.000218733) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.115497 ± 0.000536215 (W 0.00122054) | 0.103687 ± 0.00101845 (W 0.00126518) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.140705 ± 0.000432366 (W 0.00098143) | 0.138066 ± 0.000928192 (W 0.000727516) | 0.194073 ± 0.00223336 (W 0.00238337) | · | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.231651 ± 0.00205057 (W 0.00192639) | 0.219683 ± 0.000817613 (W 0.00153289) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.815614 ± 0.00164926 (W 0.0019405) | 0.894882 ± 0.00364436 (W 0.00203623) | 1.94862 ± 0.00409333 (W 0.00774751) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 1.20647 ± 0.00558035 (W 0.00312845) | 1.2765 ± 0.0141994 (W 0.00313119) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 5.19223 ± 0.0274589 (W 0.0030407) | 5.47445 ± 0.00448346 (W 0.00317094) | 9.90978 ± 0.0471517 (W 0.0182522) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 6.62448 ± 0.0331922 (W 0.00336758) | 7.03032 ± 0.0294467 (W 0.00939058) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.387848 ± 0.00110375 (W 0.00278133) | 0.428917 ± 0.00136971 (W 0.00190166) | 0.392648 ± 0.00363946 (W 0.00171872) | 🔵 colmat 1.11× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.407177 ± 0.000967695 (W 0.00311454) | 0.449705 ± 0.00111643 (W 0.000949099) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4083 ± 0.0456903 (W 0.00956424) | 16.1988 ± 0.0160941 (W 0.0226135) | 17.9815 ± 0.0755384 (W 0.0285513) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.7599 ± 0.0447274 (W 0.0194637) | 16.5507 ± 0.0382111 (W 0.00777142) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.8223 ± 0.106887 (W 0.0280825) | 17.93 ± 0.0416656 (W 0.0180205) | 34.8815 ± 0.0340533 (W 0.0464282) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.2636 ± 0.0762449 (W 0.019085) | 17.0159 ± 0.0569388 (W 0.0164271) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.451186 ± 0.00163388 (W 0.00178315) | 0.440786 ± 0.00390691 (W 0.00176489) | 0.337569 ± 0.00356417 (W 0.0030723) | · | 🔴 colmat 1.34× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.466385 ± 0.000571168 (W 0.00173474) | 0.462405 ± 0.000771514 (W 0.00117444) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010409 ± 0.0001205 (W 4.02032e-05) | 0.00928 ± 0.00166943 (W 4.75626e-05) | 0.109947 ± 0.00105395 (W 0.00118379) | · | 🔵 colmat 10.56× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01163 ± 0.000104882 (W 0.000101795) | 0.0104 ± 0.000145717 (W 5.16943e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.058428 ± 9.84886e-05 (W 0.000121232) | 0.055718 ± 8.31084e-05 (W 0.000309771) | 1.82402 ± 0.00901269 (W 0.00525648) | · | 🔵 colmat 31.22× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.061838 ± 0.000161658 (W 0.000231409) | 0.059318 ± 0.00038223 (W 0.000181328) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.174114 ± 0.000202567 (W 0.00076312) | 0.173845 ± 8.12835e-05 (W 0.00079428) | 6.2655 ± 0.00981103 (W 0.00686021) | · | 🔵 colmat 35.99× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.215033 ± 0.000275923 (W 0.00142424) | 0.206174 ± 0.00115582 (W 0.00112991) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.421645 ± 0.0193526 (W 0.000938804) | 0.516763 ± 0.026909 (W 0.00656769) | 14.9047 ± 0.0415861 (W 0.0181702) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 35.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.471755 ± 0.00341504 (W 0.00177648) | 0.561882 ± 0.00510143 (W 0.00258391) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 2.9272 ± 0.0140607 (W 0.0105815) | 3.91697 ± 0.0288636 (W 0.00517098) | 118.103 ± 0.414152 (W 0.0373814) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 40.35× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.19931 ± 0.0245848 (W 0.0110899) | 4.21258 ± 0.0414391 (W 0.0166589) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 24.1262 ± 0.0441663 (W 0.0127163) | 28.5738 ± 0.131668 (W 0.028173) | 976.22 ± 6.44266 (W 1.12858) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 40.46× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 23.6322 ± 0.188232 (W 0.0572572) | 28.1077 ± 0.0582093 (W 0.0439263) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.08937 ± 0.00396813 (W 0.00157527) | 1.13243 ± 0.00279807 (W 0.00222694) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.07035 ± 0.00462372 (W 0.00146589) | 1.11834 ± 0.00112523 (W 0.00214078) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 67.1598 ± 0.109118 (W 0.106874) | 69.3828 ± 0.287908 (W 0.1051) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 63.3467 ± 0.0767575 (W 0.0452271) | 64.4779 ± 0.20839 (W 0.0800844) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 79.6075 ± 0.555024 (W 0.322246) | 97.9947 ± 1.26797 (W 0.139994) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 73.0333 ± 1.02075 (W 0.347679) | 89.9689 ± 0.205377 (W 0.208328) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.32932 ± 0.0426821 (W 0.00225266) | 1.5374 ± 0.0125507 (W 0.00471154) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.27928 ± 0.021056 (W 0.00130483) | 1.47807 ± 0.0157196 (W 0.00448076) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00291 ± 4.72582e-05 (W 1.31225e-05) | 0.003 ± 0 (W 1.43248e-05) | 0.026699 ± 0.0001253 (W 9.93982e-05) | · | 🔵 colmat 9.17× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0035 ± 5.19615e-05 (W 2.52626e-05) | 0.00352 ± 2e-05 (W 2.18906e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01471 ± 0.000200176 (W 4.3581e-05) | 0.018479 ± 6.51178e-05 (W 3.26696e-05) | 0.050388 ± 0.00011739 (W 0.000107491) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.016849 ± 0.000246334 (W 8.11006e-05) | 0.020049 ± 3.56417e-05 (W 4.22646e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038869 ± 0.000211975 (W 0.000898613) | 0.043919 ± 0.000400949 (W 5.2899e-05) | 0.086328 ± 0.00090265 (W 0.000214915) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043278 ± 0.000125898 (W 8.69902e-05) | 0.047028 ± 0.000408938 (W 4.78466e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077297 ± 0.000420536 (W 6.57138e-05) | 0.089247 ± 0.000325781 (W 0.00013069) | 0.136136 ± 0.000352175 (W 0.00111575) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.084578 ± 0.000321352 (W 0.000264102) | 0.092638 ± 0.000557728 (W 0.000791568) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.457986 ± 0.00176266 (W 0.00167221) | 0.519684 ± 0.00167766 (W 0.00166185) | 0.560091 ± 0.00101465 (W 0.00160545) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.478584 ± 0.0013608 (W 0.00137835) | 0.530753 ± 0.00534376 (W 0.00157566) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.8915 ± 0.00479163 (W 0.00652116) | 3.02202 ± 0.0110139 (W 0.00174257) | 2.86892 ± 0.00558204 (W 0.00144826) | · | · |  |
| `cholesky/n512/b1 [api-inclusive]` | 3.11185 ± 0.0643095 (W 0.0183088) | 3.06792 ± 0.015491 (W 0.00262882) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00089 ± 0 (W 2.48998e-05) | 0.00084 ± 1e-05 (W 1.34164e-05) | 0.00078 ± 0 (W 2.88097e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00225 ± 5.7735e-06 (W 2.16795e-05) | 0.00224 ± 4.58258e-05 (W 1.67332e-05) | 0.00165 ± 1.52753e-05 (W 1.22474e-05) | · | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00384 ± 1e-05 (W 3.18151e-05) | 0.00372 ± 2.64575e-05 (W 3.94487e-05) | 0.002779 ± 2.09841e-05 (W 2.3435e-05) | · | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00564 ± 5.7735e-07 (W 2.68179e-05) | 0.00505 ± 3.17857e-05 (W 3.50457e-05) | 0.00417 ± 1.1547e-05 (W 2.24989e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01765 ± 8.88819e-05 (W 8.72771e-05) | 0.0167 ± 0.000117189 (W 8.52661e-05) | 0.01277 ± 0.000105532 (W 8.05314e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.38× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.060488 ± 0.00101928 (W 0.00117502) | 0.058378 ± 0.000176163 (W 0.000191911) | 0.044909 ± 0.00118248 (W 0.000163206) | · | 🔴 colmat 1.35× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00904 ± 2.02567e-05 (W 2.86566e-05) | 0.0071 ± 0.000175072 (W 4.89816e-05) | 0.00503 ± 5.50757e-05 (W 2.60806e-05) | 🔴 colmat 1.27× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.010489 ± 4.04145e-05 (W 6.52097e-05) | 0.00825 ± 5.50757e-05 (W 3.54302e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032389 ± 0.000249867 (W 0.000156225) | 0.028109 ± 0.000733892 (W 0.000110906) | 0.021429 ± 8.66025e-05 (W 4.92575e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.51× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.036479 ± 0.000531539 (W 0.000257138) | 0.030679 ± 6.50641e-05 (W 6.59545e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.076118 ± 0.000410163 (W 0.000214057) | 0.068498 ± 0.00203866 (W 0.00130022) | 0.050619 ± 0.000640115 (W 0.000112975) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.50× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.120666 ± 0.000280951 (W 0.001727) | 0.104857 ± 0.000723623 (W 0.00151627) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.149075 ± 0.000194679 (W 0.00141178) | 0.133716 ± 0.0012666 (W 0.00073166) | 0.131605 ± 0.00139279 (W 0.000987268) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.238412 ± 0.00267089 (W 0.00228503) | 0.216763 ± 0.0022645 (W 0.00115084) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.830172 ± 0.00200602 (W 0.0016247) | 0.853171 ± 0.00764041 (W 0.0067916) | 1.04468 ± 0.00291928 (W 0.00540136) | · | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.888652 ± 0.00340584 (W 0.00361269) | 1.24176 ± 0.00816442 (W 0.00298046) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 5.18915 ± 0.0118836 (W 0.00379943) | 5.17354 ± 0.0626553 (W 0.00187741) | 6.17957 ± 0.0112297 (W 0.0123103) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 5.53894 ± 0.0195888 (W 0.0442251) | 6.98766 ± 0.108044 (W 0.00839924) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00994 ± 7.23418e-05 (W 6.86462e-05) | 0.02232 ± 0.000177596 (W 7.37102e-05) | 0.01264 ± 8.02081e-05 (W 4.68754e-05) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052568 ± 0.000801083 (W 0.000835348) | 0.095707 ± 6.1101e-05 (W 0.000898193) | 0.061138 ± 0.00100082 (W 0.000136125) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.150915 ± 0.000928503 (W 0.00083101) | 0.218123 ± 0.000155242 (W 0.00112709) | 0.170874 ± 0.000620108 (W 0.00126026) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.337669 ± 0.00423069 (W 0.000910698) | 0.393177 ± 0.000520587 (W 0.00123243) | 0.373737 ± 0.00434032 (W 0.000932831) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 1.94903 ± 0.0167941 (W 0.00212624) | 2.02936 ± 0.00930393 (W 0.00144732) | 2.43922 ± 0.0258655 (W 0.00299543) | · | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 11.2555 ± 0.0511355 (W 0.00561035) | 11.5544 ± 0.0280626 (W 0.00563552) | 14.8306 ± 0.0407545 (W 0.0258999) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.91713 ± 0.00502455 (W 0.00131267) | 1.09313 ± 0.00332511 (W 0.00119932) | 0.843202 ± 0.00229719 (W 0.00452101) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 33.0027 ± 0.0712477 (W 0.0457019) | 34.975 ± 0.0367031 (W 0.027533) | 49.4446 ± 0.636706 (W 0.228169) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 34.6685 ± 0.0720411 (W 0.034862) | 35.226 ± 0.056373 (W 0.0324706) | 66.3191 ± 0.457466 (W 0.112056) | · | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 1.00137 ± 0.000853364 (W 0.00139647) | 1.01996 ± 0.00626199 (W 0.000879232) | 1.23286 ± 0.0089954 (W 0.00269688) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.020969 ± 9.29157e-05 (W 3.65144e-05) | 0.043078 ± 0.000140607 (W 0.000255901) | 0.023979 ± 1e-05 (W 8.95779e-05) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023199 ± 2.36714e-05 (W 5.59303e-05) | 0.045128 ± 7.84241e-05 (W 0.000251011) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.121086 ± 0.000294738 (W 0.000178169) | 0.171414 ± 0.000614798 (W 0.000957161) | 0.198863 ± 0.000863348 (W 0.000796026) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.140636 ± 0.000218953 (W 0.00152773) | 0.190174 ± 0.000657368 (W 0.0014529) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.30542 ± 0.00254643 (W 0.00101766) | 0.381758 ± 0.000919946 (W 0.00210852) | 0.448996 ± 0.00512959 (W 0.00139211) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.373688 ± 0.00401778 (W 0.00180561) | 0.447736 ± 0.000770582 (W 0.00276721) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.676158 ± 0.0116674 (W 0.00150449) | 0.740407 ± 0.00178271 (W 0.00109205) | 1.03487 ± 0.00260776 (W 0.00249766) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.792412 ± 0.00653262 (W 0.00203407) | 0.859472 ± 0.00532787 (W 0.0019708) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 4.11003 ± 0.0129769 (W 0.00171105) | 4.23897 ± 0.0283808 (W 0.00500776) | 6.68608 ± 0.0440992 (W 0.00629044) | · | 🔵 colmat 1.63× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 4.69892 ± 0.0161741 (W 0.00926598) | 4.85553 ± 0.022082 (W 0.00556309) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 25.9486 ± 0.0668114 (W 0.0129599) | 26.5037 ± 0.0504047 (W 0.0277717) | 39.5414 ± 0.220374 (W 0.0349475) | · | 🔵 colmat 1.52× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 28.0133 ± 0.150895 (W 0.0192754) | 28.7228 ± 0.145928 (W 0.0285508) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.77652 ± 0.00530859 (W 0.00349715) | 1.93569 ± 0.00952134 (W 0.00199762) | 2.28303 ± 0.0518161 (W 0.0117988) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.15823 ± 0.0150079 (W 0.00445361) | 2.34983 ± 0.0127957 (W 0.00385265) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 85.593 ± 0.123981 (W 0.0771595) | 85.1191 ± 0.442049 (W 0.17025) | 115.712 ± 2.79822 (W 1.00099) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 92.2275 ± 0.00819164 (W 0.115263) | 92.7271 ± 0.273818 (W 0.1265) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 37.1096 ± 0.186275 (W 0.0504913) | 37.6886 ± 0.255287 (W 0.0384542) | 71.1265 ± 0.849233 (W 0.0845905) | · | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 36.9469 ± 0.0742534 (W 0.0345676) | 37.442 ± 0.105711 (W 0.042053) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.0611 ± 0.00472948 (W 0.000694694) | 1.08014 ± 0.00181988 (W 0.00171621) | 1.39913 ± 0.0173248 (W 0.00144136) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 1.07631 ± 0.0029383 (W 0.00333778) | 1.09127 ± 0.00137919 (W 0.00252129) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050059 ± 9.20887e-05 (W 6.77886e-05) | 0.104916 ± 0.000484424 (W 0.000751958) | 0.063118 ± 0.000143643 (W 5.93296e-05) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050208 ± 0.00011537 (W 7.55798e-05) | 0.105527 ± 0.000237557 (W 0.000120434) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.204763 ± 0.000710521 (W 0.000894588) | 0.411076 ± 0.0012238 (W 0.00097491) | 0.226713 ± 0.000344035 (W 0.000680032) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.204973 ± 0.000920174 (W 0.000952868) | 0.412586 ± 0.0011018 (W 0.001996) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.531013 ± 0.00223025 (W 0.00109311) | 0.972449 ± 0.0022045 (W 0.00167118) | 0.551213 ± 0.00139748 (W 0.00134787) | 🔵 colmat 1.83× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.532163 ± 0.000841804 (W 0.00117133) | 0.973468 ± 0.00114269 (W 0.00135531) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.08814 ± 0.00207019 (W 0.00129668) | 2.26247 ± 0.00424506 (W 0.0019943) | 1.12842 ± 0.0120748 (W 0.00119276) | 🔵 colmat 2.08× faster than `faer` | · |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.08879 ± 0.00361678 (W 0.000613196) | 2.26895 ± 0.00392802 (W 0.00292743) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 6.02033 ± 0.000511454 (W 0.00405395) | 12.2678 ± 0.0685675 (W 0.0138914) | 8.58529 ± 0.0471034 (W 0.0252271) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 6.02435 ± 0.0247954 (W 0.00383392) | 12.2419 ± 0.0696209 (W 0.0207619) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 39.2193 ± 0.0410984 (W 0.0320142) | 71.6977 ± 0.228756 (W 0.319512) | 51.6247 ± 0.245004 (W 0.0378246) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 39.1939 ± 0.0398723 (W 0.0278036) | 71.5438 ± 0.0809401 (W 0.0552599) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.18826 ± 0.00559322 (W 0.00118232) | 1.56429 ± 0.0150578 (W 0.00225858) | 1.15344 ± 0.0110632 (W 0.00502808) | 🔵 colmat 1.32× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.19114 ± 0.00796243 (W 0.00185646) | 1.56829 ± 0.0134469 (W 0.00278181) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 40.075 ± 0.0716852 (W 0.0414725) | 47.6215 ± 0.0489307 (W 0.0491369) | 59.8384 ± 1.54821 (W 0.68018) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 40.2027 ± 0.0588659 (W 0.0566839) | 47.9896 ± 0.388589 (W 0.070432) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 48.8031 ± 0.0393702 (W 0.0213568) | 56.7321 ± 2.68751 (W 0.0904302) | 135.877 ± 0.214425 (W 0.101368) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 48.8898 ± 0.187267 (W 0.0597249) | 56.7256 ± 0.13065 (W 0.136047) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.28767 ± 0.0187585 (W 0.0023395) | 1.63868 ± 0.0134637 (W 0.00288733) | 2.35928 ± 0.0201652 (W 0.00294259) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.27074 ± 0.00808774 (W 0.00229848) | 1.63747 ± 0.0157813 (W 0.00151685) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124456 ± 0.000704012 (W 0.0008287) | 0.153425 ± 0.000589435 (W 0.000900228) | 0.138556 ± 0.00030514 (W 0.00101693) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.124666 ± 0.000214554 (W 0.000932802) | 0.153745 ± 0.00056765 (W 0.000402927) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.535993 ± 0.000822904 (W 0.00104514) | 0.788155 ± 0.00217871 (W 0.000961512) | 0.550513 ± 0.00077991 (W 0.00126735) | 🔵 colmat 1.47× faster than `faer` | · |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.538923 ± 0.000214469 (W 0.00138656) | 0.787975 ± 0.00127589 (W 0.00111348) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 1.25569 ± 0.000902367 (W 0.00134475) | 1.88411 ± 0.000920911 (W 0.00129117) | 1.46285 ± 0.00911275 (W 0.00218985) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 1.25917 ± 0.00286469 (W 0.00240321) | 1.88585 ± 0.00919674 (W 0.00531612) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 2.46317 ± 0.00159127 (W 0.00714274) | 3.36696 ± 0.0051707 (W 0.00236502) | 2.9511 ± 0.017223 (W 0.00586446) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 2.46573 ± 0.0019734 (W 0.00191695) | 3.37106 ± 0.00274114 (W 0.00381168) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 14.3342 ± 0.0419609 (W 0.00913217) | 18.6704 ± 0.102532 (W 0.013682) | 18.5288 ± 0.422463 (W 0.0279316) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 14.3604 ± 0.0139316 (W 0.0123312) | 18.8192 ± 0.170792 (W 0.0104463) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 92.5122 ± 0.0719276 (W 0.13431) | 110.832 ± 0.173147 (W 0.363693) | 114.499 ± 0.255203 (W 0.125447) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 92.5095 ± 0.208323 (W 0.0949072) | 111.069 ± 0.179581 (W 0.103639) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.32494 ± 0.0046834 (W 0.0018144) | 2.79341 ± 0.0149312 (W 0.00299226) | 2.77417 ± 0.0158017 (W 0.00638793) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.32687 ± 0.00102727 (W 0.0036723) | 2.80733 ± 0.0100416 (W 0.00216714) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 99.5831 ± 0.313664 (W 0.0584292) | 103.235 ± 0.10072 (W 0.0672927) | 139.899 ± 1.78056 (W 0.325225) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 100.519 ± 0.187523 (W 0.10994) | 103.55 ± 0.0984732 (W 0.0554762) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 109.099 ± 2.51417 (W 2.56105) | 112.491 ± 0.346697 (W 0.124302) | 295.397 ± 2.60674 (W 1.99927) | · | 🔵 colmat 2.71× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 108.503 ± 0.267678 (W 0.0766623) | 112.683 ± 0.367285 (W 0.0635814) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.42118 ± 0.00551287 (W 0.00230542) | 2.88129 ± 0.010516 (W 0.00216033) | 5.2761 ± 0.0486632 (W 0.00726804) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.43277 ± 0.0149365 (W 0.00259607) | 2.89655 ± 0.00871958 (W 0.00570224) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.065457 ± 0.000125048 (W 0.000143737) | 0.093617 ± 0.000208167 (W 0.000671364) | 0.098037 ± 0.000340637 (W 0.000737007) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.065928 ± 0.000161658 (W 0.00011811) | 0.093877 ± 0.000219819 (W 0.000185834) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.253001 ± 0.000192303 (W 0.000904684) | 0.408206 ± 0.000525005 (W 0.00114862) | 0.416307 ± 0.00246402 (W 0.00108983) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.253592 ± 0.000332315 (W 0.00120714) | 0.423196 ± 0.000626977 (W 0.00210486) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.565052 ± 0.000365559 (W 0.00138315) | 0.991028 ± 0.00189034 (W 0.000631189) | 1.01401 ± 0.0031359 (W 0.000626602) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.565892 ± 0.00235903 (W 0.0012116) | 0.991328 ± 0.00150096 (W 0.000344442) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 1.10916 ± 0.0027344 (W 0.000948314) | 1.97774 ± 0.00342764 (W 0.00105695) | 1.97627 ± 0.002229 (W 0.00271021) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.10847 ± 0.00137686 (W 0.00112466) | 1.98033 ± 0.00167426 (W 0.00066078) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 6.56931 ± 0.0363494 (W 0.00404018) | 9.73334 ± 0.0199203 (W 0.00400177) | 11.3371 ± 0.099761 (W 0.0146713) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 6.56583 ± 0.0304167 (W 0.0018609) | 9.72397 ± 0.00769778 (W 0.00381789) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 43.979 ± 0.0500854 (W 0.0334334) | 55.6905 ± 0.0782244 (W 0.0431402) | 74.4963 ± 0.393794 (W 0.211828) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 44.1236 ± 0.082543 (W 0.0289623) | 55.9217 ± 0.170097 (W 0.0309926) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.405347 ± 0.00083189 (W 0.000814341) | - | 1.10074 ± 0.0096869 (W 0.00116376) | - | 🔵 colmat 2.72× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19489 ± 0.00178978 (W 0.00679927) | - | 5.8499 ± 0.00671665 (W 0.00490695) | - | 🔵 colmat 2.67× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.70411 ± 0.0157526 (W 0.00455859) | - | 10.9128 ± 0.0366042 (W 0.00482497) | - | 🔵 colmat 1.91× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1494 ± 0.0496967 (W 0.00384099) | - | 20.2889 ± 0.121601 (W 0.0128739) | - | 🔵 colmat 2.00× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 56.6264 ± 0.175776 (W 0.0894162) | - | 83.3023 ± 0.297251 (W 0.125597) | - | 🔵 colmat 1.47× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 277.672 ± 1.72286 (W 1.00631) | - | 486.114 ± 1.67585 (W 0.541391) | - | 🔵 colmat 1.75× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01277 ± 6.50641e-05 (W 6.79213e-05) | 0.0136 ± 0.000119081 (W 6.53399e-05) | 0.022749 ± 0.000210239 (W 3.76869e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.01111 ± 5.95007e-05 (W 2.3776e-05) | 0.013679 ± 4.59021e-05 (W 5.22034e-05) | 0.01123 ± 6.61085e-05 (W 2.95686e-05) | 🔵 colmat 1.23× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.065088 ± 0.000470567 (W 7.62889e-05) | 0.069288 ± 0.000207445 (W 0.000857815) | 0.091877 ± 0.000807857 (W 0.000842746) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.065208 ± 0.000288271 (W 0.000737408) | 0.069438 ± 0.000114936 (W 0.000126448) | 0.138505 ± 0.000657807 (W 0.000559858) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.185664 ± 0.00153871 (W 0.000988249) | 0.193033 ± 0.000451863 (W 0.00130496) | 0.193874 ± 0.000950807 (W 0.00101236) | · | · |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.184564 ± 0.000268514 (W 0.000870041) | 0.193504 ± 0.000372872 (W 0.00129992) | 0.272172 ± 0.00156923 (W 0.000943274) | · | 🔵 colmat 1.47× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.427246 ± 0.00203693 (W 0.000698293) | 0.417797 ± 0.000376125 (W 0.00171522) | 0.569262 ± 0.00221579 (W 0.00308089) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.426726 ± 0.00236937 (W 0.00128019) | 0.418617 ± 0.00200228 (W 0.00105997) | 0.678278 ± 0.00438311 (W 0.00267429) | · | 🔵 colmat 1.59× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 2.89036 ± 0.00683019 (W 0.00266025) | 2.8875 ± 0.00423626 (W 0.0022417) | 4.18548 ± 0.0334039 (W 0.00334145) | · | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 2.88631 ± 0.00482385 (W 0.00148483) | 2.88303 ± 0.00672238 (W 0.00158013) | 4.28137 ± 0.011684 (W 0.00396276) | · | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 20.396 ± 0.0434458 (W 0.0158391) | 20.3344 ± 0.0429079 (W 0.0195789) | 25.7218 ± 0.200835 (W 0.015095) | · | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 20.3801 ± 0.0338005 (W 0.0144901) | 20.3275 ± 0.0526979 (W 0.0238716) | 24.3783 ± 0.211956 (W 0.0150503) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.810693 ± 0.0136212 (W 0.00119668) | 0.817253 ± 0.0175418 (W 0.000652292) | 1.04996 ± 0.00786008 (W 0.00170956) | · | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.812923 ± 0.0149134 (W 0.000959192) | 0.816585 ± 0.0152078 (W 0.00118775) | 1.35003 ± 0.00492687 (W 0.00230311) | · | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 48.727 ± 0.00356093 (W 0.0452722) | 48.7077 ± 0.106984 (W 0.0470314) | 52.7718 ± 0.34942 (W 0.0428251) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 48.787 ± 0.0409296 (W 0.0366979) | 48.7879 ± 0.126637 (W 0.0348302) | 66.4023 ± 0.286867 (W 0.0183308) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.004139 ± 3.80832e-05 (W 3.3752e-05) | 0.00511 ± 5.7735e-06 (W 2.49239e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005499 ± 7.20902e-05 (W 8.2772e-05) | 0.00454 ± 2.88675e-05 (W 5.36582e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.012819 ± 3.01164e-05 (W 4.8696e-05) | 0.021149 ± 7.54983e-05 (W 0.00011647) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017199 ± 8.69502e-05 (W 0.000619502) | 0.014449 ± 5.03322e-05 (W 0.000103379) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026919 ± 5.2915e-05 (W 9.20771e-05) | 0.049558 ± 0.000106491 (W 0.000205595) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036699 ± 0.000131149 (W 0.000435752) | 0.030749 ± 0.000201098 (W 0.000131034) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.045699 ± 0.000671134 (W 0.000234707) | 0.094447 ± 0.000413078 (W 0.000863817) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.063178 ± 0.000211266 (W 0.000292252) | 0.055829 ± 0.000355317 (W 0.000193637) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.191594 ± 0.000410041 (W 0.000697402) | 0.945139 ± 0.00444728 (W 0.00494338) | - | 🔵 colmat 4.93× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.346018 ± 0.0011173 (W 0.00170115) | 0.361708 ± 0.000775261 (W 0.000842945) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.978779 ± 0.00701254 (W 0.000793517) | 6.95274 ± 0.0262769 (W 0.00853452) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.75769 ± 0.00475791 (W 0.00371443) | 2.34316 ± 0.0209518 (W 0.00333647) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.188213 ± 0.000422596 (W 0.00114595) | 0.504045 ± 0.00532145 (W 0.00252446) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.156904 ± 0.000543017 (W 0.00114013) | 0.188113 ± 0.00295604 (W 0.00477326) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.75431 ± 0.0211091 (W 0.00426902) | 17.0797 ± 0.0427618 (W 0.0228456) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.98077 ± 0.0282119 (W 0.0167467) | 5.83263 ± 0.00675511 (W 0.00815115) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.93847 ± 0.00463322 (W 0.00186843) | 42.6418 ± 0.0736946 (W 0.0283256) | - | 🔵 colmat 14.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 5.97076 ± 0.0338702 (W 0.0490382) | 8.72027 ± 0.108718 (W 0.00964236) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.107586 ± 0.000591805 (W 0.000938469) | 2.06342 ± 0.00965314 (W 0.0117546) | - | 🔵 colmat 19.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.230133 ± 0.000763309 (W 0.00108855) | 0.290051 ± 0.00204756 (W 0.000971669) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.0069 ± 3.27159e-05 (W 1.7672e-05) | 0.00569 ± 7.45676e-05 (W 1.52381e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00829 ± 4.72582e-05 (W 5.06281e-05) | 0.00663 ± 8.32666e-05 (W 5.55536e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025729 ± 0.000279344 (W 3.2668e-05) | 0.02298 ± 0.000692917 (W 3.57519e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030259 ± 0.000118462 (W 3.89872e-05) | 0.025509 ± 0.000609945 (W 4.76676e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061548 ± 0.00199174 (W 0.000849512) | 0.057168 ± 0.00059925 (W 0.000878578) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071008 ± 0.000657865 (W 0.000857197) | 0.061068 ± 0.000515881 (W 8.08084e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134575 ± 0.000166304 (W 0.00065633) | 0.128306 ± 0.00049 (W 0.00101505) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.150315 ± 0.000884777 (W 0.00131917) | 0.133315 ± 0.00172162 (W 0.00014947) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.873422 ± 0.098475 (W 0.000754268) | 0.873531 ± 0.00871874 (W 0.00604356) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.882362 ± 0.00751031 (W 0.00116121) | 0.916661 ± 0.00437377 (W 0.00393628) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.47055 ± 0.0225596 (W 0.00706379) | 8.79826 ± 0.0541361 (W 0.0111886) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.52626 ± 0.065619 (W 0.0157533) | 8.8329 ± 0.107985 (W 0.0277204) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.398167 ± 0.00406541 (W 0.0015873) | 0.614271 ± 0.0225437 (W 0.00279195) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.319959 ± 0.0018505 (W 0.000933349) | 0.337389 ± 0.00233167 (W 0.00470539) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 16.359 ± 0.180122 (W 0.232222) | 31.1306 ± 0.08251 (W 0.152144) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.8717 ± 0.145808 (W 0.233863) | 17.6689 ± 0.0432054 (W 0.111726) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 14.6535 ± 0.0823226 (W 0.0203816) | 16.0233 ± 0.0195621 (W 0.0116756) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.5425 ± 0.315437 (W 0.510263) | 30.9951 ± 1.65674 (W 0.486672) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.241712 ± 0.0006755 (W 0.00122798) | 0.3055 ± 0.0103238 (W 0.00182422) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.6361 ± 0.00950712 (W 0.00102974) | 0.692078 ± 0.00175174 (W 0.00314389) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00234 ± 9.92321e-05 (W 2.28035e-05) | 0.00269 ± 0.000749022 (W 1.34164e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 0.000122882 (W 2.30217e-05) | 0.00179 ± 2e-05 (W 2.81105e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01003 ± 0.00108036 (W 2.89344e-05) | 0.01932 ± 0.000216288 (W 3.96522e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00759 ± 0.000543538 (W 2.61381e-05) | 0.006819 ± 8.10987e-05 (W 0.00076009) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01778 ± 0.000618126 (W 0.000174898) | 0.099377 ± 6.69104e-05 (W 0.000723302) | - | 🔵 colmat 5.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01421 ± 0.00063327 (W 5.06685e-05) | 0.013 ± 9.68005e-05 (W 6.60856e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030499 ± 0.000950596 (W 6.42651e-05) | 0.176534 ± 0.000124741 (W 0.000786642) | - | 🔵 colmat 5.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.025299 ± 0.0010655 (W 7.31594e-05) | 0.023629 ± 2.13776e-05 (W 6.97868e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.119617 ± 0.0020366 (W 0.000146957) | 0.409246 ± 0.000494521 (W 0.00111362) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.127466 ± 0.00214537 (W 0.00170223) | 0.124726 ± 0.000448367 (W 0.00157117) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.717038 ± 0.00678391 (W 0.00178703) | 1.21663 ± 0.00271926 (W 0.00357024) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.63088 ± 0.00950103 (W 0.00173071) | 0.815362 ± 0.00945294 (W 0.00319018) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 1.1547e-05 (W 1.51658e-05) | 0.00046 ± 5.7735e-06 (W 1.14018e-05) | 0.00058 ± 0 (W 2.16795e-05) | 🔴 colmat 1.15× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00108 ± 5.7735e-06 (W 1.67332e-05) | 0.000989 ± 5.50757e-06 (W 1.22556e-05) | 0.00108 ± 5.19615e-06 (W 2.51635e-05) | 🔴 colmat 1.09× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00178 ± 1.67432e-05 (W 1.22556e-05) | 0.00166 ± 5.7735e-06 (W 1.14018e-05) | 0.00162 ± 1.1547e-05 (W 2.16795e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00245 ± 2.08167e-05 (W 2.16795e-05) | 0.0023 ± 1.1547e-05 (W 2.38747e-05) | 0.00218 ± 0 (W 2.34521e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00633 ± 4.3589e-05 (W 3.51881e-05) | 0.005929 ± 9.50438e-06 (W 4.16197e-05) | 0.00464 ± 1.52753e-05 (W 2.1822e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.016949 ± 0.000123923 (W 5.90618e-05) | 0.0162 ± 5.50757e-06 (W 9.48594e-05) | 0.011559 ± 0.000130679 (W 6.82298e-05) | · | 🔴 colmat 1.47× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00478 ± 1.73205e-05 (W 3.04959e-05) | 0.00557 ± 1.52753e-05 (W 1.84445e-05) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00643 ± 1.47309e-05 (W 5.19538e-05) | 0.005299 ± 3.23574e-05 (W 7.85493e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01273 ± 3.05014e-05 (W 4.15367e-05) | 0.02185 ± 0.000210017 (W 4.70234e-05) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018409 ± 0.000247219 (W 9.28025e-05) | 0.01517 ± 6.05007e-05 (W 6.07067e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.024809 ± 0.000246395 (W 8.7967e-05) | 0.049298 ± 0.000245011 (W 0.000722655) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.036379 ± 0.000238607 (W 0.000138709) | 0.030399 ± 0.000138564 (W 5.39092e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040549 ± 0.0001138 (W 0.000956312) | 0.091377 ± 0.000302379 (W 0.000968685) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063568 ± 0.000474377 (W 0.000243249) | 0.055708 ± 0.000565597 (W 0.000376942) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.168924 ± 0.000694944 (W 0.000830614) | 0.512634 ± 0.00817926 (W 0.00699248) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.264572 ± 0.000336031 (W 0.0010135) | 0.355629 ± 0.00348005 (W 0.00294572) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.881653 ± 0.00344156 (W 0.00112046) | 5.12619 ± 0.037401 (W 0.007482) | - | 🔵 colmat 5.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.3691 ± 0.00756694 (W 0.0038894) | 2.33359 ± 0.0204219 (W 0.00605997) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01228 ± 0.000240389 (W 0.00011297) | 0.01655 ± 5.50757e-06 (W 5.65181e-05) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.041359 ± 0.000216564 (W 7.89892e-05) | 0.079717 ± 9.60902e-05 (W 0.000778879) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.075337 ± 0.000436097 (W 0.000123715) | 0.167174 ± 0.000350709 (W 0.000726658) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.120815 ± 0.000496233 (W 0.000971823) | 0.291411 ± 0.00113293 (W 0.000863187) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.641439 ± 0.00103577 (W 0.00183278) | 1.09714 ± 0.00465273 (W 0.00439398) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.83818 ± 0.0120659 (W 0.00345917) | 6.65711 ± 0.0675415 (W 0.00549148) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.414156 ± 0.000867552 (W 0.00262025) | 0.982099 ± 0.00197839 (W 0.00102573) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.82371 ± 0.069342 (W 0.0754051) | 31.297 ± 0.0443294 (W 0.0415762) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.17527 ± 0.18465 (W 0.0181965) | 9.22775 ± 0.103574 (W 0.0293718) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.511084 ± 0.00203518 (W 0.00509076) | 0.519703 ± 0.00142622 (W 0.00353271) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.018919 ± 0.000189869 (W 9.59542e-05) | 0.022779 ± 7.75263e-05 (W 6.83754e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01373 ± 0.000231877 (W 0.000136643) | 0.019219 ± 0.00011415 (W 0.000113808) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.060828 ± 6.65833e-05 (W 8.96103e-05) | 0.101207 ± 6.35085e-06 (W 0.00016855) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.045869 ± 9.83209e-05 (W 0.000791616) | 0.069018 ± 9.60902e-05 (W 0.000142472) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.123696 ± 0.000689662 (W 0.000604425) | 0.216543 ± 0.000636894 (W 0.000691414) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.110207 ± 0.000118027 (W 0.000905999) | 0.158755 ± 0.000357445 (W 0.000911278) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.220603 ± 0.000780085 (W 0.000826214) | 0.392678 ± 0.00220393 (W 0.0011855) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.224093 ± 0.000840226 (W 0.00170553) | 0.29645 ± 0.0008903 (W 0.00175207) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.992126 ± 0.00201164 (W 0.00132269) | 1.43824 ± 0.00359557 (W 0.00273233) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.05438 ± 0.00140928 (W 0.00596639) | 1.12787 ± 0.00265075 (W 0.00262748) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.35032 ± 0.0573733 (W 0.0176889) | 9.23849 ± 0.0944812 (W 0.011848) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.41866 ± 0.00620875 (W 0.00575321) | 6.37801 ± 0.22923 (W 0.0109978) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.571871 ± 0.00404481 (W 0.00168476) | 1.11018 ± 0.00208873 (W 0.00181396) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.569772 ± 0.0028784 (W 0.00220835) | 0.65227 ± 0.00117854 (W 0.00132551) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 19.6983 ± 0.0774431 (W 0.0755895) | 38.3136 ± 0.0543498 (W 0.0286122) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 19.2363 ± 0.0543834 (W 0.0229663) | 18.5115 ± 0.634319 (W 0.04003) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 9.8164 ± 0.0373964 (W 0.022975) | 9.47857 ± 0.0476225 (W 0.028795) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 9.76788 ± 0.0508639 (W 0.256784) | 12.5747 ± 0.294407 (W 0.0247673) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.527093 ± 0.00103181 (W 0.00412031) | 0.531563 ± 0.00175169 (W 0.00541376) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.376048 ± 0.00367334 (W 0.00176192) | 0.450286 ± 0.0080203 (W 0.00232853) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031209 ± 0.000211266 (W 6.26099e-05) | 0.073328 ± 0.000102144 (W 0.000847776) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.031709 ± 0.000265141 (W 7.85493e-05) | 0.073528 ± 0.000195533 (W 0.000166551) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113017 ± 0.000672533 (W 0.000300299) | 0.265771 ± 0.00133102 (W 0.00134233) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.113277 ± 0.000430593 (W 0.000776662) | 0.265472 ± 0.000704718 (W 0.000761602) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.245832 ± 0.00163862 (W 0.00078515) | 0.588561 ± 0.00070792 (W 0.00159689) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.245872 ± 0.0013949 (W 0.00110507) | 0.59995 ± 0.000681188 (W 0.00109545) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.439696 ± 0.000280416 (W 0.00175738) | 1.13014 ± 0.00175432 (W 0.00206596) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.438766 ± 0.00152103 (W 0.00223686) | 1.12724 ± 0.00299694 (W 0.00112835) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.99364 ± 0.00668118 (W 0.0044801) | 5.1563 ± 0.0116163 (W 0.00787954) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.99598 ± 0.0036892 (W 0.00588894) | 5.16787 ± 0.00873245 (W 0.00458193) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 11.4177 ± 0.0938499 (W 0.0132072) | 27.1135 ± 0.221982 (W 0.0116564) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 11.3054 ± 0.243935 (W 0.00632377) | 27.1256 ± 0.162218 (W 0.025654) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.472595 ± 0.00147612 (W 0.00179871) | 0.707837 ± 0.001147 (W 0.0051212) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.469666 ± 0.000831766 (W 0.00285087) | 0.708758 ± 0.00109786 (W 0.00235914) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.4077 ± 0.0163042 (W 0.0107261) | 15.2431 ± 0.561954 (W 0.0129798) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.4215 ± 0.0195641 (W 0.0154474) | 15.2203 ± 0.565572 (W 0.0186375) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 10.3367 ± 0.0543564 (W 0.00546146) | 13.0703 ± 0.016921 (W 0.00924463) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 10.3314 ± 0.0463042 (W 0.00711354) | 13.0695 ± 0.0139498 (W 0.00708777) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.442296 ± 0.00134647 (W 0.00100693) | 0.682639 ± 0.00061739 (W 0.00138042) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.442196 ± 0.0018272 (W 0.00156674) | 0.682658 ± 0.00090257 (W 0.000980889) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.081437 ± 0.000605706 (W 0.000757268) | 0.090907 ± 0.00531834 (W 0.000769805) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082147 ± 0.000565597 (W 0.00107622) | 0.091757 ± 0.000414677 (W 0.00076094) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.286511 ± 0.000309436 (W 0.000985413) | 0.354778 ± 0.00500722 (W 0.00138761) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.29135 ± 0.0017419 (W 0.00163263) | 0.354459 ± 0.00106013 (W 0.00125842) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.611101 ± 0.00310503 (W 0.0011424) | 1.02655 ± 0.00161728 (W 0.000939985) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.61296 ± 0.00389084 (W 0.000992821) | 1.04618 ± 0.00224523 (W 0.00169756) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.0847 ± 0.00151443 (W 0.00118511) | 1.48611 ± 0.0152003 (W 0.00387699) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08734 ± 0.0104344 (W 0.00112132) | 1.48235 ± 0.00631317 (W 0.00158853) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.34624 ± 0.0102395 (W 0.0069407) | 6.86932 ± 0.0106261 (W 0.00501602) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.35664 ± 0.011258 (W 0.00694765) | 6.88667 ± 0.0109775 (W 0.0106246) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.7904 ± 0.0755034 (W 0.0119009) | 37.3036 ± 0.0300661 (W 0.0299515) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 23.8662 ± 0.106993 (W 0.0132421) | 37.5134 ± 0.214811 (W 0.0453186) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.775545 ± 0.00227849 (W 0.00121794) | 0.930801 ± 0.000212888 (W 0.00144863) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.776626 ± 0.0100552 (W 0.00169122) | 1.03237 ± 0.00355191 (W 0.00895767) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 23.4681 ± 0.0562221 (W 0.0239524) | 23.7676 ± 0.574586 (W 0.0120103) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 23.5931 ± 0.0520787 (W 0.0153409) | 23.8227 ± 0.611112 (W 0.0212867) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.5685 ± 0.0421523 (W 0.0242801) | 22.1987 ± 0.0178486 (W 0.0179138) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.7591 ± 0.0856691 (W 0.0224316) | 22.2277 ± 0.0494273 (W 0.0150445) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.742566 ± 0.00177151 (W 0.00155572) | 0.91976 ± 0.00109713 (W 0.00102012) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.747236 ± 0.00626047 (W 0.00126229) | 1.01563 ± 0.00330896 (W 0.00221158) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047468 ± 0.000677225 (W 0.000548722) | 0.058278 ± 0.000566951 (W 6.65582e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047608 ± 0.000294279 (W 0.000411591) | 0.058578 ± 0.000440273 (W 0.000102236) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141555 ± 0.000472102 (W 0.00038695) | 0.214153 ± 0.000609289 (W 0.000921269) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.141775 ± 0.000479413 (W 0.000583609) | 0.215443 ± 0.000126083 (W 0.000741104) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.308091 ± 0.0014398 (W 0.00122814) | 0.501154 ± 0.000463923 (W 0.00106024) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.3155 ± 0.00326779 (W 0.00261733) | 0.503843 ± 0.000998239 (W 0.00123314) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.518044 ± 0.000532009 (W 0.00192643) | 0.998729 ± 0.00159978 (W 0.00100758) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.518373 ± 0.000644435 (W 0.0010121) | 0.999888 ± 0.00040764 (W 0.000787422) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.07449 ± 0.0159801 (W 0.0033652) | 3.64582 ± 0.0164008 (W 0.00278298) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.06933 ± 0.012444 (W 0.00358662) | 3.65382 ± 0.00199423 (W 0.0114225) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.4112 ± 0.0414853 (W 0.010718) | 16.4035 ± 0.0642609 (W 0.0108308) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.2739 ± 0.0545126 (W 0.014487) | 16.4529 ± 0.0888231 (W 0.00941078) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00411 ± 3.21455e-05 (W 6.04152e-05) | 0.003869 ± 2.5632e-05 (W 2.84306e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00417 ± 3.05014e-05 (W 5.09902e-05) | 0.0039 ± 2.0502e-05 (W 1.07796e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01482 ± 0.000155725 (W 0.000110301) | 0.01409 ± 4e-05 (W 3.57673e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01476 ± 8.53834e-05 (W 5.09735e-05) | 0.0141 ± 9.11976e-05 (W 2.87106e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.040508 ± 0.000246982 (W 7.31437e-05) | 0.038519 ± 0.000180093 (W 6.05805e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.041189 ± 0.000104548 (W 6.09918e-05) | 0.038619 ± 0.000241316 (W 0.000612152) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.072217 ± 6.03352e-05 (W 0.000151833) | 0.070438 ± 0.000244848 (W 0.000161921) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072318 ± 0.000246847 (W 0.000203347) | 0.071078 ± 0.000479618 (W 0.000102889) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.434426 ± 0.000276225 (W 0.0023582) | 0.434366 ± 0.0020352 (W 0.00188437) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.434496 ± 0.000637061 (W 0.00203189) | 0.434796 ± 0.0037631 (W 0.00117237) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.17426 ± 0.00315081 (W 0.00530547) | 3.08478 ± 0.0119759 (W 0.00594846) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.16925 ± 0.00762567 (W 0.00261782) | 3.12065 ± 0.0407968 (W 0.00444613) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.107737 ± 0.000845056 (W 0.000782835) | 0.105426 ± 0.000842882 (W 0.000477788) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.107167 ± 0.00102997 (W 0.000363009) | 0.105307 ± 0.000823013 (W 0.00103632) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.39451 ± 0.110036 (W 0.00729935) | 6.17349 ± 0.105323 (W 0.00598527) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.22447 ± 0.0959615 (W 0.00668787) | 6.18504 ± 0.0951288 (W 0.00478163) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00323 ± 3.51188e-05 (W 1.51658e-05) | 0.00357 ± 5.23482e-05 (W 2.54951e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00415 ± 5.08953e-05 (W 6.32076e-05) | 0.00438 ± 1.73205e-05 (W 4.34419e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.011419 ± 0.000210215 (W 0.000218937) | 0.01199 ± 3.10966e-05 (W 7.99956e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013059 ± 0.000119151 (W 0.000159287) | 0.0139 ± 0.00011537 (W 0.000106791) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02391 ± 6.50922e-05 (W 0.000123435) | 0.025489 ± 8.5049e-05 (W 9.32105e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026689 ± 9.11062e-05 (W 0.000334911) | 0.028569 ± 0.000122882 (W 0.000117793) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.043339 ± 0.000471144 (W 0.000258338) | 0.045749 ± 0.00032261 (W 0.000345477) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.047659 ± 0.000100167 (W 0.000252746) | 0.051349 ± 9.29157e-05 (W 0.000847123) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.196344 ± 0.00177739 (W 0.000791276) | 0.203933 ± 0.00089 (W 0.0008411) | - | · | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.279711 ± 0.00132266 (W 0.00132307) | 0.293311 ± 0.0014633 (W 0.00184456) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.07552 ± 0.00107617 (W 0.00113063) | 1.26395 ± 0.00264556 (W 0.00202568) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.46664 ± 0.00670543 (W 0.0100061) | 1.67814 ± 0.00262967 (W 0.00273124) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085797 ± 0.000836919 (W 0.000664291) | 0.148785 ± 0.000996248 (W 0.0014648) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.089347 ± 0.00031241 (W 0.000771402) | 0.151045 ± 0.00157391 (W 0.00121292) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.57708 ± 0.00739354 (W 0.00246224) | 3.48468 ± 0.0131838 (W 0.00937357) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.63165 ± 0.00795596 (W 0.00382472) | 3.54332 ± 0.0115745 (W 0.00857342) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.69809 ± 0.00186611 (W 0.00597302) | 3.48687 ± 0.00983282 (W 0.00744609) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.68496 ± 0.00307335 (W 0.00426287) | 3.47176 ± 0.0102311 (W 0.00494047) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.154675 ± 0.00093504 (W 0.000808721) | 0.146215 ± 0.000360416 (W 0.000560295) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.159085 ± 0.000465009 (W 0.00145239) | 0.150726 ± 0.000517185 (W 0.000823359) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006299 ± 0.000105025 (W 3.73925e-05) | 0.00556 ± 5.85947e-05 (W 2.60615e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0071 ± 5.50757e-05 (W 4.16437e-05) | 0.006359 ± 0.000110123 (W 0.000106716) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024559 ± 0.000187705 (W 2.89517e-05) | 0.023029 ± 0.000421711 (W 4.06964e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025979 ± 0.000204042 (W 6.96075e-05) | 0.02462 ± 0.00024964 (W 5.15189e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059058 ± 0.000485077 (W 0.000791988) | 0.056068 ± 3.21455e-05 (W 6.02022e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.060848 ± 0.000584836 (W 0.000366497) | 0.059628 ± 0.000527273 (W 7.63544e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.134865 ± 0.000380763 (W 0.000310545) | 0.127636 ± 0.00122867 (W 0.00107551) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.132185 ± 0.000811737 (W 0.000795808) | 0.127766 ± 0.000410853 (W 0.000852303) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.803594 ± 0.00687911 (W 0.0023253) | 0.824924 ± 0.00414289 (W 0.00318908) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.810632 ± 0.00259146 (W 0.00223887) | 0.848193 ± 0.00266033 (W 0.00561389) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.45168 ± 0.0185596 (W 0.00377391) | 7.88759 ± 0.0736263 (W 0.0127246) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 5.31766 ± 0.0463208 (W 0.0156152) | 7.73042 ± 0.0620522 (W 0.0275151) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.267632 ± 0.00265214 (W 0.0012399) | 0.32071 ± 0.0094763 (W 0.00167499) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.250472 ± 0.00193893 (W 0.000671305) | 0.301381 ± 0.000636653 (W 0.00147308) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 14.9788 ± 0.0217054 (W 0.0102824) | 15.9788 ± 0.0593611 (W 0.0117705) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.3187 ± 0.0139845 (W 0.00493053) | 14.3637 ± 0.0151809 (W 0.0214794) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 20.7262 ± 0.159668 (W 0.0678035) | 23.8321 ± 0.101518 (W 0.0975059) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 17.5268 ± 0.051957 (W 0.027015) | 22.8242 ± 0.189693 (W 0.0656224) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.592571 ± 0.0020511 (W 0.00142036) | 0.550862 ± 0.00165682 (W 0.0016519) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.571552 ± 0.00177253 (W 0.00186887) | 0.544583 ± 0.00317561 (W 0.00203798) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00148 ± 0.00010116 (W 8.94427e-06) | 0.00131 ± 1e-05 (W 8.94427e-06) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 0.000106397 (W 2.68328e-05) | 0.00172 ± 0 (W 3.70135e-05) | - | 🔴 colmat 1.12× slower than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00652 ± 0.000505404 (W 1.28141e-05) | 0.005739 ± 1.51767e-05 (W 1.90578e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007699 ± 0.000534634 (W 5.60196e-05) | 0.00667 ± 1.52753e-05 (W 4.87463e-05) | - | 🔴 colmat 1.15× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01205 ± 0.000609617 (W 3.20359e-05) | 0.010829 ± 2.04206e-05 (W 4.48252e-05) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014499 ± 0.00065565 (W 5.34444e-05) | 0.0127 ± 0.00012434 (W 0.00027043) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.021309 ± 0.00103665 (W 3.60042e-05) | 0.019529 ± 6.4291e-05 (W 5.40491e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.025779 ± 0.00108857 (W 5.9726e-05) | 0.022819 ± 0.000120168 (W 7.42172e-05) | - | 🔴 colmat 1.13× slower than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.089217 ± 0.00163184 (W 0.000183657) | 0.088627 ± 5.74485e-05 (W 0.0002454) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.104107 ± 0.00199232 (W 0.000149921) | 0.099986 ± 0.000154824 (W 0.000154059) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.485564 ± 0.00324281 (W 0.00112452) | 0.483065 ± 0.00327014 (W 0.00150382) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.538353 ± 0.00346694 (W 0.0015434) | 0.530823 ± 0.00300632 (W 0.00150522) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 5.7735e-06 (W 1.92354e-05) | 0.00052 ± 2e-05 (W 1.80056e-05) | 0.00052 ± 1.1547e-05 (W 2.07364e-05) | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.80 of the difference) | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00126 ± 1e-05 (W 2.50998e-05) | 0.00115 ± 1.52753e-05 (W 1.51658e-05) | 0.00093 ± 1.1547e-05 (W 2.19818e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00191 ± 2.51661e-05 (W 1.67332e-05) | 0.00179 ± 2.64575e-05 (W 1.96774e-05) | 0.00133 ± 0 (W 2.34521e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00296 ± 1.1547e-05 (W 3.14674e-05) | 0.00277 ± 1.48436e-05 (W 1.64317e-05) | 0.0018 ± 1.1547e-05 (W 1.77257e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.64× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00793 ± 2.08167e-05 (W 6.67997e-05) | 0.00748 ± 5.80259e-05 (W 2.64235e-05) | 0.00385 ± 5.7735e-06 (W 2.1822e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 2.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01885 ± 0.000179101 (W 8.55471e-05) | 0.017879 ± 0.000110604 (W 8.24882e-05) | 0.0098 ± 0.000115717 (W 4.305e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.92× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00399 ± 1.1547e-05 (W 2.98865e-05) | 0.00395 ± 2.08167e-05 (W 3.55837e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00503 ± 2.0502e-05 (W 2.18906e-05) | 0.00493 ± 9.34719e-05 (W 3.12602e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01177 ± 0.0001929 (W 6.36734e-05) | 0.012329 ± 2.0664e-05 (W 4.37527e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.013699 ± 0.000160935 (W 0.000107309) | 0.01432 ± 3.00056e-05 (W 8.24154e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.023739 ± 0.0001253 (W 4.97916e-05) | 0.02536 ± 0.000277339 (W 6.0977e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.026559 ± 7.63763e-05 (W 0.000150433) | 0.028679 ± 0.000193132 (W 9.2358e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.042349 ± 0.000450814 (W 0.0002468) | 0.045249 ± 0.00037542 (W 9.20179e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045849 ± 0.000310001 (W 0.0002288) | 0.050128 ± 0.000281408 (W 0.000118052) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.186764 ± 0.000837038 (W 0.000986245) | 0.199603 ± 0.00115554 (W 0.00107716) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.195943 ± 0.000903006 (W 0.00188024) | 0.287081 ± 0.000250201 (W 0.00174746) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.02888 ± 0.00114892 (W 0.00112274) | 1.19107 ± 0.00480669 (W 0.00368886) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.0812 ± 0.00113947 (W 0.00143657) | 1.6256 ± 0.00433523 (W 0.00362389) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00585 ± 1.47309e-05 (W 4.30952e-05) | 0.01132 ± 6.11583e-05 (W 5.12865e-05) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.019249 ± 8.96679e-05 (W 0.000139087) | 0.045818 ± 0.000160521 (W 0.00083198) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042759 ± 0.00011537 (W 0.00027748) | 0.097537 ± 0.00041328 (W 0.000726753) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080587 ± 0.00034681 (W 0.000349762) | 0.162614 ± 0.00144602 (W 0.00086509) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.488285 ± 0.00194001 (W 0.00142608) | 0.544072 ± 0.00111882 (W 0.00134668) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.21413 ± 0.0125472 (W 0.0114162) | 2.41364 ± 0.00674661 (W 0.00515437) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.261911 ± 0.000387294 (W 0.00116754) | 0.370269 ± 0.000995656 (W 0.00119853) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.27794 ± 0.0201853 (W 0.010798) | 7.61276 ± 0.0236393 (W 0.00513456) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 6.98547 ± 0.00959173 (W 0.0131123) | 6.87912 ± 0.010835 (W 0.00539515) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.237742 ± 0.00116592 (W 0.000993603) | 0.227202 ± 0.00117049 (W 0.00117357) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01101 ± 0.000156771 (W 6.38459e-05) | 0.017479 ± 0.000136504 (W 4.70988e-05) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.0124 ± 8.45596e-05 (W 0.000104069) | 0.018929 ± 9.65764e-05 (W 9.48857e-05) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.038599 ± 6.1101e-05 (W 0.000146677) | 0.064108 ± 0.000328684 (W 0.000858941) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.041039 ± 0.000138564 (W 0.000221613) | 0.067018 ± 0.000138924 (W 0.000110414) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096807 ± 0.000548699 (W 0.000571506) | 0.150006 ± 0.00238533 (W 0.000241918) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.100637 ± 0.000435239 (W 0.000763547) | 0.155005 ± 0.00245504 (W 0.000855444) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.187404 ± 0.00108191 (W 0.000873825) | 0.265501 ± 0.00113562 (W 0.000958269) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.207503 ± 0.000916315 (W 0.00194776) | 0.286621 ± 0.000977823 (W 0.00224502) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.854733 ± 0.00213449 (W 0.00195149) | 0.912921 ± 0.00285147 (W 0.001516) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.986449 ± 0.00338092 (W 0.00203553) | 1.05942 ± 0.00275467 (W 0.00127324) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.59283 ± 0.00270742 (W 0.00714682) | 4.8076 ± 0.0107676 (W 0.00667621) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.15563 ± 0.00290859 (W 0.00719661) | 5.37309 ± 0.0336343 (W 0.00457761) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.426627 ± 0.00115788 (W 0.00109867) | 0.503084 ± 0.000355599 (W 0.00146572) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.500204 ± 0.00224611 (W 0.00121399) | 0.609209 ± 0.00116289 (W 0.00141534) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.3286 ± 0.037346 (W 0.00702671) | 14.6175 ± 0.0659702 (W 0.0113231) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 18.0941 ± 0.0772304 (W 0.0187417) | 16.3239 ± 0.0567829 (W 0.00502229) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.38655 ± 0.00353201 (W 0.0102414) | 7.30119 ± 0.0289379 (W 0.00815996) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.47415 ± 0.0330192 (W 0.027581) | 7.3251 ± 0.0450066 (W 0.0118396) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.252952 ± 0.00124565 (W 0.000817506) | 0.242082 ± 0.00149708 (W 0.00119668) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.305611 ± 0.000225855 (W 0.00106799) | 0.30175 ± 0.00159987 (W 0.00183777) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.031949 ± 0.000280416 (W 0.000116259) | 0.072917 ± 0.000161948 (W 6.29468e-05) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032249 ± 0.000225389 (W 0.00010139) | 0.073128 ± 0.00014801 (W 0.000773499) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.114646 ± 0.000818456 (W 0.00107828) | 0.267402 ± 0.000475721 (W 0.00121749) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.115166 ± 0.000565851 (W 0.000570403) | 0.266752 ± 0.000466605 (W 0.00100447) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.249922 ± 0.000883912 (W 0.00075538) | 0.578132 ± 0.00011845 (W 0.00128751) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.248572 ± 0.000288848 (W 0.000996973) | 0.58944 ± 0.000736646 (W 0.0011876) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.432656 ± 0.000721757 (W 0.00124361) | 1.11045 ± 0.0125764 (W 0.000755342) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.437356 ± 0.00397317 (W 0.00155974) | 1.11115 ± 0.00202085 (W 0.000938446) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.93111 ± 0.00200215 (W 0.00354781) | 5.06865 ± 0.0323444 (W 0.00321551) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.93082 ± 0.00730319 (W 0.00436158) | 5.06131 ± 0.0224636 (W 0.00437852) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 10.3565 ± 0.0477292 (W 0.0258546) | 26.2927 ± 0.129621 (W 0.0137232) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 10.3339 ± 0.0522496 (W 0.0103042) | 26.2381 ± 0.0092504 (W 0.0223544) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.443435 ± 0.00101307 (W 0.00131066) | 0.682439 ± 0.000681528 (W 0.0012349) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.445015 ± 0.00130543 (W 0.00120292) | 0.681469 ± 0.000534653 (W 0.00141764) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 10.2643 ± 0.0339846 (W 0.00732423) | 13.1581 ± 0.0271183 (W 0.0149324) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 10.2384 ± 0.0167708 (W 0.0054167) | 13.1712 ± 0.0592905 (W 0.00742173) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.3187 ± 0.0363273 (W 0.00687309) | 15.1991 ± 0.0505908 (W 0.0267882) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.2986 ± 0.0152389 (W 0.00934344) | 16.1579 ± 0.587508 (W 0.0165459) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.469655 ± 0.00125077 (W 0.00277046) | 0.706408 ± 0.000601316 (W 0.00260768) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.471535 ± 0.0035132 (W 0.00273719) | 0.709257 ± 0.00335624 (W 0.00245443) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.084237 ± 0.00122087 (W 0.000433036) | 0.097217 ± 0.00384897 (W 0.000830042) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085237 ± 0.000647868 (W 0.000805866) | 0.098307 ± 0.00341805 (W 0.000209896) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.289371 ± 0.0023295 (W 0.000915918) | 0.355569 ± 0.01213 (W 0.0011022) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.290631 ± 0.000777014 (W 0.00137566) | 0.355008 ± 0.000513845 (W 0.00118414) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.60984 ± 0.00279891 (W 0.00119339) | 1.02502 ± 0.0035581 (W 0.00708728) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.607821 ± 0.00498281 (W 0.00159372) | 1.04309 ± 0.00294628 (W 0.00170657) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.08464 ± 0.000905115 (W 0.000587203) | 1.49214 ± 0.00281924 (W 0.00334351) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.08391 ± 0.00220664 (W 0.000702839) | 1.49383 ± 0.00808351 (W 0.00162835) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.30409 ± 0.0062765 (W 0.00386104) | 6.88647 ± 0.0102571 (W 0.00468238) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.30739 ± 0.00581064 (W 0.00408058) | 6.91932 ± 0.0169574 (W 0.00650133) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 22.8674 ± 0.0275544 (W 0.014948) | 36.3904 ± 0.13 (W 0.0326764) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 22.8902 ± 0.0460832 (W 0.012134) | 36.3341 ± 0.228237 (W 0.0419309) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.747955 ± 0.00538123 (W 0.00116788) | 0.930491 ± 0.00427202 (W 0.00125605) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.751325 ± 0.00274272 (W 0.00111373) | 1.03093 ± 0.00134245 (W 0.00911858) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.6788 ± 0.229861 (W 0.00712724) | 22.1165 ± 0.0442211 (W 0.0166674) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.7923 ± 0.0829292 (W 0.0343747) | 22.1716 ± 0.0392063 (W 0.0131633) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 23.4535 ± 0.0363755 (W 0.0268103) | 24.6361 ± 0.580404 (W 0.0249591) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 23.5939 ± 0.0805449 (W 0.0400149) | 24.7468 ± 0.623319 (W 0.0282652) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.775395 ± 0.00382703 (W 0.00284893) | 0.92909 ± 0.00788985 (W 0.00224498) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.772766 ± 0.0030885 (W 0.00397944) | 1.02784 ± 0.00367858 (W 0.00275915) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.046738 ± 0.000240069 (W 9.05997e-05) | 0.058468 ± 0.000240624 (W 0.000669267) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.047519 ± 0.000614139 (W 0.000663388) | 0.058538 ± 0.000187705 (W 0.00011908) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.141415 ± 0.000648861 (W 0.000724599) | 0.215023 ± 0.000744468 (W 0.00110906) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.142065 ± 0.000569351 (W 0.000916944) | 0.215514 ± 0.000847379 (W 0.000950152) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.30626 ± 0.00235126 (W 0.00148714) | 0.499523 ± 0.00128603 (W 0.00119726) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.3155 ± 0.0021598 (W 0.00159467) | 0.499823 ± 0.0025754 (W 0.00176493) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.520723 ± 0.00217772 (W 0.00130764) | 0.998859 ± 0.00186083 (W 0.000704049) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.520884 ± 0.00235323 (W 0.00139034) | 1.00044 ± 0.00280159 (W 0.00859407) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.06239 ± 0.0092225 (W 0.0046816) | 3.639 ± 0.00683918 (W 0.00395632) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.04705 ± 0.00670193 (W 0.00196987) | 3.63877 ± 0.0121976 (W 0.00254451) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 10.1527 ± 0.0742987 (W 0.0177715) | 16.058 ± 0.0278142 (W 0.00980935) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 10.2407 ± 0.0960855 (W 0.0114121) | 16.1343 ± 0.0274988 (W 0.00809816) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.004479 ± 4.56107e-05 (W 6.27718e-05) | 0.00426 ± 1.95021e-05 (W 4.11619e-05) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00575 ± 0.000173494 (W 7.32803e-05) | 0.0043 ± 5.7735e-06 (W 2.19089e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.016019 ± 1.70392e-05 (W 4.73846e-05) | 0.0159 ± 7.72679e-05 (W 5.95819e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.016079 ± 8.06866e-05 (W 6.07478e-05) | 0.01585 ± 7.17658e-05 (W 5.87367e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.043948 ± 0.000331165 (W 7.76486e-05) | 0.043029 ± 0.000305942 (W 7.14514e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044329 ± 0.000201222 (W 0.000157643) | 0.043208 ± 0.000187262 (W 9.13356e-05) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.076198 ± 0.00035512 (W 0.000174871) | 0.075658 ± 0.000125341 (W 0.000876707) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.075998 ± 0.000362133 (W 9.72687e-05) | 0.075678 ± 9.07377e-05 (W 0.000202361) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.453786 ± 0.00111458 (W 0.00104702) | 0.454226 ± 0.000761105 (W 0.00132036) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.452995 ± 0.00243523 (W 0.00055442) | 0.455775 ± 0.0030992 (W 0.00150125) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.33263 ± 0.00508592 (W 0.00715167) | 3.25087 ± 0.0156664 (W 0.00725864) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.32748 ± 0.0101117 (W 0.00878513) | 3.24859 ± 0.0145674 (W 0.00741949) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122336 ± 0.000513258 (W 0.00105339) | 0.123605 ± 0.000690744 (W 0.000338419) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122406 ± 0.000313422 (W 0.000975515) | 0.123046 ± 0.00143319 (W 0.000564287) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.39881 ± 0.00619083 (W 0.0114009) | 6.40382 ± 0.0941265 (W 0.00240948) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.39831 ± 0.00477861 (W 0.00385518) | 6.4233 ± 0.0803643 (W 0.00914314) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00721 ± 0.000170392 (W 0.000104853) | 0.00669 ± 9.55528e-05 (W 4.1039e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00847 ± 7.76745e-05 (W 7.06343e-05) | 0.0065 ± 0.000112385 (W 6.14589e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.024459 ± 0.00049 (W 0.000225373) | 0.028349 ± 0.000170412 (W 5.69403e-05) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029439 ± 0.000432474 (W 0.000161338) | 0.023159 ± 0.000240278 (W 0.000124749) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.055178 ± 6.65833e-05 (W 0.000504202) | 0.066338 ± 0.000836242 (W 0.000781153) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.065658 ± 0.000265952 (W 0.000777483) | 0.055609 ± 0.000373792 (W 0.000347818) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.100337 ± 0.000635295 (W 0.000870929) | 0.189713 ± 0.00122369 (W 0.00322787) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.119487 ± 0.000726643 (W 0.000863239) | 0.110586 ± 0.000642021 (W 0.000667105) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.499273 ± 0.00194618 (W 0.00200586) | 1.75262 ± 0.013801 (W 0.00250735) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.774506 ± 0.00162583 (W 0.00286609) | 0.768016 ± 0.00138491 (W 0.00326698) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.04787 ± 0.0256566 (W 0.00287078) | 14.335 ± 0.0101176 (W 0.0224141) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 4.18235 ± 0.010918 (W 0.00468472) | 5.96587 ± 0.0215646 (W 0.0102987) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.379189 ± 0.00329506 (W 0.00154378) | 0.617511 ± 0.0117246 (W 0.00213074) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.360418 ± 0.000208007 (W 0.00121654) | 0.343389 ± 0.00162525 (W 0.00286933) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.1389 ± 0.089615 (W 0.0137469) | 26.238 ± 0.0644777 (W 0.0503839) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.641 ± 0.125102 (W 0.0310213) | 12.962 ± 0.0168331 (W 0.0395387) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.28806 ± 0.0276615 (W 0.0123907) | 76.7358 ± 1.10274 (W 0.120789) | - | 🔵 colmat 8.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.7364 ± 0.011018 (W 0.15901) | 15.362 ± 0.593383 (W 0.0199232) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.2942 ± 0.00143457 (W 0.000811167) | 2.3508 ± 0.00634846 (W 0.0124973) | - | 🔵 colmat 7.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.387878 ± 0.00139616 (W 0.00192153) | 0.443106 ± 0.00028613 (W 0.00195965) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00805 ± 1e-05 (W 1.84986e-05) | 0.00716 ± 7.02163e-05 (W 3.20656e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010559 ± 8.32887e-05 (W 3.55007e-05) | 0.00816 ± 0.00015308 (W 4.90439e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037559 ± 0.000276104 (W 7.75319e-05) | 0.034739 ± 8.73689e-05 (W 3.8304e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.044768 ± 0.000278388 (W 5.06981e-05) | 0.037668 ± 0.000165168 (W 0.000104218) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.105146 ± 0.000473533 (W 0.000811997) | 0.099666 ± 0.0001205 (W 0.000855899) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.124846 ± 0.000328684 (W 0.000958321) | 0.109947 ± 0.000735425 (W 0.00105144) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.237783 ± 0.00918416 (W 0.000893904) | 0.235313 ± 0.00114099 (W 0.0020224) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.254122 ± 0.00126942 (W 0.00101263) | 0.279131 ± 0.00123144 (W 0.00123361) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.68327 ± 0.00264309 (W 0.00267686) | 2.25384 ± 0.0031434 (W 0.00826673) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.78199 ± 0.0114672 (W 0.0067975) | 2.32798 ± 0.0116478 (W 0.00820447) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.8853 ± 0.0654339 (W 0.00856064) | 18.409 ± 0.0455294 (W 0.0184977) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.4115 ± 0.0899288 (W 0.0337805) | 20.5301 ± 0.126688 (W 0.0557444) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.745065 ± 0.00172822 (W 0.00328432) | 0.884593 ± 0.00564713 (W 0.00441353) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.667639 ± 0.00107475 (W 0.00138296) | 0.668729 ± 0.00103517 (W 0.0037179) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 36.1782 ± 0.0554366 (W 0.0931958) | 61.1811 ± 0.0850424 (W 0.10603) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 35.4789 ± 0.40358 (W 0.403535) | 39.737 ± 0.0674118 (W 0.023503) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 33.17 ± 0.0558433 (W 0.0216574) | 34.7131 ± 0.0420652 (W 0.0275724) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 40.1121 ± 0.650679 (W 0.584034) | 53.386 ± 0.224586 (W 0.0839419) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.512233 ± 0.00560946 (W 0.00171794) | 0.572661 ± 0.0022545 (W 0.0088544) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.875862 ± 0.227291 (W 0.00126457) | 0.954399 ± 0.0052761 (W 0.00282881) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00849 ± 3.15753e-05 (W 2.87958e-05) | 0.00601 ± 1.1547e-05 (W 1.79221e-05) | - | 🔴 colmat 1.41× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008119 ± 2.00083e-05 (W 4.55873e-05) | 0.00812 ± 1.1547e-05 (W 5.00819e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047138 ± 8.02932e-05 (W 7.93807e-05) | 0.046258 ± 8.06866e-05 (W 3.00383e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044618 ± 8.77895e-05 (W 0.000153708) | 0.044619 ± 4.03361e-05 (W 0.000801632) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.071447 ± 0.000250241 (W 0.000276209) | 0.294388 ± 0.00020426 (W 0.000910848) | - | 🔵 colmat 4.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066978 ± 5.68624e-05 (W 0.000922149) | 0.067768 ± 0.000143643 (W 0.00011429) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.126786 ± 0.000237978 (W 0.000861881) | 0.528073 ± 0.000625149 (W 0.00112334) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.125036 ± 0.000185562 (W 0.000897792) | 0.126616 ± 0.000219317 (W 0.00101789) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.475755 ± 0.00284274 (W 0.0019943) | 1.24885 ± 0.00136412 (W 0.000917839) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.446096 ± 0.00112608 (W 0.0014183) | 0.470925 ± 0.00399605 (W 0.00136063) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 2.21835 ± 0.0141111 (W 0.00218726) | 3.77565 ± 0.00611498 (W 0.00317803) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 2.06119 ± 0.00225571 (W 0.00186108) | 2.81421 ± 0.00706448 (W 0.00791577) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00075 ± 1e-05 (W 1.92354e-05) | 0.00062 ± 1.52753e-05 (W 1.30384e-05) | 0.00094 ± 5.7735e-06 (W 2.34521e-05) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0017 ± 1.1547e-05 (W 1.64317e-05) | 0.00144 ± 3.49333e-05 (W 1.30384e-05) | 0.00188 ± 5.7735e-06 (W 2.77489e-05) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00295 ± 6.08276e-06 (W 1.6947e-05) | 0.00258 ± 1.52753e-05 (W 1.98796e-05) | 0.00287 ± 5.7735e-06 (W 2.1822e-05) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 1e-05 (W 1.95755e-05) | 0.00369 ± 5.19615e-06 (W 2.4499e-05) | 0.00401 ± 5.7735e-06 (W 9.06642e-06) | 🔴 colmat 1.14× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01091 ± 8.0829e-05 (W 2.65763e-05) | 0.0099 ± 6.84617e-05 (W 4.47135e-05) | 0.009599 ± 2.02567e-05 (W 1.69204e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035348 ± 0.000406288 (W 0.000212841) | 0.033869 ± 0.000274287 (W 0.000195448) | 0.027899 ± 0.000460471 (W 0.00024294) | · | 🔴 colmat 1.27× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00792 ± 0.000115326 (W 0.000138033) | 0.007289 ± 5.04017e-05 (W 7.12685e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00947 ± 5.18684e-05 (W 5.50027e-05) | 0.007339 ± 7.62911e-05 (W 7.31594e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024589 ± 0.000295014 (W 0.000424466) | 0.029189 ± 0.00042336 (W 2.56164e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030279 ± 0.000145258 (W 6.70388e-05) | 0.024039 ± 0.000240901 (W 7.67932e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053968 ± 0.000349943 (W 0.000720352) | 0.068957 ± 0.000215307 (W 0.000117346) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.065648 ± 0.000325115 (W 5.53561e-05) | 0.057407 ± 0.000193081 (W 0.00167219) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.096177 ± 0.000299388 (W 0.000813837) | 0.141025 ± 0.00043763 (W 0.00245036) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.119456 ± 0.000570263 (W 0.000149607) | 0.137446 ± 0.00060803 (W 0.00145415) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.479126 ± 0.00109886 (W 0.00196855) | 1.29949 ± 0.00347889 (W 0.00507011) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.597063 ± 0.00122339 (W 0.00157754) | 0.750286 ± 0.00292441 (W 0.00329592) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.9482 ± 0.00703918 (W 0.00265119) | 9.89143 ± 0.00660597 (W 0.0126603) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.40646 ± 0.00534038 (W 0.002433) | 5.86421 ± 0.0108315 (W 0.00796638) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019559 ± 0.000245011 (W 0.000119596) | 0.023529 ± 0.000109119 (W 8.29458e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.063658 ± 0.000391915 (W 0.000868026) | 0.116126 ± 0.000960516 (W 0.000839121) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.130164 ± 0.000668312 (W 0.000183304) | 0.254119 ± 0.00033421 (W 0.000873585) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.229233 ± 0.000291433 (W 0.000983514) | 0.459775 ± 0.00072808 (W 0.00150142) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.28161 ± 0.00124866 (W 0.00082431) | 2.04657 ± 0.00709876 (W 0.0016762) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.88068 ± 0.0302192 (W 0.00593344) | 15.3812 ± 0.153306 (W 0.0204634) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.744015 ± 0.00285678 (W 0.00110364) | 1.94038 ± 0.00369625 (W 0.00160026) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 22.206 ± 0.0730625 (W 0.0355297) | 51.6522 ± 0.0786048 (W 0.0393987) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 21.4834 ± 0.0684825 (W 0.0207446) | 21.9027 ± 0.450684 (W 0.0242408) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.833514 ± 0.00330513 (W 0.00265088) | 0.818364 ± 0.00132699 (W 0.00246759) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.033659 ± 0.00027399 (W 3.91152e-05) | 0.037498 ± 6.20511e-05 (W 9.36392e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024219 ± 0.000315516 (W 4.76361e-05) | 0.033049 ± 3.21455e-05 (W 0.000101406) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.110106 ± 0.000383536 (W 0.000842947) | 0.168834 ± 0.00133985 (W 0.00074015) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.092947 ± 0.000553655 (W 0.000157157) | 0.120376 ± 0.000817814 (W 0.000314584) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.238483 ± 0.000981886 (W 0.000887219) | 0.371015 ± 0.000148675 (W 0.00116965) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.25077 ± 0.00054804 (W 0.00108279) | 0.295918 ± 0.000810736 (W 0.00165352) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.460955 ± 0.00424836 (W 0.0011724) | 0.70195 ± 0.00474532 (W 0.00129994) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.520944 ± 0.00327415 (W 0.00150107) | 0.582742 ± 0.00174534 (W 0.00115116) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.42841 ± 0.00174152 (W 0.00226416) | 3.2137 ± 0.00291201 (W 0.00242072) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.62416 ± 0.00934985 (W 0.00128374) | 2.76809 ± 0.0361411 (W 0.00466964) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 15.4752 ± 0.0337661 (W 0.0246614) | 24.1216 ± 0.107652 (W 0.0279518) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.3755 ± 0.0403285 (W 0.0114827) | 17.4991 ± 0.919504 (W 0.0108753) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.19684 ± 0.00272476 (W 0.00262558) | 2.38309 ± 0.00274886 (W 0.00154615) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.29861 ± 0.00362016 (W 0.00103406) | 1.47971 ± 0.00274276 (W 0.00222183) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 54.0177 ± 0.60257 (W 0.0276255) | 76.2814 ± 0.476646 (W 0.0954983) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 51.1585 ± 0.241072 (W 0.0346722) | 53.3571 ± 0.0999075 (W 0.0408426) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 22.7166 ± 0.550524 (W 0.0285144) | 23.0377 ± 0.0319744 (W 0.0227319) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 23.7808 ± 0.0341606 (W 0.0303747) | 27.6058 ± 1.81612 (W 1.21673) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.870302 ± 0.0018409 (W 0.00302771) | 0.861212 ± 0.00268903 (W 0.00202745) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.731297 ± 0.00158591 (W 0.00143879) | 0.809934 ± 0.00368205 (W 0.00234688) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039289 ± 0.000128946 (W 0.000147293) | 0.078778 ± 5.00033e-05 (W 0.000856194) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039538 ± 2.0502e-05 (W 0.000123775) | 0.078847 ± 4.59384e-05 (W 9.51331e-05) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143795 ± 0.000459652 (W 0.000879401) | 0.30254 ± 0.000682853 (W 0.00102284) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143455 ± 0.000403391 (W 0.00100417) | 0.30274 ± 0.000324286 (W 0.000829683) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.345149 ± 0.000321786 (W 0.000881107) | 0.688332 ± 0.0012325 (W 0.00270546) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.345669 ± 0.00103432 (W 0.00100665) | 0.691138 ± 0.000745134 (W 0.00224228) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.680159 ± 0.00183153 (W 0.00180003) | 1.39577 ± 0.00336329 (W 0.00662191) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.67991 ± 0.00165277 (W 0.00240466) | 1.3952 ± 0.00255141 (W 0.00310361) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.44911 ± 0.00236456 (W 0.00400679) | 7.37436 ± 0.0374474 (W 0.0330696) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.45251 ± 0.00727191 (W 0.00352038) | 7.46722 ± 0.0433521 (W 0.0451974) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 24.3952 ± 0.0747241 (W 0.0332995) | 48.834 ± 0.247896 (W 0.10786) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 24.4596 ± 0.0375907 (W 0.0724002) | 49.0942 ± 0.331945 (W 0.0871299) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.831002 ± 0.00376334 (W 0.0059822) | 1.16255 ± 0.00392802 (W 0.00369228) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.833122 ± 0.0016926 (W 0.00654425) | 1.16505 ± 0.00185751 (W 0.00558552) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.4309 ± 0.0590375 (W 0.0190945) | 32.3919 ± 0.0331005 (W 0.0587724) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.4143 ± 0.0185017 (W 0.0153257) | 32.4214 ± 0.0558056 (W 0.0203811) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.3947 ± 0.0405001 (W 0.0191572) | 28.4261 ± 0.0251617 (W 0.0510987) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.4407 ± 0.0315593 (W 0.0159758) | 28.4764 ± 0.0463366 (W 0.0340628) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.787664 ± 0.00223357 (W 0.0019973) | 1.10835 ± 0.00141592 (W 0.00123365) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.785905 ± 0.00299404 (W 0.00117245) | 1.11074 ± 0.00227004 (W 0.00193882) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101107 ± 0.000483333 (W 0.000618679) | 0.113286 ± 0.000227663 (W 0.000269713) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.101286 ± 0.000556094 (W 0.00010649) | 0.114405 ± 0.00105563 (W 0.000791926) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.370858 ± 0.000694025 (W 0.000976764) | 0.439206 ± 0.00115396 (W 0.000968514) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.371708 ± 0.000842852 (W 0.00108702) | 0.458015 ± 0.00080599 (W 0.0018227) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.857143 ± 0.00240632 (W 0.00129756) | 1.2902 ± 0.00180656 (W 0.00144415) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.858513 ± 0.00396567 (W 0.0010079) | 1.29345 ± 0.000779062 (W 0.00355145) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.61567 ± 0.0018065 (W 0.0021632) | 2.05747 ± 0.00355079 (W 0.00755589) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.62075 ± 0.00517544 (W 0.00138958) | 2.06284 ± 0.00865471 (W 0.00303468) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.66597 ± 0.013696 (W 0.0296794) | 10.9669 ± 0.0139502 (W 0.0374641) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.65964 ± 0.0134596 (W 0.00938845) | 11.0056 ± 0.0350562 (W 0.0185983) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 48.8344 ± 0.148342 (W 0.100503) | 69.1293 ± 1.00372 (W 0.0793043) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 50.361 ± 0.179232 (W 0.0871945) | 70.3808 ± 0.720931 (W 0.605744) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.48937 ± 0.00138668 (W 0.00789937) | 1.72387 ± 0.00572332 (W 0.00253316) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.50113 ± 0.0144911 (W 0.00464745) | 1.7271 ± 0.00173156 (W 0.00242167) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 60.7369 ± 1.23688 (W 0.0475553) | 60.5289 ± 0.151251 (W 0.0533636) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 59.0189 ± 1.24439 (W 0.0545352) | 60.6712 ± 0.152598 (W 0.0436222) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 55.2517 ± 0.335225 (W 0.0464236) | 56.83 ± 0.0661342 (W 0.0628176) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 54.9979 ± 0.0359332 (W 0.055249) | 56.9175 ± 0.0758871 (W 0.0636929) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.45431 ± 0.00440378 (W 0.00226864) | 1.71208 ± 0.00487584 (W 0.00295051) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.45895 ± 0.00364301 (W 0.00215114) | 1.71539 ± 0.006029 (W 0.0074993) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056408 ± 8.71799e-05 (W 6.99514e-05) | 0.068978 ± 0.000880237 (W 0.000759033) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056708 ± 0.000304566 (W 0.000152188) | 0.069728 ± 0.000341223 (W 9.44574e-05) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.190414 ± 0.000365011 (W 0.000978894) | 0.263952 ± 0.000420151 (W 0.00105182) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.190834 ± 0.000121655 (W 0.000900743) | 0.264141 ± 0.000761781 (W 0.00114139) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.424066 ± 0.00100078 (W 0.00150024) | 0.62351 ± 0.00150962 (W 0.00130494) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.424027 ± 0.00121194 (W 0.00105281) | 0.64083 ± 0.00076922 (W 0.00216669) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.789165 ± 0.00201997 (W 0.00109694) | 1.29046 ± 0.000600746 (W 0.00105218) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.790485 ± 0.00122243 (W 0.00110235) | 1.29247 ± 0.00194228 (W 0.00122297) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.96469 ± 0.00966338 (W 0.00542667) | 5.76871 ± 0.0178715 (W 0.00269692) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.95624 ± 0.00553735 (W 0.00274708) | 5.77166 ± 0.0121293 (W 0.0015978) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.297 ± 0.00976891 (W 0.0428609) | 32.1335 ± 0.0967886 (W 0.0274138) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.3346 ± 0.124813 (W 0.0238242) | 32.3144 ± 0.0219098 (W 0.0202137) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00898 ± 1.1547e-05 (W 7.50287e-05) | 0.00916 ± 6.30106e-05 (W 5.35724e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009019 ± 5.63057e-05 (W 7.81742e-05) | 0.009129 ± 2.52389e-05 (W 5.03607e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040739 ± 7.03586e-05 (W 0.000123212) | 0.042219 ± 4.04145e-05 (W 0.000108937) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.040869 ± 0.000176163 (W 0.000116337) | 0.042288 ± 4.30155e-05 (W 0.000135397) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.112776 ± 0.000179574 (W 0.00126477) | 0.116196 ± 0.000248737 (W 0.000276321) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.112396 ± 0.000221473 (W 0.00112731) | 0.116286 ± 0.000136346 (W 0.000195541) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.228693 ± 0.000193357 (W 0.0010453) | 0.236693 ± 0.000586515 (W 0.00137459) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.228732 ± 0.000314071 (W 0.00140221) | 0.236672 ± 0.000623859 (W 0.00106355) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.55427 ± 0.0030193 (W 0.00215261) | 1.51785 ± 0.00456081 (W 0.00243503) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.55114 ± 0.00329406 (W 0.00250886) | 1.52144 ± 0.00280368 (W 0.00101096) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.9426 ± 0.0158566 (W 0.00266985) | 10.9363 ± 0.00761558 (W 0.0121714) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.9224 ± 0.00535354 (W 0.0118925) | 10.9274 ± 0.0147589 (W 0.00798736) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.407157 ± 0.00122177 (W 0.00113853) | 0.406706 ± 0.00309048 (W 0.000917882) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.406217 ± 0.00242124 (W 0.00127622) | 0.407066 ± 0.00123415 (W 0.00095429) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.0007 ± 0.0485128 (W 0.0266167) | 23.5887 ± 0.0982442 (W 0.0300603) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 23.9332 ± 0.133101 (W 0.0283651) | 23.5863 ± 0.0268195 (W 0.0146888) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00614 ± 0.000111355 (W 4.14994e-05) | 0.00536 ± 7.63763e-05 (W 2.69481e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00721 ± 0.000100167 (W 9.86468e-05) | 0.00632 ± 0.00010504 (W 3.77121e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.022339 ± 0.000118462 (W 0.000134693) | 0.019559 ± 0.000156717 (W 0.000124605) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024809 ± 5.7735e-07 (W 0.000129585) | 0.02213 ± 0.000364605 (W 5.40944e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.050549 ± 4.89932e-05 (W 0.000120126) | 0.045689 ± 0.000142584 (W 0.000259614) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.054688 ± 0.000252389 (W 0.00018161) | 0.054348 ± 0.000194372 (W 0.000270145) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.096977 ± 0.000175594 (W 0.000740047) | 0.088598 ± 0.00060083 (W 0.000532977) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.103007 ± 0.000591414 (W 0.000791982) | 0.095137 ± 0.000664663 (W 0.000287651) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.508712 ± 0.000447081 (W 0.00191349) | 0.479124 ± 0.000929508 (W 0.0034421) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.702196 ± 0.00153228 (W 0.00272828) | 0.667919 ± 0.00422907 (W 0.0022866) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 3.05147 ± 0.00752971 (W 0.00176042) | 3.25564 ± 0.0106493 (W 0.00726577) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.84928 ± 0.00954004 (W 0.003643) | 3.95745 ± 0.0118324 (W 0.00477972) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.277351 ± 0.00139983 (W 0.00130386) | 0.283281 ± 0.00610094 (W 0.00284736) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.288451 ± 0.000917217 (W 0.00229359) | 0.290631 ± 0.00522616 (W 0.00486521) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.6874 ± 0.0221585 (W 0.0118236) | 8.67623 ± 0.0119936 (W 0.00964105) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.79373 ± 0.0304457 (W 0.00560764) | 8.78406 ± 0.00498088 (W 0.0128498) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.84238 ± 0.0119147 (W 0.00793779) | 9.25557 ± 0.0219211 (W 0.00510725) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 10.0338 ± 0.00879698 (W 0.00956023) | 9.28355 ± 0.0330512 (W 0.0207881) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.30694 ± 0.00173117 (W 0.00106548) | 0.293721 ± 0.00186898 (W 0.00125413) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.31655 ± 0.000793788 (W 0.00131212) | 0.30305 ± 0.000789071 (W 0.00123962) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00832 ± 2e-05 (W 2.34563e-05) | 0.007149 ± 7.26659e-05 (W 3.23002e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00932 ± 4.6188e-05 (W 5.1674e-05) | 0.00805 ± 2.66521e-05 (W 7.26787e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037949 ± 0.000270167 (W 4.50244e-05) | 0.034789 ± 5.85947e-05 (W 5.49563e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040109 ± 0.000176069 (W 5.62788e-05) | 0.037119 ± 5.56507e-05 (W 8.94997e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.107257 ± 0.000319056 (W 0.000880899) | 0.099486 ± 0.000330848 (W 0.0010051) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.115706 ± 0.000361456 (W 0.00145682) | 0.108976 ± 0.000397157 (W 0.00148783) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.236072 ± 0.00139689 (W 0.00103972) | 0.233972 ± 0.000926407 (W 0.00133298) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.259642 ± 0.0012938 (W 0.000829637) | 0.262401 ± 0.000453924 (W 0.00172019) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.56803 ± 0.00484941 (W 0.00530428) | 2.07972 ± 0.00475609 (W 0.00514077) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.72071 ± 0.00551243 (W 0.00290354) | 2.21957 ± 0.00447247 (W 0.00707947) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 12.7449 ± 0.479549 (W 0.0156991) | 16.7799 ± 0.060548 (W 0.0121511) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 13.004 ± 0.0512449 (W 0.036962) | 17.1602 ± 0.154728 (W 0.0259134) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.593681 ± 0.00165856 (W 0.00142712) | 0.60801 ± 0.00200051 (W 0.00220243) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.596252 ± 0.00152626 (W 0.00115886) | 0.610261 ± 0.00116843 (W 0.00180973) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 34.5792 ± 0.0480589 (W 0.0202695) | 34.9754 ± 0.029893 (W 0.0205849) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 33.0603 ± 0.0366298 (W 0.0283718) | 33.4525 ± 0.0351394 (W 0.0269078) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 41.5101 ± 0.0725646 (W 0.0735022) | 52.3485 ± 0.212116 (W 0.0324573) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 36.9186 ± 0.195481 (W 0.0794866) | 47.3177 ± 0.0428667 (W 0.0532208) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.827233 ± 0.230596 (W 0.00109735) | 0.806644 ± 0.0029458 (W 0.00181628) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.798855 ± 0.00312327 (W 0.00117686) | 0.796764 ± 0.00476261 (W 0.00420948) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00763 ± 3.05505e-05 (W 3.253e-05) | 0.00761 ± 1.1547e-05 (W 3.40764e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008119 ± 2.0502e-05 (W 3.38851e-05) | 0.008049 ± 2.36714e-05 (W 4.98518e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043398 ± 8.7178e-05 (W 0.000146545) | 0.043479 ± 0.000115326 (W 0.000535388) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044539 ± 6.20511e-05 (W 0.000123997) | 0.044638 ± 3.55949e-05 (W 0.000110274) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064397 ± 0.000147412 (W 0.000123207) | 0.064998 ± 8.18535e-05 (W 0.000158682) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066788 ± 0.000168405 (W 0.000163034) | 0.067558 ± 0.000164986 (W 0.000141365) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.117356 ± 0.000141387 (W 0.000795355) | 0.118916 ± 0.000245174 (W 0.000386562) | - | · | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120916 ± 0.000188768 (W 0.00100152) | 0.123305 ± 0.0004007 (W 0.00116279) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.401858 ± 0.000198925 (W 0.00131859) | 0.414416 ± 0.000854943 (W 0.0013945) | - | · | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.416237 ± 0.000613744 (W 0.00118937) | 0.428777 ± 0.000471841 (W 0.00104673) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.89418 ± 0.00484549 (W 0.00312525) | 1.95211 ± 0.0023804 (W 0.00150437) | - | · | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.9363 ± 0.00491163 (W 0.000795946) | 1.99709 ± 0.00529017 (W 0.00171055) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 1.1547e-05 (W 1.48324e-05) | 0.00076 ± 1e-05 (W 1.30384e-05) | 0.00072 ± 1.52753e-05 (W 2.28035e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00182 ± 1.52753e-05 (W 2.28035e-05) | 0.00177 ± 1e-05 (W 1.58114e-05) | 0.00146 ± 0 (W 2.60768e-05) | · | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00339 ± 1.73205e-05 (W 2.59461e-05) | 0.00331 ± 5.19615e-05 (W 3.84994e-05) | 0.00238 ± 5.7735e-06 (W 1.64317e-05) | · | 🔴 colmat 1.42× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0047 ± 1e-05 (W 4.19547e-05) | 0.0046 ± 1.1547e-05 (W 3.9965e-05) | 0.00348 ± 2.88675e-05 (W 2.19089e-05) | · | 🔴 colmat 1.35× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01049 ± 2.62742e-05 (W 6.03929e-05) | 0.01044 ± 0.000423025 (W 5.20308e-05) | 0.009609 ± 3.19427e-05 (W 2.75191e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.037928 ± 0.000316128 (W 0.000236464) | 0.037279 ± 0.000145717 (W 0.000288415) | 0.031489 ± 3.05505e-05 (W 0.000142127) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0069 ± 6.9282e-05 (W 1.68285e-05) | 0.006039 ± 4.52806e-05 (W 5.74038e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00804 ± 7.57188e-05 (W 3.46006e-05) | 0.00713 ± 5.0797e-05 (W 4.3535e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02305 ± 0.000232874 (W 5.54635e-05) | 0.020769 ± 0.000145717 (W 3.88497e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02543 ± 0.000149534 (W 5.68331e-05) | 0.023109 ± 0.000178979 (W 8.52719e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051548 ± 0.000245832 (W 5.42061e-05) | 0.047269 ± 3.95011e-05 (W 0.000159133) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.055359 ± 0.000204035 (W 6.95644e-05) | 0.055888 ± 0.000132288 (W 0.00165115) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.095717 ± 0.000268887 (W 8.496e-05) | 0.088847 ± 0.000244199 (W 0.000235096) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101176 ± 0.000327338 (W 0.000817269) | 0.121176 ± 0.000460609 (W 0.00116304) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.494196 ± 0.00111661 (W 0.00281297) | 0.461585 ± 0.000639192 (W 0.00279053) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.525024 ± 0.00189017 (W 0.00141693) | 0.657969 ± 0.0012047 (W 0.00213589) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.98297 ± 0.00217581 (W 0.00235328) | 2.9923 ± 0.00441844 (W 0.00765866) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 3.07624 ± 0.00449502 (W 0.00154378) | 3.83962 ± 0.00989155 (W 0.0132924) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00934 ± 0.000156462 (W 3.98033e-05) | 0.017359 ± 0.000118462 (W 0.000111258) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.040079 ± 0.000545112 (W 0.000639399) | 0.069318 ± 7.82326e-05 (W 0.000989335) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.104617 ± 0.00123581 (W 0.000831616) | 0.156295 ± 0.00117399 (W 0.000351468) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.209584 ± 0.000857815 (W 0.00090912) | 0.278081 ± 0.000127671 (W 0.00118175) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 1.12301 ± 0.00310119 (W 0.00119495) | 1.20621 ± 0.00106902 (W 0.00151075) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 6.18047 ± 0.0280493 (W 0.00855714) | 6.52074 ± 0.030957 (W 0.00487131) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.581731 ± 0.00117361 (W 0.00141909) | 0.774656 ± 0.00049722 (W 0.00111164) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 19.1644 ± 0.0324907 (W 0.0163882) | 21.0525 ± 0.0125268 (W 0.0162164) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 19.7533 ± 0.107886 (W 0.0130324) | 19.9873 ± 0.0402765 (W 0.0263946) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.612611 ± 0.0018726 (W 0.0016359) | 0.616761 ± 0.00299945 (W 0.00123874) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021359 ± 0.00010504 (W 1.94242e-05) | 0.031169 ± 6.08276e-05 (W 8.08084e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022809 ± 0.000106927 (W 0.000800155) | 0.033039 ± 0.000173877 (W 0.000167869) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.086667 ± 0.00105194 (W 0.000146415) | 0.114667 ± 0.000254193 (W 0.000175375) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.088307 ± 0.000923635 (W 9.9364e-05) | 0.118116 ± 6.45781e-05 (W 0.000194441) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.219141 ± 0.000972605 (W 0.000915509) | 0.266289 ± 0.000356972 (W 0.00095826) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.24243 ± 0.00157535 (W 0.00111967) | 0.290901 ± 0.000263527 (W 0.000761092) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.451916 ± 0.00228801 (W 0.00141461) | 0.511104 ± 0.00336353 (W 0.00142441) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.509094 ± 0.00390764 (W 0.00131141) | 0.566232 ± 0.00408603 (W 0.0017596) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 2.26604 ± 0.00217922 (W 0.00305211) | 2.37365 ± 0.0120741 (W 0.002194) | - | · | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.56567 ± 0.00810393 (W 0.010171) | 2.67728 ± 0.00581977 (W 0.0031223) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1` | 14.0206 ± 0.0266748 (W 0.00823425) | 14.4824 ± 0.0774198 (W 0.0177295) | - | · | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 15.04 ± 0.0184552 (W 0.0113176) | 15.6019 ± 0.039314 (W 0.0138549) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.04686 ± 0.00274301 (W 0.00139337) | 1.20032 ± 0.00170481 (W 0.0018285) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.22427 ± 0.00293935 (W 0.00164115) | 1.43034 ± 0.00345573 (W 0.00276013) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 47.249 ± 0.106228 (W 0.0411547) | 45.6524 ± 0.0133227 (W 0.0222642) | - | · | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 49.5302 ± 0.0400809 (W 0.0226111) | 48.9797 ± 0.0308947 (W 0.0386015) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 21.0091 ± 0.0242207 (W 0.0194393) | 21.2062 ± 0.0408546 (W 0.00596766) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 21.0363 ± 0.057308 (W 0.0131909) | 21.6707 ± 0.051385 (W 0.0278786) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.654619 ± 0.00232932 (W 0.00151289) | 0.658449 ± 0.00297527 (W 0.00121744) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.657548 ± 0.000645219 (W 0.00200628) | 0.668858 ± 0.00207514 (W 0.00160825) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039418 ± 0.000146857 (W 8.71281e-05) | 0.078747 ± 7.15565e-05 (W 5.04014e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039559 ± 8.50314e-05 (W 0.000122492) | 0.078887 ± 8.7178e-05 (W 0.000722072) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143426 ± 2.77128e-05 (W 0.00112505) | 0.29801 ± 0.000422494 (W 0.000940028) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143655 ± 0.000557486 (W 0.000150723) | 0.298511 ± 0.000346717 (W 0.000949226) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.349009 ± 0.000620478 (W 0.00131752) | 0.689098 ± 0.00257123 (W 0.00109374) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.349868 ± 0.00078943 (W 0.00131169) | 0.688863 ± 0.00127301 (W 0.0016209) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.665068 ± 0.000921074 (W 0.00106557) | 1.3796 ± 0.00110686 (W 0.00168538) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.666258 ± 0.00113158 (W 0.00123331) | 1.37649 ± 0.00421129 (W 0.00202146) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.35776 ± 0.00866741 (W 0.00723903) | 7.3032 ± 0.0125614 (W 0.0350814) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.35612 ± 0.008059 (W 0.00346042) | 7.40193 ± 0.0478451 (W 0.0381982) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 21.201 ± 0.0346251 (W 0.0183355) | 45.6776 ± 0.109929 (W 0.0760974) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 21.2115 ± 0.00606998 (W 0.015733) | 45.7473 ± 0.153103 (W 0.0731685) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.789874 ± 0.00121882 (W 0.00206024) | 1.10941 ± 0.0019564 (W 0.00176442) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.788744 ± 0.000819321 (W 0.00187639) | 1.1104 ± 0.00157713 (W 0.00289734) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.4567 ± 0.029803 (W 0.00995121) | 28.4824 ± 0.0343122 (W 0.0352192) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.4838 ± 0.0180654 (W 0.0190032) | 28.5467 ± 0.0444662 (W 0.0462847) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.4295 ± 0.0507433 (W 0.0183103) | 32.4639 ± 0.0185602 (W 0.0686224) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.4608 ± 0.0342 (W 0.0405298) | 32.4988 ± 0.0570108 (W 0.0334796) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.838853 ± 0.00274511 (W 0.00498472) | 1.16168 ± 0.00184748 (W 0.00215393) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.835803 ± 0.00257754 (W 0.00382376) | 1.16043 ± 0.00131249 (W 0.00298749) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.099826 ± 9.90471e-05 (W 0.00075496) | 0.114667 ± 0.000277308 (W 0.000171558) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100877 ± 0.00157781 (W 0.000287373) | 0.115357 ± 0.00107646 (W 0.000115049) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.371168 ± 0.000192959 (W 0.00172898) | 0.447365 ± 0.00735978 (W 0.00243024) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.371538 ± 0.000863964 (W 0.000977124) | 0.466285 ± 0.00552658 (W 0.00431036) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.851063 ± 0.00118566 (W 0.000787572) | 1.30261 ± 0.00123304 (W 0.00229604) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.852332 ± 0.00145747 (W 0.000702558) | 1.30268 ± 0.00160023 (W 0.00182524) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.59803 ± 0.00878123 (W 0.00141131) | 2.06468 ± 0.0161186 (W 0.0085313) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.60218 ± 0.00919244 (W 0.00241868) | 2.07815 ± 0.0152757 (W 0.00520546) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.57676 ± 0.0103151 (W 0.0085843) | 10.8389 ± 0.0139048 (W 0.0235699) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.5799 ± 0.0224901 (W 0.00916679) | 10.8842 ± 0.0116118 (W 0.0230677) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 46.8989 ± 0.192186 (W 0.0737641) | 67.2836 ± 0.128674 (W 0.111889) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 47.134 ± 0.161391 (W 0.100576) | 67.2243 ± 0.125346 (W 0.143745) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.44505 ± 0.00447666 (W 0.00173503) | 1.6929 ± 0.00346082 (W 0.00360265) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.45035 ± 0.0044929 (W 0.00203638) | 1.69901 ± 0.00228636 (W 0.00583069) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 55.0577 ± 0.0884085 (W 0.0308546) | 56.5798 ± 0.0570346 (W 0.0606269) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 55.0105 ± 0.0931234 (W 0.0441659) | 56.7678 ± 0.0938422 (W 0.0485802) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 58.8983 ± 0.0927389 (W 0.0424856) | 60.7259 ± 0.0626385 (W 0.0407426) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 59.2191 ± 0.168764 (W 0.0245522) | 60.7983 ± 0.0512193 (W 0.0424157) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.51716 ± 0.0041311 (W 0.0048624) | 1.74242 ± 0.001272 (W 0.00236826) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.52001 ± 0.00127765 (W 0.00267617) | 1.74764 ± 0.0087229 (W 0.00196517) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.056508 ± 0.000315013 (W 0.000132073) | 0.069237 ± 0.0001455 (W 0.000640626) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056559 ± 0.000110123 (W 0.000120748) | 0.069838 ± 0.000504777 (W 0.000149219) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.190774 ± 0.000276104 (W 0.000921992) | 0.264291 ± 0.000285365 (W 0.000851143) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.190824 ± 0.000249065 (W 0.000154045) | 0.264831 ± 0.000671578 (W 0.000932006) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.423596 ± 0.00124175 (W 0.000910985) | 0.624431 ± 0.00107937 (W 0.00149392) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.424616 ± 0.00125861 (W 0.0010957) | 0.64009 ± 0.00124599 (W 0.00173866) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.785535 ± 0.00314215 (W 0.00130269) | 1.28907 ± 0.00339261 (W 0.00161968) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.786034 ± 0.000143841 (W 0.0010891) | 1.28766 ± 0.000920056 (W 0.0010538) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.93312 ± 0.00162109 (W 0.00302761) | 5.72526 ± 0.010575 (W 0.00249837) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 3.93555 ± 0.0108407 (W 0.00376336) | 5.74633 ± 0.0151967 (W 0.00727938) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 24.1626 ± 0.0835135 (W 0.0110332) | 30.9691 ± 0.101823 (W 0.0156396) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 24.2875 ± 0.0498117 (W 0.0199377) | 30.9291 ± 0.0470895 (W 0.0147324) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0093 ± 8.67583e-05 (W 5.19452e-05) | 0.009379 ± 8.20183e-05 (W 6.8719e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.012199 ± 0.000288722 (W 2.08638e-05) | 0.00939 ± 3.05505e-05 (W 6.14003e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.040939 ± 9.71253e-05 (W 0.000132873) | 0.042389 ± 0.00043589 (W 0.000105258) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.041079 ± 0.000121655 (W 4.50355e-05) | 0.042399 ± 0.000201743 (W 6.7751e-05) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.114996 ± 0.000208806 (W 0.00114406) | 0.118546 ± 0.000336165 (W 0.00114002) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.115637 ± 0.000202609 (W 0.000234681) | 0.118746 ± 0.000316118 (W 0.000147632) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.231132 ± 0.000332005 (W 0.000730765) | 0.238442 ± 0.000442482 (W 0.00103686) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.230353 ± 0.000557835 (W 0.00027506) | 0.238662 ± 0.000858739 (W 0.00152178) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 1.56277 ± 0.0129786 (W 0.00126905) | 1.54793 ± 0.0132914 (W 0.00134497) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 1.57673 ± 0.0124348 (W 0.00231485) | 1.54658 ± 0.00173352 (W 0.000893991) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 10.8763 ± 0.0462146 (W 0.0104685) | 10.8715 ± 0.00318624 (W 0.00413964) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 10.8699 ± 0.0282711 (W 0.0110064) | 10.8749 ± 0.00719374 (W 0.00787974) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.427507 ± 0.00129184 (W 0.000930208) | 0.431456 ± 0.00170048 (W 0.00125159) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.428036 ± 0.00184516 (W 0.00128447) | 0.431166 ± 0.000835737 (W 0.00159125) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.1179 ± 0.0142126 (W 0.0234032) | 24.0677 ± 0.0313233 (W 0.0311047) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.1479 ± 0.0295018 (W 0.0265537) | 24.0796 ± 0.00596096 (W 0.0198495) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-small: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

linalg-mid: Not applicable to this population's shapes and reported as skipped: `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `3b56d80ae1d19cfe6e06465ee77d20a20c0603f941b8c1e978abe1dc82082f3c`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-aocl/extern/upstream-faer --label evo2-small-aocl-j8583 --reps 5 --aa 3 --prime-ms 250 --threads 1 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T092511Z-evo2-small-aocl-j8583/`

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
- CPU sets: 1T -> `0`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 1T: min 2954578 kHz, mean 2975472.574 kHz, median 2975456.0 kHz; max 43 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 15697 sample(s))
</details>

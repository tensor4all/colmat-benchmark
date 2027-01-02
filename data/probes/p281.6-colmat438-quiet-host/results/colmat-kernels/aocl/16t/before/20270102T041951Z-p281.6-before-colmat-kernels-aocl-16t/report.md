# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T04:26:28.130845Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.21%, worst 237.41% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 71 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.82%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 2.08167e-05 (W 3.53553e-05) | 0.00513 ± 0.000211266 (W 0.000501598) | 0.00089 ± 1.52753e-05 (W 3.04959e-05) | 🔵 colmat 5.40× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` (marginal: spread 0.67 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0034 ± 0.000157162 (W 7.83211e-05) | 0.006569 ± 0.000207823 (W 0.000563384) | 0.00315 ± 5.7735e-05 (W 8.67756e-05) | 🔵 colmat 1.93× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00426 ± 4.72582e-05 (W 7.205e-05) | 0.01025 ± 0.00049 (W 0.000629206) | 0.00492 ± 4.98029e-05 (W 7.44997e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006659 ± 6.55515e-05 (W 0.000133507) | 0.01527 ± 0.000359073 (W 0.000494172) | 0.0094 ± 0.000294461 (W 0.000371539) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01473 ± 0.000689239 (W 0.000235608) | 0.021519 ± 0.00044859 (W 0.00043934) | 0.016049 ± 9.60902e-05 (W 0.000642694) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.98 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030179 ± 0.000386911 (W 0.000198434) | 0.347569 ± 0.00463686 (W 0.00893178) | 0.031319 ± 0.000251064 (W 0.000220522) | 🔵 colmat 11.52× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.088478 ± 0.000404904 (W 0.000287129) | 0.487934 ± 0.00361812 (W 0.0372265) | 0.088648 ± 0.00214196 (W 0.000569127) | 🔵 colmat 5.51× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.483965 ± 0.00320773 (W 0.00284512) | 0.794375 ± 0.00893457 (W 0.028381) | 0.415927 ± 0.0499884 (W 0.00302525) | 🔵 colmat 1.64× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.19489 ± 0.00319766 (W 0.00715425) | 1.94568 ± 0.0154831 (W 0.0456458) | 0.811964 ± 0.00740008 (W 0.00130646) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.47× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037389 ± 0.000514724 (W 0.00095429) | 0.207564 ± 0.000620336 (W 0.0031093) | 0.053109 ± 0.00206555 (W 0.000903868) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.069877 ± 0.000561106 (W 0.00151113) | 0.147506 ± 0.00356324 (W 0.0051144) | 0.071438 ± 0.000177305 (W 0.00081531) | 🔵 colmat 2.11× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.037409 ± 0.000127594 (W 0.00269797) | 0.160705 ± 0.000560119 (W 0.00481413) | 0.037468 ± 0.000582272 (W 0.000333282) | 🔵 colmat 4.30× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034939 ± 0.0007772 (W 0.00170109) | 0.047278 ± 0.00183856 (W 0.00154134) | 0.041609 ± 0.000195533 (W 0.000490989) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00103 ± 3.51188e-05 (W 5.85662e-05) | 0.00523 ± 0.000340735 (W 0.000455544) | 0.0009 ± 2.08167e-05 (W 3.33796e-05) | 🔵 colmat 5.08× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0035 ± 7.93725e-05 (W 0.000117721) | 0.00647 ± 0.000295229 (W 0.000382887) | 0.0031 ± 4.87545e-05 (W 4.76991e-05) | 🔵 colmat 1.85× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00429 ± 0.000126623 (W 0.000108891) | 0.011599 ± 0.000288387 (W 0.000475396) | 0.00498 ± 3.51188e-05 (W 7.10155e-05) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006349 ± 2.09841e-05 (W 0.0001555) | 0.014999 ± 0.000430387 (W 0.000712985) | 0.00905 ± 0.000261024 (W 0.000364776) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014409 ± 5.07642e-05 (W 0.000155719) | 0.02128 ± 0.000344602 (W 0.000453386) | 0.01613 ± 0.00018037 (W 0.000398924) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030429 ± 0.000299555 (W 0.000178241) | 0.347379 ± 0.00387198 (W 0.00581494) | 0.031079 ± 0.00114473 (W 0.000781684) | 🔵 colmat 11.42× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.086007 ± 0.000468637 (W 0.000300419) | 0.488405 ± 0.00205071 (W 0.00615634) | 0.088847 ± 0.00179769 (W 0.000430754) | 🔵 colmat 5.68× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.486694 ± 0.00195772 (W 0.00433871) | 0.795285 ± 0.00360223 (W 0.00785775) | 0.417707 ± 0.0458758 (W 0.0106508) | 🔵 colmat 1.63× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.19419 ± 0.00572676 (W 0.00956816) | 1.91336 ± 0.0151963 (W 0.0420647) | 0.838463 ± 0.0304518 (W 0.00301897) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028449 ± 0.000277789 (W 0.000125618) | 0.080397 ± 0.004605 (W 0.00234758) | 0.033239 ± 0.000631295 (W 0.000395765) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.091697 ± 0.0215842 (W 0.00243508) | 0.200303 ± 0.00763161 (W 0.0125888) | 0.124427 ± 0.00152584 (W 0.00179923) | 🔵 colmat 2.18× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.034639 ± 0.0473244 (W 0.0017313) | 0.048909 ± 0.000355092 (W 0.00150557) | 0.041638 ± 0.000208663 (W 0.000565988) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037619 ± 0.0217332 (W 0.00284627) | 0.156105 ± 0.00320595 (W 0.0159987) | 0.037539 ± 0.000213909 (W 0.000791707) | 🔵 colmat 4.15× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0031 ± 9.29157e-05 (W 3.937e-05) | 0.0033 ± 5.7735e-06 (W 3.03315e-05) | 0.00271 ± 1.73205e-05 (W 8.40833e-05) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.90 of the difference) | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00475 ± 0.000149601 (W 6.3334e-05) | 0.0123 ± 0.000206826 (W 0.000562315) | 0.00569 ± 2.08167e-05 (W 0.0001565) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00854 ± 0.000142945 (W 0.000123774) | 0.017709 ± 0.000567656 (W 0.000650996) | 0.011569 ± 0.000215361 (W 0.000380945) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01578 ± 7.16961e-05 (W 0.000167052) | 0.02154 ± 0.000207606 (W 0.000580287) | 0.019319 ± 0.000988049 (W 0.000505873) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044309 ± 5.97523e-05 (W 0.000262565) | 0.057749 ± 0.000248818 (W 0.000502749) | 0.055038 ± 0.000420357 (W 0.000573263) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.101337 ± 0.000347035 (W 0.000142029) | 0.402028 ± 0.00328531 (W 0.00904852) | 0.149405 ± 0.0016653 (W 0.00165143) | 🔵 colmat 3.97× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.569032 ± 0.00260006 (W 0.00330142) | 0.93509 ± 0.00440573 (W 0.00361764) | 0.390328 ± 0.00412888 (W 0.00188733) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.46× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.08971 ± 0.00496259 (W 0.00386875) | 1.15105 ± 0.153671 (W 0.127633) | 1.06764 ± 0.0233147 (W 0.0230552) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.16444 ± 0.0611756 (W 0.0755174) | 3.17012 ± 0.0300005 (W 0.0803919) | 3.37371 ± 0.0129263 (W 0.00891753) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109627 ± 0.00107869 (W 0.000376152) | 0.316351 ± 0.00193389 (W 0.00272684) | 0.139715 ± 0.00130582 (W 0.00131943) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.138715 ± 0.00133809 (W 0.00265869) | 0.271101 ± 0.0925338 (W 0.00402917) | 0.138385 ± 0.00134551 (W 0.00285733) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.098027 ± 0.000415251 (W 0.00117404) | 0.258732 ± 0.00733918 (W 0.010689) | 0.104687 ± 0.000483308 (W 0.000490872) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099517 ± 0.000144338 (W 0.00058204) | 0.115816 ± 0.00124981 (W 0.000896284) | 0.127196 ± 0.000805129 (W 0.00135221) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00313 ± 5.2915e-05 (W 5.94138e-05) | 0.00331 ± 1e-05 (W 2.53022e-05) | 0.00276 ± 4.68722e-05 (W 0.00011059) | 🔵 colmat 1.06× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00457 ± 0.000118462 (W 9.97206e-05) | 0.012369 ± 0.000193029 (W 0.000492038) | 0.00579 ± 3.21455e-05 (W 0.000172685) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00829 ± 7.54983e-05 (W 0.000127789) | 0.018009 ± 0.00028085 (W 0.00076462) | 0.01173 ± 0.000105357 (W 0.000283657) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015759 ± 0.000117189 (W 0.000148392) | 0.021839 ± 0.000294517 (W 0.000377235) | 0.019799 ± 0.00108705 (W 0.000274416) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042899 ± 0.000159615 (W 0.000205198) | 0.057908 ± 0.000980612 (W 0.000478435) | 0.055878 ± 0.000763741 (W 0.000651728) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099827 ± 0.000746458 (W 0.000392467) | 0.405558 ± 0.00850774 (W 0.0132997) | 0.148776 ± 0.00477898 (W 0.00100632) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.568352 ± 0.00185712 (W 0.00271219) | 0.933321 ± 0.00935523 (W 0.056788) | 0.381698 ± 0.00114527 (W 0.00127839) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.49× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.0916 ± 0.00168224 (W 0.00775808) | 1.28396 ± 0.0406999 (W 0.124032) | 1.07113 ± 0.0150305 (W 0.00371233) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.64 of the difference) | · | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.17655 ± 0.0361187 (W 0.0681561) | 3.13736 ± 0.0193597 (W 0.0444677) | 3.37761 ± 0.00724231 (W 0.0235331) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102037 ± 0.000825621 (W 0.000592368) | 1.98249 ± 0.0737241 (W 0.133719) | 0.125476 ± 0.0010001 (W 0.000885163) | 🔵 colmat 19.43× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.146165 ± 0.000651255 (W 0.00381551) | 0.33802 ± 0.00278672 (W 0.0109138) | 0.32529 ± 0.00956826 (W 0.00791198) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.099767 ± 0.000286182 (W 0.000975068) | 0.116707 ± 0.00130541 (W 0.00184119) | 0.127796 ± 0.000288444 (W 0.00105639) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097987 ± 0.000419404 (W 0.000471296) | 0.253632 ± 0.00592878 (W 0.00918717) | 0.104427 ± 0.00021166 (W 0.000569106) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 5.7735e-06 (W 2e-05) | 0.00457 ± 0.000382797 (W 0.000448498) | 0.00575 ± 7.2111e-05 (W 0.000182782) | 🔵 colmat 7.49× faster than `faer` | 🔵 colmat 9.43× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0034 ± 0.000122882 (W 8.63087e-05) | 0.00501 ± 0.000174738 (W 0.000370648) | 0.00579 ± 0.000151438 (W 0.000170468) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004079 ± 6.97161e-05 (W 0.000218729) | 0.00659 ± 0.000241109 (W 0.000641819) | 0.00756 ± 0.000393027 (W 0.00059145) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0048 ± 0.000138924 (W 6.30079e-05) | 0.01034 ± 0.0003005 (W 0.000477826) | 0.00846 ± 0.000110726 (W 0.000302581) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00873 ± 0.000122202 (W 0.000137813) | 0.02026 ± 0.000745008 (W 0.000631495) | 0.012549 ± 0.000262546 (W 0.000379306) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01731 ± 9.43416e-05 (W 0.000267367) | 0.386538 ± 0.00378299 (W 0.00906582) | 0.017919 ± 0.000257941 (W 0.000241887) | 🔵 colmat 22.33× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045069 ± 5.64535e-05 (W 0.000275446) | 0.64245 ± 0.00270474 (W 0.00348975) | 0.057248 ± 0.00033553 (W 0.000535705) | 🔵 colmat 14.25× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104377 ± 0.0008903 (W 0.000342239) | 0.759566 ± 0.14093 (W 0.0440378) | 0.142095 ± 0.00466694 (W 0.00185889) | 🔵 colmat 7.28× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.672339 ± 0.00307157 (W 0.00516504) | 1.15138 ± 0.00174841 (W 0.00519065) | 0.434896 ± 0.00128106 (W 0.00153022) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031869 ± 0.000306072 (W 0.000268738) | 0.198724 ± 0.00784271 (W 0.00295707) | 0.059228 ± 0.000938367 (W 0.000279159) | 🔵 colmat 6.24× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053069 ± 0.000166073 (W 0.000115924) | 0.080717 ± 0.00341212 (W 0.00303727) | 0.056748 ± 0.000178429 (W 0.000156908) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.018559 ± 0.000151461 (W 0.000327358) | 0.084787 ± 0.00230212 (W 0.00267819) | 0.02045 ± 0.00036795 (W 0.000465095) | 🔵 colmat 4.57× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02256 ± 0.000284312 (W 0.000255598) | 0.026349 ± 0.00139343 (W 0.00123202) | 0.02327 ± 0.000256691 (W 0.000557205) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.72 of the difference) | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 1e-05 (W 2.70185e-05) | 0.004919 ± 0.000179584 (W 0.000355781) | 0.00572 ± 7.76745e-05 (W 0.000446883) | 🔵 colmat 7.81× faster than `faer` | 🔵 colmat 9.08× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00322 ± 5.68624e-05 (W 6.22993e-05) | 0.00545 ± 0.00010504 (W 0.00054032) | 0.00585 ± 0.000417652 (W 0.000376869) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00397 ± 4.93288e-05 (W 8.8511e-05) | 0.00758 ± 0.000508262 (W 0.000502028) | 0.007219 ± 0.000156387 (W 0.000194921) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00481 ± 9.2376e-05 (W 0.000113886) | 0.010589 ± 0.000148314 (W 0.000549512) | 0.00825 ± 0.000234592 (W 0.00028183) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00851 ± 0.000100167 (W 8.07917e-05) | 0.019439 ± 0.00034951 (W 0.000542881) | 0.012399 ± 7.76745e-05 (W 0.000251478) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016099 ± 0.000111969 (W 0.00016457) | 0.394858 ± 0.00341821 (W 0.00736369) | 0.017819 ± 0.000366652 (W 0.000428999) | 🔵 colmat 24.53× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.043948 ± 0.000106397 (W 0.000276655) | 0.64412 ± 0.00102549 (W 0.00551415) | 0.057299 ± 0.000141599 (W 0.000275627) | 🔵 colmat 14.66× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104027 ± 0.000599842 (W 0.000404532) | 0.756146 ± 0.103224 (W 0.126477) | 0.138886 ± 0.00676822 (W 0.00097897) | 🔵 colmat 7.27× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.673549 ± 0.00403432 (W 0.00864954) | 1.155 ± 0.00376213 (W 0.00534789) | 0.433926 ± 0.0107583 (W 0.00339321) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.026939 ± 0.000615792 (W 0.000206517) | 0.486195 ± 0.0100922 (W 0.019825) | 0.037769 ± 0.000115846 (W 0.00056221) | 🔵 colmat 18.05× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.056958 ± 0.000297081 (W 0.000566973) | 0.073818 ± 0.00321982 (W 0.0100674) | 0.048959 ± 0.00135652 (W 0.000509493) | 🔵 colmat 1.30× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.02288 ± 0.000240146 (W 0.00046369) | 0.026859 ± 0.000717147 (W 0.000563578) | 0.02371 ± 0.000782803 (W 0.000347732) | 🔵 colmat 1.17× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01858 ± 0.000153157 (W 0.000426934) | 0.083807 ± 0.000354448 (W 0.00137242) | 0.019989 ± 0.000457092 (W 0.000360141) | 🔵 colmat 4.51× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00313 ± 0.000150622 (W 0.000113182) | 0.00504 ± 4.7648e-05 (W 0.000481019) | 0.00254 ± 6.80686e-05 (W 5.06952e-05) | 🔵 colmat 1.61× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00384 ± 0.000175594 (W 6.20484e-05) | 0.01026 ± 0.000109637 (W 0.000579015) | 0.003859 ± 8.50706e-05 (W 0.000113266) | 🔵 colmat 2.67× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00534 ± 7.54983e-05 (W 8.45352e-05) | 0.01703 ± 0.00030271 (W 0.000477789) | 0.00803 ± 0.000179602 (W 0.000242789) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00979 ± 7.63763e-05 (W 0.000144254) | 0.0212 ± 0.000375136 (W 0.000445549) | 0.0124 ± 5.45008e-05 (W 0.00024881) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023819 ± 0.000350856 (W 0.000236375) | 0.030369 ± 0.000226053 (W 0.000420036) | 0.025639 ± 0.000338674 (W 0.000461347) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051709 ± 0.000260832 (W 0.000221276) | 0.352889 ± 0.00306112 (W 0.00889836) | 0.054888 ± 0.000485631 (W 0.000639101) | 🔵 colmat 6.82× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.160855 ± 0.000210079 (W 0.000305336) | 0.553712 ± 0.00334471 (W 0.00301819) | 0.164535 ± 0.00236363 (W 0.000734162) | 🔵 colmat 3.44× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.669019 ± 0.00172919 (W 0.0025199) | 0.96965 ± 0.000780389 (W 0.0189531) | 0.999768 ± 0.00950104 (W 0.00474255) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.85776 ± 0.00371308 (W 0.00724076) | 2.51135 ± 0.00328709 (W 0.0122078) | 1.45866 ± 0.0293843 (W 0.0436432) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063938 ± 0.000210317 (W 0.00056716) | 0.30696 ± 0.00151725 (W 0.00276121) | 0.068308 ± 0.00175665 (W 0.00141095) | 🔵 colmat 4.80× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.79 of the difference) | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.070927 ± 0.000500866 (W 0.00124693) | 0.155525 ± 0.000525925 (W 0.00259057) | 0.097977 ± 0.00136588 (W 0.00137061) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.052788 ± 0.0001295 (W 0.000131032) | 0.177814 ± 0.00202724 (W 0.0163593) | 0.053308 ± 0.000402616 (W 0.000450501) | 🔵 colmat 3.37× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051868 ± 0.00759803 (W 0.000199134) | 0.061398 ± 0.00245687 (W 0.00143876) | 0.068918 ± 0.000137477 (W 0.000823086) | · | 🔵 colmat 1.33× faster than `lapack-aocl` (marginal: spread 0.77 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00262 ± 5.50757e-05 (W 6.62661e-05) | 0.00533 ± 0.000116762 (W 0.000326505) | 0.00258 ± 7.81025e-05 (W 7.66159e-05) | 🔵 colmat 2.03× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00379 ± 0.000147422 (W 0.000202539) | 0.00996 ± 0.000196571 (W 0.000359316) | 0.00385 ± 6.55744e-05 (W 9.70567e-05) | 🔵 colmat 2.63× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00526 ± 9.50438e-05 (W 3.27109e-05) | 0.01648 ± 0.000140358 (W 0.000559732) | 0.0082 ± 0.000307978 (W 0.0001629) | 🔵 colmat 3.13× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.009749 ± 6.89952e-05 (W 0.000136536) | 0.021219 ± 0.000200973 (W 0.000536662) | 0.0126 ± 0.000164986 (W 0.000348311) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02314 ± 0.000198411 (W 0.00021312) | 0.032189 ± 0.0356699 (W 0.0240221) | 0.025679 ± 0.000205508 (W 0.000356789) | · | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051199 ± 0.000254952 (W 6.14345e-05) | 0.355269 ± 0.00244003 (W 0.00814555) | 0.054528 ± 0.000320832 (W 0.00044624) | 🔵 colmat 6.94× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.157585 ± 0.000410528 (W 0.000276315) | 0.552573 ± 0.00107538 (W 0.004527) | 0.163005 ± 0.00035019 (W 0.00126075) | 🔵 colmat 3.51× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.668409 ± 0.00233251 (W 0.00363262) | 0.97014 ± 0.0131007 (W 0.0322511) | 0.993618 ± 0.189762 (W 0.00431485) | 🔵 colmat 1.45× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.85704 ± 0.000150932 (W 0.00968819) | 2.51165 ± 0.00460736 (W 0.0102047) | 1.49545 ± 0.0169845 (W 0.0461933) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.24× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.058858 ± 0.000502693 (W 0.00053566) | 0.96275 ± 0.028246 (W 0.0458945) | 0.053538 ± 0.000907028 (W 0.000495756) | 🔵 colmat 16.36× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074168 ± 0.000837676 (W 0.00156756) | 0.198164 ± 0.00392218 (W 0.0096402) | 0.145625 ± 0.000972379 (W 0.000807723) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.051948 ± 0.000434856 (W 0.000328514) | 0.061748 ± 0.00241711 (W 0.00156244) | 0.068368 ± 0.000673573 (W 0.00145458) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052748 ± 0.000102632 (W 0.000279103) | 0.176994 ± 0.000988271 (W 0.0141088) | 0.052178 ± 0.000492443 (W 0.0014679) | 🔵 colmat 3.36× faster than `faer` | · |  |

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
- measured binary SHA-256: `5a3db6dbe780ab263fb86e5957edcb29df63b2726deb8927f035080a068e7c13`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-aocl-16t --job-id 10957 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T041951Z-p281.6-before-colmat-kernels-aocl-16t/`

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
  - 16T: min 2000000 kHz, mean 2959337.033 kHz, median 2972201.0 kHz; max 56.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1123 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (31 sample(s) across 8 cell(s); recorded; run kept).**
</details>

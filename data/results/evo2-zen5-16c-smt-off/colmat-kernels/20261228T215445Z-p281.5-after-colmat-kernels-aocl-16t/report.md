# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T22:01:37.660342Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.79%, worst 560.01% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 57 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.70%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001389 ± 2.51064e-05 (W 2.4499e-05) | 0.00535 ± 0.000515073 (W 0.000608876) | 0.00092 ± 1.73205e-05 (W 3.20936e-05) | 🔵 colmat 3.85× faster than `faer` | 🔴 colmat 1.51× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003009 ± 3.06649e-05 (W 0.000145757) | 0.00655 ± 0.000530896 (W 0.000529378) | 0.00335 ± 7.57188e-05 (W 5.12835e-05) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00595 ± 2.46374e-05 (W 0.00013244) | 0.01025 ± 0.000738986 (W 0.000606084) | 0.00508 ± 7.23418e-05 (W 9.34088e-05) | 🔵 colmat 1.72× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00795 ± 0.000108167 (W 0.000196057) | 0.015039 ± 0.000455474 (W 0.000283507) | 0.00967 ± 8.68159e-05 (W 0.000556534) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01557 ± 0.000152317 (W 0.000227465) | 0.021689 ± 9.11062e-05 (W 0.000490003) | 0.016849 ± 0.000130155 (W 0.000463124) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030449 ± 0.000102144 (W 0.000205061) | 0.343179 ± 0.00340401 (W 0.003987) | 0.032869 ± 0.000760022 (W 0.000192354) | 🔵 colmat 11.27× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.63 of the difference) |  |
| `gemm/384x384x384/b1` | 0.089028 ± 0.000105453 (W 0.000282878) | 0.489625 ± 0.0029945 (W 0.00456774) | 0.094387 ± 0.00393159 (W 0.00166326) | 🔵 colmat 5.50× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.486835 ± 0.00219682 (W 0.0050623) | 0.798275 ± 0.00297463 (W 0.00522795) | 0.428567 ± 0.00135794 (W 0.00251534) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.37692 ± 0.0400229 (W 0.0404476) | 1.93852 ± 0.00461246 (W 0.0274458) | 0.854403 ± 0.0111782 (W 0.0438783) | 🔵 colmat 1.41× faster than `faer` | 🔴 colmat 1.61× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037398 ± 0.000326798 (W 0.000408318) | 0.207823 ± 0.00220187 (W 0.00316308) | 0.053299 ± 0.000309549 (W 0.000503919) | 🔵 colmat 5.56× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.071088 ± 0.00133226 (W 0.00191106) | 0.149206 ± 0.00073291 (W 0.00147196) | 0.072057 ± 0.000196741 (W 0.00103669) | 🔵 colmat 2.10× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.038768 ± 0.000290001 (W 0.00269214) | 0.158735 ± 0.00108006 (W 0.0165567) | 0.037719 ± 0.000231805 (W 0.000375673) | 🔵 colmat 4.09× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038029 ± 0.00172645 (W 0.00201708) | 0.048479 ± 0.000102211 (W 0.0013103) | 0.041229 ± 0.000115036 (W 0.000348688) | 🔵 colmat 1.27× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 3.51188e-05 (W 1.73205e-05) | 0.00529 ± 0.000200083 (W 0.000445927) | 0.00091 ± 1e-05 (W 2.91548e-05) | 🔵 colmat 3.75× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00315 ± 1.52753e-05 (W 2.81283e-05) | 0.00644 ± 0.000669029 (W 0.000714937) | 0.00328 ± 4.3589e-05 (W 3.74727e-05) | 🔵 colmat 2.04× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006069 ± 6.09945e-05 (W 0.00013554) | 0.01114 ± 0.000323934 (W 0.000591271) | 0.005099 ± 2.95014e-05 (W 0.000131035) | 🔵 colmat 1.84× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0079 ± 0.000145145 (W 0.000140869) | 0.0143 ± 0.000441928 (W 0.00040807) | 0.00941 ± 7.05006e-05 (W 0.000377827) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01478 ± 0.000117898 (W 0.000145998) | 0.02152 ± 0.000264172 (W 0.000490366) | 0.01703 ± 0.000226297 (W 0.000335534) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030299 ± 4.50925e-05 (W 0.0002955) | 0.345409 ± 0.00138048 (W 0.00363736) | 0.032309 ± 0.000350048 (W 0.000335082) | 🔵 colmat 11.40× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.085988 ± 0.000251854 (W 0.000211434) | 0.489155 ± 0.00308725 (W 0.00298426) | 0.093237 ± 0.000915114 (W 0.000522752) | 🔵 colmat 5.69× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.484384 ± 0.00171069 (W 0.00386571) | 0.799635 ± 0.00261366 (W 0.0311259) | 0.429356 ± 0.00219515 (W 0.00303925) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.13× slower than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.35282 ± 0.0253902 (W 0.0387134) | 1.93096 ± 0.00829199 (W 0.0475947) | 0.831023 ± 0.00687366 (W 0.00396991) | 🔵 colmat 1.43× faster than `faer` | 🔴 colmat 1.63× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.029119 ± 0.000304357 (W 0.000154758) | 0.078957 ± 0.00169389 (W 0.00133269) | 0.032429 ± 0.000774687 (W 0.000448568) | 🔵 colmat 2.71× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.074207 ± 0.00109007 (W 0.00107076) | 0.194204 ± 0.00537008 (W 0.0086054) | 0.121826 ± 0.000659553 (W 0.00172293) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.034848 ± 0.00031109 (W 0.00129356) | 0.048048 ± 0.000534619 (W 0.00149489) | 0.041959 ± 0.000371735 (W 0.000327291) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038699 ± 0.0574189 (W 0.00406441) | 0.160295 ± 0.00207805 (W 0.0146174) | 0.037779 ± 0.000107858 (W 0.00071165) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0021 ± 1.52753e-05 (W 3.89641e-05) | 0.0033 ± 2.08167e-05 (W 2.48998e-05) | 0.00287 ± 5.19615e-05 (W 7.32803e-05) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.005799 ± 4.14769e-05 (W 0.000141687) | 0.01224 ± 0.000180093 (W 0.000403938) | 0.00591 ± 3.51188e-05 (W 0.000862025) | 🔵 colmat 2.11× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00957 ± 8.5967e-05 (W 0.000260469) | 0.017959 ± 0.000737625 (W 0.000843585) | 0.01226 ± 0.000388931 (W 0.000335649) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01655 ± 4.04145e-05 (W 0.000208682) | 0.02195 ± 0.0003905 (W 0.000388727) | 0.019839 ± 0.000137588 (W 0.000358553) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045139 ± 0.000190596 (W 0.000161088) | 0.057829 ± 0.00053809 (W 0.000664131) | 0.056358 ± 0.000205994 (W 0.000580515) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.099737 ± 0.000804674 (W 0.000547494) | 0.390768 ± 0.00578243 (W 0.0265218) | 0.150885 ± 0.000750555 (W 0.00140425) | 🔵 colmat 3.92× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.654439 ± 0.0235436 (W 0.0210213) | 0.93461 ± 0.00262092 (W 0.0241574) | 0.388237 ± 0.00323773 (W 0.00190537) | 🔵 colmat 1.43× faster than `faer` | 🔴 colmat 1.69× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.16109 ± 0.00264051 (W 0.0103512) | 1.2842 ± 0.104035 (W 0.110268) | 1.0981 ± 0.00653877 (W 0.00350453) | · | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.18548 ± 0.0412025 (W 0.0687744) | 3.12762 ± 0.0122866 (W 0.0903925) | 3.33128 ± 0.000186083 (W 0.00445807) | · | · |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111306 ± 0.000584175 (W 0.000731253) | 0.31553 ± 0.00352326 (W 0.00389252) | 0.141136 ± 0.000875462 (W 0.00150685) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.138346 ± 0.000460703 (W 0.00271954) | 0.270282 ± 0.000845943 (W 0.00306977) | 0.139536 ± 0.00176105 (W 0.00163927) | 🔵 colmat 1.95× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.103737 ± 0.000478574 (W 0.000619157) | 0.250642 ± 0.0157924 (W 0.00789236) | 0.105186 ± 0.000802503 (W 0.000902863) | 🔵 colmat 2.42× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100377 ± 0.000115326 (W 0.000515279) | 0.117337 ± 0.00165765 (W 0.00196227) | 0.126856 ± 0.00101796 (W 0.000887429) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00217 ± 4.04145e-05 (W 4.9295e-05) | 0.00331 ± 0 (W 2.49439e-05) | 0.00282 ± 2.3094e-05 (W 5.80517e-05) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00613 ± 4.50925e-05 (W 0.000134284) | 0.01243 ± 0.000110485 (W 0.000387532) | 0.005929 ± 5.57704e-05 (W 0.000146526) | 🔵 colmat 2.03× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00914 ± 0.000228546 (W 0.000224047) | 0.01755 ± 0.00051331 (W 0.000358996) | 0.01268 ± 0.000500033 (W 0.000181605) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016109 ± 0.000146186 (W 0.000254416) | 0.021929 ± 0.000167033 (W 0.000527772) | 0.019989 ± 0.000174319 (W 0.000409462) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043778 ± 0.000262222 (W 0.000413386) | 0.058129 ± 0.000768412 (W 0.00066283) | 0.056269 ± 0.000753525 (W 0.000487694) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.098957 ± 0.000327872 (W 0.000276767) | 0.401307 ± 0.0202332 (W 0.0051811) | 0.150105 ± 0.000546474 (W 0.00203592) | 🔵 colmat 4.06× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.658639 ± 0.0012131 (W 0.00537584) | 0.934121 ± 0.00363719 (W 0.0092703) | 0.386678 ± 0.00154782 (W 0.00225597) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.70× slower than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.16363 ± 0.0035787 (W 0.014939) | 1.13745 ± 0.0920985 (W 0.0857716) | 1.09479 ± 0.001989 (W 0.00344552) | · | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.10081 ± 0.0567473 (W 0.0708679) | 3.15992 ± 0.0381396 (W 0.0387924) | 3.34014 ± 0.00373104 (W 0.00454937) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101277 ± 0.000584494 (W 0.000635354) | 1.86118 ± 0.021559 (W 0.0515105) | 0.122406 ± 0.00298701 (W 0.00119154) | 🔵 colmat 18.38× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.145345 ± 0.000674337 (W 0.00374907) | 0.337999 ± 0.0012555 (W 0.00441429) | 0.322249 ± 0.0043485 (W 0.00683141) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.100257 ± 0.000387427 (W 0.00107034) | 0.116907 ± 0.000121327 (W 0.00186625) | 0.126896 ± 0.001875 (W 0.000642518) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.103707 ± 0.000256788 (W 0.000801958) | 0.258592 ± 0.00303923 (W 0.0127715) | 0.105737 ± 0.000635096 (W 0.00074152) | 🔵 colmat 2.49× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 5.7735e-06 (W 2.16795e-05) | 0.00526 ± 0.000355106 (W 0.000277615) | 0.00655 ± 0.000200083 (W 0.000213713) | 🔵 colmat 8.35× faster than `faer` | 🔵 colmat 10.40× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0024 ± 7.02377e-05 (W 0.000121655) | 0.00555 ± 0.000622174 (W 0.000475505) | 0.007129 ± 0.000138924 (W 0.000305551) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00448 ± 3.78594e-05 (W 0.00011606) | 0.00686 ± 0.000647791 (W 0.000771186) | 0.008139 ± 0.000279446 (W 0.00037652) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0073 ± 0.000266521 (W 0.000194693) | 0.010059 ± 0.000528867 (W 0.000506868) | 0.009119 ± 0.000316765 (W 0.000332826) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00911 ± 5.7735e-06 (W 0.000134407) | 0.020429 ± 0.0625568 (W 0.00150259) | 0.01313 ± 7.37111e-05 (W 0.000303923) | · | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01792 ± 0.000172502 (W 0.000165561) | 0.395497 ± 0.00214345 (W 0.0111668) | 0.018759 ± 0.000201329 (W 0.000327022) | 🔵 colmat 22.07× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045528 ± 0.000109697 (W 0.000207849) | 0.640829 ± 0.00288111 (W 0.00417215) | 0.057688 ± 0.000110077 (W 0.000205499) | 🔵 colmat 14.08× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.105187 ± 0.000325167 (W 0.00041451) | 0.831823 ± 0.100477 (W 0.17119) | 0.134696 ± 0.000625167 (W 0.00162717) | 🔵 colmat 7.91× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.675829 ± 0.00149049 (W 0.00386564) | 1.15447 ± 0.00305681 (W 0.00763363) | 0.437986 ± 0.00383256 (W 0.00201035) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031369 ± 0.000210713 (W 0.000252923) | 0.198034 ± 0.000474226 (W 0.00410467) | 0.060078 ± 0.00576465 (W 0.000595873) | 🔵 colmat 6.31× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.053348 ± 0.000213417 (W 0.00020511) | 0.085267 ± 0.000985021 (W 0.00374745) | 0.057129 ± 0.000392671 (W 0.00025014) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.01958 ± 0.00039145 (W 0.000507803) | 0.084327 ± 0.000951226 (W 0.00185582) | 0.021 ± 0.000271036 (W 0.000409217) | 🔵 colmat 4.31× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023169 ± 0.000104083 (W 0.000251814) | 0.026329 ± 0.000635555 (W 0.00113056) | 0.023969 ± 0.000542998 (W 0.000636008) | 🔵 colmat 1.14× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1e-05 (W 2.60768e-05) | 0.00522 ± 0.000176353 (W 0.000431686) | 0.00658 ± 0.000132791 (W 0.00021814) | 🔵 colmat 8.16× faster than `faer` | 🔵 colmat 10.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0024 ± 2.08167e-05 (W 8.50294e-05) | 0.0049 ± 3.56417e-05 (W 0.00046837) | 0.00696 ± 0.000169766 (W 0.000298505) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00328 ± 4.93288e-05 (W 3.36155e-05) | 0.007009 ± 0.000413872 (W 0.000422535) | 0.00792 ± 8.544e-05 (W 0.000225063) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00606 ± 0.000149778 (W 0.000190369) | 0.010549 ± 0.000395576 (W 0.000668552) | 0.00895 ± 0.000187705 (W 0.000400057) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00893 ± 0.000132035 (W 8.6794e-05) | 0.020309 ± 0.000789171 (W 0.000420631) | 0.01314 ± 0.000427758 (W 0.000456107) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016669 ± 0.000145041 (W 0.000152736) | 0.393318 ± 0.00230741 (W 0.00850344) | 0.01887 ± 0.000252627 (W 0.000279454) | 🔵 colmat 23.60× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044229 ± 0.000251661 (W 0.000212366) | 0.643389 ± 0.000432732 (W 0.00369193) | 0.058108 ± 0.000334066 (W 0.000857875) | 🔵 colmat 14.55× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 0.104817 ± 0.000291491 (W 0.000432371) | 0.815284 ± 0.114877 (W 0.0773277) | 0.138096 ± 0.00352679 (W 0.00154531) | 🔵 colmat 7.78× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.678328 ± 0.00524619 (W 0.00517525) | 1.15168 ± 0.00439851 (W 0.283885) | 0.435777 ± 0.0025213 (W 0.0018195) | 🔵 colmat 1.70× faster than `faer` | 🔴 colmat 1.56× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027189 ± 1e-05 (W 0.000215586) | 0.495785 ± 0.0231597 (W 0.0270868) | 0.038389 ± 9.45533e-05 (W 0.000576182) | 🔵 colmat 18.23× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053058 ± 0.00286904 (W 0.000407836) | 0.069818 ± 0.000553263 (W 0.0037515) | 0.051578 ± 0.00380403 (W 0.00076809) | 🔵 colmat 1.32× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.0231 ± 0.000381799 (W 0.000270043) | 0.02628 ± 0.00024609 (W 0.000803187) | 0.024059 ± 0.000301143 (W 0.000292144) | 🔵 colmat 1.14× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01932 ± 0.000128829 (W 0.000403012) | 0.082288 ± 0.000880318 (W 0.00239051) | 0.021059 ± 0.000252151 (W 0.000176758) | 🔵 colmat 4.26× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00206 ± 7.0946e-05 (W 3.08221e-05) | 0.005239 ± 5.74485e-05 (W 0.000525916) | 0.00263 ± 1.73205e-05 (W 7.79051e-05) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00481 ± 2.08167e-05 (W 2.99533e-05) | 0.01016 ± 0.000126057 (W 0.000321775) | 0.00394 ± 3.51188e-05 (W 8.87592e-05) | 🔵 colmat 2.11× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00947 ± 2.5697e-05 (W 0.000176418) | 0.01751 ± 0.000739279 (W 0.000219183) | 0.00935 ± 0.000328309 (W 0.000273301) | 🔵 colmat 1.85× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010499 ± 6.97878e-05 (W 0.000189869) | 0.02144 ± 0.000318214 (W 0.000358691) | 0.013399 ± 6.09945e-05 (W 0.000406288) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024379 ± 0.000101489 (W 0.000245357) | 0.030809 ± 0.000700024 (W 0.000486385) | 0.026389 ± 0.000245153 (W 0.000299466) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.052059 ± 0.000150489 (W 0.00022687) | 0.349888 ± 0.0294686 (W 0.00722119) | 0.054828 ± 0.00183963 (W 0.000299216) | 🔵 colmat 6.72× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.161645 ± 0.00221784 (W 0.00138592) | 0.550923 ± 0.00107654 (W 0.00352803) | 0.162714 ± 0.000126729 (W 0.000929231) | 🔵 colmat 3.41× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.670609 ± 0.00204512 (W 0.00438808) | 0.970979 ± 0.00712261 (W 0.00498174) | 1.00109 ± 0.00992987 (W 0.00247806) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.9422 ± 0.0411472 (W 0.00617561) | 2.50182 ± 0.0164479 (W 0.12188) | 1.53592 ± 0.154481 (W 0.040521) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064648 ± 3.61985e-05 (W 0.000450287) | 0.30635 ± 0.00373401 (W 0.00288022) | 0.069237 ± 0.00113204 (W 0.000544745) | 🔵 colmat 4.74× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.071548 ± 0.000501488 (W 0.00124854) | 0.154795 ± 0.00153314 (W 0.00267997) | 0.101157 ± 0.00129825 (W 0.00198895) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.053528 ± 0.000457187 (W 0.000177029) | 0.178114 ± 0.0176751 (W 0.00616515) | 0.053308 ± 0.00030315 (W 0.000629196) | 🔵 colmat 3.33× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052339 ± 0.00103886 (W 0.000181739) | 0.062148 ± 0.000673226 (W 0.000921374) | 0.068468 ± 0.000415632 (W 0.00126822) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00172 ± 3.05505e-05 (W 3.03315e-05) | 0.00522 ± 0.000459805 (W 0.000405843) | 0.002749 ± 6.56531e-05 (W 8.69322e-05) | 🔵 colmat 3.03× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0037 ± 4.72582e-05 (W 4.7225e-05) | 0.00925 ± 0.000276948 (W 0.000615253) | 0.003939 ± 2.00083e-05 (W 4.05857e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006819 ± 5.95007e-05 (W 0.000147235) | 0.01714 ± 0.000457504 (W 0.000519458) | 0.00913 ± 9.0185e-05 (W 0.000212827) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01049 ± 0.00010583 (W 0.000202661) | 0.02151 ± 0.000103346 (W 0.000538275) | 0.013459 ± 9.16515e-05 (W 0.000292353) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023739 ± 0.000326037 (W 0.000201731) | 0.030609 ± 0.000467654 (W 0.00057119) | 0.0264 ± 1.70392e-05 (W 0.000284324) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.052148 ± 0.000364737 (W 0.000233838) | 0.351349 ± 0.00297977 (W 0.00882449) | 0.056569 ± 0.00131936 (W 0.00122128) | 🔵 colmat 6.74× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.158695 ± 0.00053 (W 0.00108353) | 0.551442 ± 0.000950109 (W 0.00212172) | 0.164375 ± 0.00229674 (W 0.000649561) | 🔵 colmat 3.47× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.668699 ± 0.00112722 (W 0.00442179) | 0.976419 ± 0.03617 (W 0.0626154) | 1.00656 ± 0.00376193 (W 0.00700305) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.91379 ± 0.0287182 (W 0.0342245) | 2.50492 ± 0.0111439 (W 0.0709338) | 1.47775 ± 0.0529509 (W 0.027584) | 🔵 colmat 1.31× faster than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059678 ± 0.000325115 (W 0.000501488) | 0.898961 ± 0.0192829 (W 0.0503306) | 0.054329 ± 0.175647 (W 0.000236977) | 🔵 colmat 15.06× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.075177 ± 0.000132616 (W 0.00152239) | 0.194554 ± 0.00634549 (W 0.0107744) | 0.141736 ± 0.000145717 (W 0.00112377) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052149 ± 0.000254925 (W 0.000218392) | 0.062048 ± 0.000630582 (W 0.00192761) | 0.069028 ± 0.000434089 (W 0.000975894) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053128 ± 0.000528488 (W 0.000220343) | 0.175914 ± 0.00206458 (W 0.0126991) | 0.053248 ± 3.66106e-05 (W 0.000302558) | 🔵 colmat 3.31× faster than `faer` | · |  |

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
- measured binary SHA-256: `9b4cdf6c92597eb86caf641bfde2089e0f2747ea16daef367334c312f93410c8`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-aocl-16t --job-id 8740 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T215445Z-p281.5-after-colmat-kernels-aocl-16t/`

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
  - 16T: min 2000000 kHz, mean 2956693.791 kHz, median 2971977.0 kHz; max 56.125 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1129 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (46 sample(s) across 9 cell(s); recorded; run kept).**
</details>

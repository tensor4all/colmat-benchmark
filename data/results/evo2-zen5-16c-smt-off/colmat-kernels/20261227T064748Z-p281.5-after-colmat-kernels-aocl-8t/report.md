# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:53:51.408985Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.20%, worst 87.48% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 44 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.90%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00125 ± 2.3094e-05 (W 3.34664e-05) | 0.00234 ± 8.5049e-05 (W 0.000106066) | 0.00089 ± 0 (W 3.28055e-05) | 🔵 colmat 1.87× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00271 ± 4.72582e-05 (W 0.000131415) | 0.00462 ± 0.000130512 (W 0.000124873) | 0.00326 ± 2.08167e-05 (W 0.000146875) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004 ± 3.46458e-05 (W 2.79285e-05) | 0.00876 ± 0.000134536 (W 0.000187537) | 0.005 ± 7.50555e-05 (W 8.14248e-05) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00764 ± 4.45758e-05 (W 4.65833e-05) | 0.068878 ± 0.0172125 (W 0.0152105) | 0.008909 ± 3.46458e-05 (W 9.04782e-05) | 🔵 colmat 9.02× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021319 ± 0.000110907 (W 9.3254e-05) | 0.122956 ± 0.00318042 (W 0.00478743) | 0.02162 ± 4.04145e-05 (W 0.00012552) | 🔵 colmat 5.77× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052249 ± 7.25971e-05 (W 0.000147137) | 0.153905 ± 0.00601007 (W 0.0318683) | 0.052518 ± 0.00297137 (W 0.000206809) | 🔵 colmat 2.95× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.160825 ± 0.000853366 (W 0.00123395) | 0.242442 ± 0.000490136 (W 0.00320525) | 0.161325 ± 0.00388 (W 0.00123749) | 🔵 colmat 1.51× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.418717 ± 0.00410929 (W 0.00325286) | 0.469985 ± 0.0031741 (W 0.0110361) | 0.650719 ± 0.00861589 (W 0.00834305) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.33625 ± 0.0019194 (W 0.00363745) | 1.34011 ± 0.00139576 (W 0.00458413) | 1.5769 ± 0.144428 (W 0.00175237) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.069038 ± 0.000463012 (W 0.000320595) | 0.188424 ± 0.000891142 (W 0.000986788) | 0.072458 ± 0.00104231 (W 0.00102216) | 🔵 colmat 2.73× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.138665 ± 0.0155296 (W 0.000782132) | 0.140186 ± 0.00133314 (W 0.00119558) | 0.139966 ± 0.00234995 (W 0.0147906) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.050888 ± 0.000544433 (W 0.000742849) | 0.094077 ± 0.00582068 (W 0.00593552) | 0.051299 ± 0.000495719 (W 0.000157042) | 🔵 colmat 1.85× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052668 ± 8.93141e-05 (W 7.45802e-05) | 0.075448 ± 0.000169608 (W 0.000336146) | 0.063488 ± 0.000273191 (W 0.000420535) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00128 ± 1.52753e-05 (W 2.34521e-05) | 0.00232 ± 0.000116477 (W 0.000103654) | 0.00088 ± 5.7735e-06 (W 2.88097e-05) | 🔵 colmat 1.81× faster than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00293 ± 2.08167e-05 (W 3.42053e-05) | 0.004679 ± 1.70392e-05 (W 0.000138413) | 0.00319 ± 8.14453e-05 (W 7.32612e-05) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00389 ± 3.21455e-05 (W 3.49285e-05) | 0.0095 ± 3.51188e-05 (W 0.000115945) | 0.004949 ± 6.1403e-05 (W 6.96434e-05) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00833 ± 7.02377e-05 (W 6.37966e-05) | 0.070508 ± 0.000860849 (W 0.013288) | 0.009 ± 0.000159478 (W 0.000117861) | 🔵 colmat 8.46× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022909 ± 2.0502e-05 (W 5.06873e-05) | 0.122306 ± 0.00132323 (W 0.00218065) | 0.021699 ± 0.000111505 (W 9.00628e-05) | 🔵 colmat 5.34× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.051659 ± 0.000706038 (W 0.000112727) | 0.146525 ± 0.00190229 (W 0.0298489) | 0.053728 ± 0.00151282 (W 0.00022198) | 🔵 colmat 2.84× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.167565 ± 0.000458934 (W 0.00146993) | 0.242883 ± 0.000858278 (W 0.00293673) | 0.160375 ± 0.00276566 (W 0.000283637) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.415337 ± 0.000828312 (W 0.00392532) | 0.470826 ± 0.00847396 (W 0.0140149) | 0.635591 ± 0.0171652 (W 0.010257) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.33698 ± 0.00668495 (W 0.00456562) | 1.34336 ± 0.00237243 (W 0.0066278) | 1.55603 ± 0.0137903 (W 0.00201099) | · | 🔵 colmat 1.16× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.053028 ± 7.50555e-05 (W 0.000234726) | 0.740697 ± 0.00326202 (W 0.00887097) | 0.054998 ± 0.000351046 (W 0.000970012) | 🔵 colmat 13.97× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.139245 ± 0.00560966 (W 0.00126425) | 0.167125 ± 0.0141503 (W 0.0123824) | 0.170835 ± 0.00240069 (W 0.00172848) | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052739 ± 0.00011537 (W 8.46711e-05) | 0.075478 ± 0.000297725 (W 0.00115937) | 0.063698 ± 0.000540956 (W 0.000816499) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.050279 ± 0.000265174 (W 0.000121845) | 0.094737 ± 0.000207926 (W 0.00446062) | 0.051239 ± 0.000421308 (W 0.000212749) | 🔵 colmat 1.88× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00191 ± 4.58258e-05 (W 2.79285e-05) | 0.00328 ± 1.52753e-05 (W 2.72433e-05) | 0.00283 ± 6.245e-05 (W 9.92431e-05) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00429 ± 3.51188e-05 (W 3.49314e-05) | 0.01043 ± 0.000117189 (W 0.000114277) | 0.00574 ± 1.52753e-05 (W 0.000131553) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.011359 ± 4.56107e-05 (W 5.22044e-05) | 0.015089 ± 7.0406e-05 (W 0.000176302) | 0.0127 ± 0.000115976 (W 0.000103404) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025459 ± 0.000130512 (W 4.37858e-05) | 0.063538 ± 0.00100861 (W 0.00579232) | 0.028669 ± 9.41293e-05 (W 0.000187537) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.078658 ± 0.000268571 (W 8.9545e-05) | 0.114857 ± 0.00155259 (W 0.00304792) | 0.085097 ± 0.000369387 (W 0.000932409) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.186614 ± 0.000634158 (W 0.00113113) | 0.222053 ± 0.000212211 (W 0.00316573) | 0.258142 ± 0.00230932 (W 0.00103979) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63199 ± 0.00212669 (W 0.00460154) | 0.630771 ± 0.00216455 (W 0.00234908) | 0.681548 ± 0.00589678 (W 0.00175765) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49799 ± 0.00081 (W 0.00462296) | 1.50128 ± 0.00381484 (W 0.00327203) | 1.9843 ± 0.00227385 (W 0.00470749) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02273 ± 0.0035336 (W 0.00547908) | 5.02351 ± 0.0045178 (W 0.00548837) | 6.5706 ± 0.0105114 (W 0.00267631) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.219433 ± 0.000956399 (W 0.00100408) | 0.288741 ± 0.000790021 (W 0.00166433) | 0.237303 ± 0.00551639 (W 0.000889352) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.31427 ± 0.00165959 (W 0.02642) | 0.288571 ± 0.0192109 (W 0.001674) | 0.31659 ± 0.00386521 (W 0.0198236) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.189414 ± 0.00120509 (W 0.00116374) | 0.239043 ± 0.014345 (W 0.0154905) | 0.197914 ± 0.000532532 (W 0.000843802) | 🔵 colmat 1.26× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195834 ± 0.00156577 (W 0.00123128) | 0.201034 ± 0.0005145 (W 0.00111126) | 0.239602 ± 0.00101307 (W 0.00197804) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00202 ± 5.2915e-05 (W 4.86826e-05) | 0.003289 ± 1.53948e-05 (W 3.03315e-05) | 0.00287 ± 4.58258e-05 (W 8.5557e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00455 ± 5.50757e-05 (W 2.22531e-05) | 0.010519 ± 0.00012741 (W 9.85759e-05) | 0.00565 ± 0.000110485 (W 0.000181453) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01145 ± 6.45523e-05 (W 4.10889e-05) | 0.015119 ± 8.73689e-05 (W 0.000234737) | 0.01276 ± 5.34821e-05 (W 7.96072e-05) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024809 ± 0.00021362 (W 5.24404e-05) | 0.066418 ± 0.00287359 (W 0.00553249) | 0.028529 ± 0.000244404 (W 0.000108536) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.079858 ± 0.0005895 (W 0.00099056) | 0.117186 ± 0.00216045 (W 0.00202298) | 0.085037 ± 0.000165036 (W 0.000934435) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.197974 ± 0.000634586 (W 0.000936728) | 0.217463 ± 0.0012556 (W 0.0046123) | 0.259172 ± 0.000669552 (W 0.00117552) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 0.63217 ± 0.00217585 (W 0.00271701) | 0.63001 ± 0.00193639 (W 0.00304444) | 0.681659 ± 0.00339149 (W 0.00255961) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 1.49395 ± 0.00354824 (W 0.00464769) | 1.49535 ± 0.00493337 (W 0.0019807) | 1.98207 ± 0.00488722 (W 0.004602) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 5.02215 ± 0.00998311 (W 0.00917741) | 5.02081 ± 0.00850035 (W 0.00601164) | 6.58124 ± 0.0375022 (W 0.00786443) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187224 ± 0.00068942 (W 0.00035) | 1.59574 ± 0.00787392 (W 0.014273) | 0.210724 ± 0.000411449 (W 0.0011648) | 🔵 colmat 8.52× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.32028 ± 0.0255557 (W 0.00177825) | 0.32337 ± 0.00096412 (W 0.00285548) | 0.33628 ± 0.00156577 (W 0.00211969) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.197454 ± 0.00308548 (W 0.00120769) | 0.200084 ± 0.000953567 (W 0.000229406) | 0.235833 ± 0.00364942 (W 0.00122713) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.189065 ± 0.000121903 (W 0.00111456) | 0.216023 ± 0.0155777 (W 0.0161093) | 0.198694 ± 0.000260576 (W 0.0013471) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 5.7735e-06 (W 2.94958e-05) | 0.00216 ± 7.02377e-05 (W 0.000131263) | 0.00246 ± 4.3589e-05 (W 0.000101242) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 3.78× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00209 ± 2.04206e-05 (W 6.87983e-05) | 0.00312 ± 6.65833e-05 (W 0.000171464) | 0.00302 ± 5.23482e-05 (W 0.000117176) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00425 ± 7.2111e-05 (W 2.16795e-05) | 0.00479 ± 0.000205994 (W 0.000232007) | 0.00397 ± 6.9282e-05 (W 0.000101692) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.72 of the difference) | 🔴 colmat 1.07× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00466 ± 3.84318e-05 (W 3.64993e-05) | 0.045478 ± 0.00490512 (W 0.0052441) | 0.00568 ± 5.7735e-06 (W 0.000102225) | 🔵 colmat 9.76× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011639 ± 7.05715e-05 (W 4.20381e-05) | 0.155695 ± 0.0398233 (W 0.0384924) | 0.01534 ± 6.56531e-05 (W 9.31681e-05) | 🔵 colmat 13.38× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025429 ± 4.95008e-05 (W 0.000656369) | 0.097967 ± 0.0478521 (W 0.0634722) | 0.026109 ± 0.000151767 (W 0.000106453) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079977 ± 0.000151318 (W 0.000175044) | 0.180095 ± 0.0585767 (W 0.0538193) | 0.079098 ± 0.000505008 (W 0.0013289) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.198264 ± 0.000178401 (W 0.00128998) | 0.385258 ± 0.0201488 (W 0.0623319) | 0.267931 ± 0.0066113 (W 0.00104035) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.685598 ± 0.00189549 (W 0.00306467) | 0.802215 ± 0.00143866 (W 0.00470572) | 0.62408 ± 0.00279036 (W 0.00194571) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036799 ± 0.000130512 (W 0.000177482) | 0.179964 ± 0.00102051 (W 0.000820794) | 0.054528 ± 0.000265016 (W 0.000235211) | 🔵 colmat 4.89× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.026469 ± 0.000200333 (W 0.000168523) | 0.058518 ± 0.0040858 (W 0.00363123) | 0.030199 ± 0.000510255 (W 0.000313143) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.025059 ± 0.000380044 (W 9.4785e-05) | 0.049039 ± 0.00150962 (W 0.00136567) | 0.025819 ± 0.000157162 (W 0.000140635) | 🔵 colmat 1.96× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027709 ± 0.000684324 (W 0.000152585) | 0.039709 ± 0.000871856 (W 0.000554106) | 0.031199 ± 0.000315891 (W 0.000454665) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00066 ± 1.52753e-05 (W 3.57771e-05) | 0.00218 ± 9.53939e-05 (W 0.000147463) | 0.00246 ± 6.35085e-06 (W 0.000105594) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 3.73× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00218 ± 9.64365e-05 (W 9.6339e-05) | 0.00306 ± 4.04145e-05 (W 0.000123936) | 0.003 ± 3.21455e-05 (W 7.09225e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00299 ± 3.51188e-05 (W 2.81638e-05) | 0.004959 ± 2.00083e-05 (W 0.000145094) | 0.00397 ± 5.2915e-05 (W 0.000152742) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00438 ± 7.0946e-05 (W 3.94614e-05) | 0.046058 ± 0.000443772 (W 0.00133737) | 0.0056 ± 0.000106927 (W 9.28504e-05) | 🔵 colmat 10.52× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01177 ± 6.0803e-05 (W 4.59489e-05) | 0.156995 ± 0.0402002 (W 0.0328594) | 0.015309 ± 0.000127084 (W 0.000115366) | 🔵 colmat 13.34× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.027209 ± 0.0001249 (W 0.000106207) | 0.151935 ± 0.0638246 (W 0.0611224) | 0.025899 ± 0.000266271 (W 0.000121211) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.082198 ± 0.00020459 (W 0.00015491) | 0.30479 ± 0.020399 (W 0.0431343) | 0.079328 ± 0.00325034 (W 0.000175489) | 🔵 colmat 3.71× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.193684 ± 0.000527857 (W 0.00107748) | 0.390458 ± 0.00415113 (W 0.0268025) | 0.255482 ± 0.011508 (W 0.00124696) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.685149 ± 0.00135803 (W 0.0027981) | 0.805225 ± 0.00242424 (W 0.00234891) | 0.6222 ± 0.0139923 (W 0.00335533) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.046458 ± 0.000256594 (W 0.00109392) | 0.387688 ± 0.00485147 (W 0.00534577) | 0.064747 ± 5.50485e-05 (W 0.000130958) | 🔵 colmat 8.34× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.028789 ± 0.000349343 (W 0.000160169) | 0.047429 ± 7.2111e-05 (W 0.000439543) | 0.032929 ± 0.000167432 (W 0.000397718) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.027509 ± 7.60285e-05 (W 7.83849e-05) | 0.038659 ± 0.000857049 (W 0.000461443) | 0.031139 ± 0.00023029 (W 0.00018636) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024399 ± 3.27159e-05 (W 8.84828e-05) | 0.047899 ± 0.00107677 (W 0.0011278) | 0.025749 ± 0.00015695 (W 0.000668394) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0019 ± 3.9879e-05 (W 4.15933e-05) | 0.00306 ± 0.0001395 (W 0.000176845) | 0.00269 ± 5.2915e-05 (W 0.000107899) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00455 ± 2.08167e-05 (W 3.70135e-05) | 0.0077 ± 8.62168e-05 (W 0.000112268) | 0.00392 ± 5.50757e-05 (W 0.000113799) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006199 ± 8.31084e-05 (W 4.3014e-05) | 0.01467 ± 9.84886e-05 (W 0.000130952) | 0.007309 ± 8.12219e-05 (W 0.000145761) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01298 ± 1e-05 (W 4.24417e-05) | 0.075298 ± 0.0119124 (W 0.0136146) | 0.01414 ± 5.71577e-05 (W 0.00010379) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039949 ± 8.18535e-05 (W 3.55556e-05) | 0.141276 ± 0.00620752 (W 0.00705538) | 0.040689 ± 4.3589e-05 (W 0.000205322) | 🔵 colmat 3.54× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.096647 ± 0.000683398 (W 0.000919048) | 0.172485 ± 0.0216878 (W 0.0152766) | 0.093567 ± 0.0016289 (W 0.000154868) | 🔵 colmat 1.78× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.309361 ± 0.000865263 (W 0.00170867) | 0.376308 ± 0.00237239 (W 0.00433848) | 0.31523 ± 0.012729 (W 0.00128882) | 🔵 colmat 1.22× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.762847 ± 0.000676607 (W 0.00255813) | 0.788045 ± 0.00374437 (W 0.00499561) | 1.69105 ± 0.00929813 (W 0.0223749) | · | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50079 ± 0.00155097 (W 0.00569766) | 2.50498 ± 0.00299179 (W 0.00467595) | 2.65703 ± 0.00506806 (W 0.009217) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102877 ± 0.000276225 (W 0.000176766) | 0.284281 ± 0.00154869 (W 0.00107272) | 0.108837 ± 0.000359695 (W 0.000175192) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.162604 ± 0.00022715 (W 0.00168717) | 0.171764 ± 0.000216957 (W 0.000772968) | 0.175205 ± 0.000914349 (W 0.00256856) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.098227 ± 0.000332916 (W 0.000102567) | 0.142876 ± 0.00179002 (W 0.00568791) | 0.094907 ± 0.000113725 (W 0.000121367) | 🔵 colmat 1.45× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096597 ± 0.000300888 (W 0.000213675) | 0.109266 ± 0.000286112 (W 0.000146561) | 0.122896 ± 0.000661236 (W 0.00131035) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00158 ± 4.16333e-05 (W 2.88097e-05) | 0.00308 ± 4.72582e-05 (W 9.93479e-05) | 0.002609 ± 6.26126e-05 (W 5.41221e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00346 ± 7e-05 (W 3.42053e-05) | 0.00763 ± 5.50757e-05 (W 8.66672e-05) | 0.003929 ± 4.14769e-05 (W 0.000101864) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006509 ± 6.08276e-05 (W 4.5926e-05) | 0.01478 ± 0.000104978 (W 0.000144715) | 0.00727 ± 3.05505e-05 (W 5.54905e-05) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013479 ± 6.16468e-05 (W 4.70138e-05) | 0.076128 ± 0.000283549 (W 0.0128483) | 0.014119 ± 2.82902e-05 (W 0.000136258) | 🔵 colmat 5.65× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.040209 ± 9.29157e-05 (W 0.000117461) | 0.140945 ± 0.00688748 (W 0.00717756) | 0.040549 ± 4.04145e-05 (W 0.000214335) | 🔵 colmat 3.51× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093637 ± 0.000354448 (W 0.00024077) | 0.165385 ± 0.0146453 (W 0.0153827) | 0.095217 ± 0.00204395 (W 0.000213002) | 🔵 colmat 1.77× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.31275 ± 0.000604511 (W 0.00142277) | 0.379078 ± 9.64365e-05 (W 0.00389333) | 0.3125 ± 0.00078475 (W 0.00102964) | 🔵 colmat 1.21× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.760417 ± 0.00224676 (W 0.00267871) | 0.793345 ± 0.002973 (W 0.00527656) | 1.68546 ± 0.00859975 (W 0.0278156) | · | 🔵 colmat 2.22× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.50578 ± 0.00219233 (W 0.00461343) | 2.50344 ± 0.00127714 (W 0.00702594) | 2.67604 ± 0.02043 (W 0.0132419) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109907 ± 0.000324372 (W 0.00201994) | 0.790465 ± 0.00419946 (W 0.0124825) | 0.095067 ± 0.000489115 (W 0.000956441) | 🔵 colmat 7.19× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.141965 ± 0.00117043 (W 0.00216343) | 0.165865 ± 0.00041134 (W 0.00093318) | 0.153215 ± 0.0068612 (W 0.016733) | 🔵 colmat 1.17× faster than `faer` | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096437 ± 0.000511892 (W 0.00010583) | 0.110096 ± 0.000567122 (W 0.000255809) | 0.122356 ± 0.00122317 (W 0.00193323) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098487 ± 0.000274651 (W 0.000232013) | 0.141836 ± 0.000646297 (W 0.00584961) | 0.093947 ± 0.000636108 (W 0.000795066) | 🔵 colmat 1.44× faster than `faer` | · |  |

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
- measured binary SHA-256: `734375ccd294e388de79068a668246dd5cd45d9d4d64da4fa83a26c7af9a1872`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-aocl-8t --job-id 4627 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T064748Z-p281.5-after-colmat-kernels-aocl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2923980.254 kHz, median 2967489.5 kHz; max 53.625 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1154 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (86 sample(s) across 9 cell(s); recorded; run kept).**
</details>

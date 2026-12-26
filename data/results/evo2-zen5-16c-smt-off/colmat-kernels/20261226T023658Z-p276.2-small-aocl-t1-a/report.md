# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T03:05:15.067140Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.62%, worst 55.87% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 42 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.21%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.48998e-05) | 0.000959 ± 5.50757e-06 (W 2.70185e-05) | 0.00088 ± 5.7735e-06 (W 3.49285e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00626 ± 1e-05 (W 4.4195e-05) | 0.00624 ± 3.60555e-05 (W 4.60999e-05) | 0.0058 ± 6.35085e-06 (W 3.85513e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01985 ± 3.05505e-05 (W 4.91457e-05) | 0.020019 ± 9.2376e-05 (W 5.1762e-05) | 0.019409 ± 9.53432e-05 (W 6.20661e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.048069 ± 0.000269222 (W 0.000126445) | 0.047999 ± 0.000150401 (W 0.000107937) | 0.049139 ± 5.87963e-05 (W 0.000771261) | · | · |  |
| `gemm/192x192x192/b1` | 0.159995 ± 0.000475079 (W 0.000353977) | 0.159875 ± 0.000544549 (W 0.00119321) | 0.165385 ± 0.000115326 (W 0.000773634) | · | · |  |
| `gemm/256x256x256/b1` | 0.386328 ± 0.00505106 (W 0.00137524) | 0.377537 ± 0.00245348 (W 0.00130706) | 0.395827 ± 0.0262988 (W 0.00204806) | · | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25183 ± 0.00331438 (W 0.00172056) | 1.27067 ± 0.0401846 (W 0.0025355) | 1.55265 ± 0.0647899 (W 0.00403388) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 2.95032 ± 0.00384844 (W 0.00376278) | 2.93644 ± 0.0112383 (W 0.00173411) | 5.94743 ± 0.0251805 (W 0.00742747) | · | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.1178 ± 0.0298603 (W 0.00548516) | 10.2022 ± 0.0777257 (W 0.00848509) | 11.5476 ± 0.515579 (W 0.029025) | · | 🔵 colmat 1.14× faster than `lapack-aocl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.534123 ± 0.000717658 (W 0.00213715) | 0.534303 ± 0.00462561 (W 0.00144439) | 0.360608 ± 0.00227122 (W 0.00179243) | · | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.498234 ± 0.00124012 (W 0.00354869) | 0.499395 ± 0.00376626 (W 0.00337215) | 0.581831 ± 0.0041468 (W 0.0193908) | · | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.383048 ± 0.00130401 (W 0.00115819) | 0.384698 ± 0.000533042 (W 0.00147099) | 0.394967 ± 0.00537058 (W 0.00108533) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.415337 ± 0.00386485 (W 0.0017218) | 0.411817 ± 0.000925005 (W 0.00167962) | 0.588941 ± 0.00152139 (W 0.00371538) | · | 🔵 colmat 1.42× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00096 ± 1e-05 (W 2.19089e-05) | 0.00094 ± 1e-05 (W 2.48998e-05) | 0.00089 ± 1.52753e-05 (W 3.73256e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00623 ± 3.05505e-05 (W 1.93442e-05) | 0.00621 ± 2.62742e-05 (W 6.85215e-05) | 0.00587 ± 4.16333e-05 (W 3.55696e-05) | · | 🔴 colmat 1.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019729 ± 5.97523e-05 (W 3.77121e-05) | 0.019829 ± 0.00010504 (W 4.25229e-05) | 0.019399 ± 9.60902e-05 (W 0.000862221) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047778 ± 0.000177004 (W 0.000150703) | 0.048009 ± 0.000322785 (W 0.00018506) | 0.049049 ± 0.000114806 (W 5.48662e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160045 ± 0.000932756 (W 0.000932078) | 0.160125 ± 0.000680906 (W 0.0010619) | 0.165095 ± 0.000332315 (W 0.00119629) | · | · |  |
| `gemm/256x256x256/b1` | 0.383508 ± 0.00251468 (W 0.00146699) | 0.379099 ± 0.00192009 (W 0.00205958) | 0.397027 ± 0.00292392 (W 0.00186392) | · | · |  |
| `gemm/384x384x384/b1` | 1.25727 ± 0.0343164 (W 0.00317908) | 1.25511 ± 0.00376564 (W 0.00201299) | 1.51634 ± 0.0312688 (W 0.003756) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94539 ± 0.00282373 (W 0.00217984) | 2.93724 ± 0.00414184 (W 0.00514867) | 5.98299 ± 0.0380679 (W 0.00850849) | · | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.099 ± 0.0169822 (W 0.00962804) | 10.0697 ± 0.017016 (W 0.00584741) | 11.8877 ± 0.072069 (W 0.0505049) | · | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.348349 ± 0.00266856 (W 0.00168516) | 0.356049 ± 0.00447149 (W 0.001531) | 0.368498 ± 0.000761337 (W 0.00172855) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.515924 ± 0.000996148 (W 0.0064968) | 0.502594 ± 0.0014372 (W 0.0041188) | 0.532303 ± 0.00523419 (W 0.0132973) | · | · |  |
| `gemm/4096x64x64/b1` | 0.419817 ± 0.00362087 (W 0.00133935) | 0.416906 ± 0.00324727 (W 0.00149564) | 0.589192 ± 0.00392579 (W 0.0024746) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385588 ± 0.0013456 (W 0.00163934) | 0.383198 ± 0.0017154 (W 0.0017321) | 0.395398 ± 0.00282592 (W 0.00148962) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 1e-05 (W 2.50998e-05) | 0.00327 ± 1.52753e-05 (W 2.70185e-05) | 0.00301 ± 1.52753e-05 (W 2.78604e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023469 ± 8.62168e-05 (W 5.9138e-05) | 0.023399 ± 8.68351e-05 (W 3.969e-05) | 0.02376 ± 8.96289e-05 (W 4.9368e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077678 ± 0.000156813 (W 7.97139e-05) | 0.077557 ± 0.000255657 (W 8.28269e-05) | 0.076137 ± 0.000650093 (W 0.000129276) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186234 ± 0.00104577 (W 0.000959259) | 0.186294 ± 0.00047285 (W 0.000948991) | 0.181604 ± 0.00049964 (W 0.000948811) | · | · |  |
| `gemm/192x192x192/b1` | 0.615141 ± 0.00420804 (W 0.00108061) | 0.616871 ± 0.0093199 (W 0.00154146) | 0.62624 ± 0.0268027 (W 0.00108142) | · | · | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 1.468 ± 0.00554955 (W 0.001934) | 1.46521 ± 0.00397789 (W 0.00194641) | 1.99663 ± 0.0102881 (W 0.0029515) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.86273 ± 0.0073941 (W 0.0108864) | 4.86264 ± 0.00812294 (W 0.00143177) | 5.46384 ± 0.0120267 (W 0.00312315) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5346 ± 0.0162732 (W 0.0050455) | 11.542 ± 0.0112073 (W 0.00987225) | 15.7189 ± 0.0459759 (W 0.0373383) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6277 ± 0.0906418 (W 0.0219662) | 39.719 ± 0.0574379 (W 0.0230918) | 52.1985 ± 0.0181025 (W 0.0223273) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.5017 ± 0.0156384 (W 0.00301675) | 1.50593 ± 0.0191776 (W 0.00297186) | 1.44754 ± 0.00581946 (W 0.00468593) | · | · |  |
| `gemm/4096x16x240/b1` | 1.60834 ± 0.00340547 (W 0.00452225) | 1.59634 ± 0.00589722 (W 0.00199535) | 1.47553 ± 0.00931905 (W 0.00842569) | · | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.49772 ± 0.00914183 (W 0.0019231) | 1.49694 ± 0.00529919 (W 0.00371995) | 1.58556 ± 0.00427153 (W 0.00453749) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51728 ± 0.00212675 (W 0.0011427) | 1.52713 ± 0.0132146 (W 0.00210325) | 1.85543 ± 0.00272566 (W 0.00304166) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00329 ± 2.3094e-05 (W 2.70185e-05) | 0.00327 ± 2.3094e-05 (W 3.49285e-05) | 0.003 ± 1.73205e-05 (W 3.20936e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0234 ± 2.64575e-05 (W 0.000580546) | 0.023419 ± 8.18535e-05 (W 4.36601e-05) | 0.02373 ± 0.000149923 (W 7.30226e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077757 ± 0.000220303 (W 9.14511e-05) | 0.077557 ± 0.000326109 (W 6.21796e-05) | 0.075918 ± 0.000319839 (W 0.000521118) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185034 ± 0.000438634 (W 0.000467953) | 0.185424 ± 0.000782709 (W 0.000920326) | 0.181224 ± 0.0010784 (W 0.00135487) | · | · |  |
| `gemm/192x192x192/b1` | 0.61539 ± 0.00325644 (W 0.00206371) | 0.613931 ± 0.00101041 (W 0.00141785) | 0.61727 ± 0.00398246 (W 0.00151596) | · | · |  |
| `gemm/256x256x256/b1` | 1.46942 ± 0.0219621 (W 0.00202727) | 1.47115 ± 0.0032154 (W 0.0041841) | 1.99619 ± 0.00890589 (W 0.0028954) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.87165 ± 0.0116817 (W 0.00649941) | 4.87238 ± 0.00286674 (W 0.00802842) | 5.4574 ± 0.01693 (W 0.00724329) | · | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5305 ± 0.00703217 (W 0.00749422) | 11.5393 ± 0.0217072 (W 0.00954609) | 15.6939 ± 0.0136251 (W 0.00984908) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6357 ± 0.0588367 (W 0.0247277) | 39.6692 ± 0.102309 (W 0.0218614) | 52.2069 ± 0.236053 (W 0.0348051) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35481 ± 0.00221386 (W 0.00198359) | 1.35259 ± 0.000796011 (W 0.00164923) | 1.53897 ± 0.00998143 (W 0.00304923) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.60952 ± 0.00123654 (W 0.00228462) | 1.59736 ± 0.00807665 (W 0.005906) | 1.59199 ± 0.00758459 (W 0.00473996) | · | · |  |
| `gemm/4096x64x64/b1` | 1.51832 ± 0.0049218 (W 0.0019986) | 1.51439 ± 0.00776856 (W 0.0068383) | 1.85903 ± 0.00772998 (W 0.00535689) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49424 ± 0.00259685 (W 0.00217801) | 1.4919 ± 0.00434949 (W 0.00150819) | 1.59162 ± 0.00781053 (W 0.00389108) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 0 (W 1.92354e-05) | 0.00054 ± 1e-05 (W 2.94958e-05) | 0.00131 ± 1.52753e-05 (W 3.11448e-05) | · | 🔵 colmat 2.38× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 0 (W 2.31128e-05) | 0.00303 ± 1.1547e-05 (W 2.28035e-05) | 0.00378 ± 2.08167e-05 (W 4.14729e-05) | · | 🔵 colmat 1.24× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00988 ± 1e-05 (W 2.12203e-05) | 0.00985 ± 0.000121985 (W 2.68756e-05) | 0.01045 ± 4.93288e-05 (W 5.50563e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02465 ± 0.00012779 (W 0.000140586) | 0.024569 ± 5.7735e-05 (W 0.000119424) | 0.024709 ± 1.58219e-05 (W 8.18065e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077418 ± 0.000361788 (W 6.02769e-05) | 0.077857 ± 0.000360416 (W 0.000887651) | 0.078077 ± 0.000314325 (W 0.000842192) | · | · |  |
| `gemm/256x256x256/b1` | 0.185394 ± 0.000459601 (W 0.00111448) | 0.186134 ± 0.000911 (W 0.00100456) | 0.187584 ± 0.00037027 (W 0.000964324) | · | · |  |
| `gemm/384x384x384/b1` | 0.619031 ± 0.00486325 (W 0.00121921) | 0.62146 ± 0.00257292 (W 0.00129972) | 0.62457 ± 0.0021007 (W 0.00182006) | · | · |  |
| `gemm/512x512x512/b1` | 1.46117 ± 0.0045745 (W 0.00327162) | 1.46046 ± 0.00105736 (W 0.00347792) | 1.46096 ± 0.00376022 (W 0.00169855) | · | · |  |
| `gemm/768x768x768/b1` | 5.04151 ± 0.0380337 (W 0.00556311) | 5.00607 ± 0.0270098 (W 0.0026464) | 5.15775 ± 0.030678 (W 0.00900998) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.233573 ± 0.00270217 (W 0.00175788) | 0.229572 ± 0.00336958 (W 0.00172158) | 0.194774 ± 0.000501099 (W 0.00126334) | · | 🔴 colmat 1.20× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.193694 ± 0.00174067 (W 0.000907296) | 0.196134 ± 0.00527599 (W 0.00133309) | 0.190564 ± 0.000956155 (W 0.00106083) | · | · |  |
| `gemm/4096x64x64/b1` | 0.184634 ± 8.18535e-05 (W 0.000422096) | 0.186034 ± 0.0013451 (W 0.00116593) | 0.185384 ± 0.000446132 (W 0.0010902) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.207014 ± 0.000630024 (W 0.00114781) | 0.206824 ± 0.00195674 (W 0.00115446) | 0.224373 ± 0.000572975 (W 0.00131533) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00054 ± 5.7735e-06 (W 2.23607e-05) | 0.00051 ± 1.1547e-05 (W 2.60768e-05) | 0.00131 ± 2.64575e-05 (W 4.97996e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 2.43× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 3.25115e-05 (W 2.07364e-05) | 0.00307 ± 2.08167e-05 (W 3.78153e-05) | 0.00377 ± 4.3589e-05 (W 3.70027e-05) | · | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00984 ± 3.55012e-05 (W 2.51436e-05) | 0.009859 ± 1.18462e-05 (W 1.89288e-05) | 0.01046 ± 4.72582e-05 (W 3.40617e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024409 ± 5.68624e-05 (W 0.000143719) | 0.024289 ± 0.000110151 (W 9.46002e-05) | 0.024709 ± 6.08276e-05 (W 7.82381e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077587 ± 0.000293309 (W 7.04365e-05) | 0.077417 ± 0.00036352 (W 0.000152906) | 0.078147 ± 0.0001195 (W 0.000420316) | · | · |  |
| `gemm/256x256x256/b1` | 0.185854 ± 0.000236432 (W 0.000851364) | 0.186335 ± 0.000261662 (W 0.00107358) | 0.188294 ± 0.000510327 (W 0.0008505) | · | · |  |
| `gemm/384x384x384/b1` | 0.621301 ± 0.00183875 (W 0.0015974) | 0.62023 ± 0.00386544 (W 0.00257632) | 0.623 ± 0.000949579 (W 0.0012439) | · | · |  |
| `gemm/512x512x512/b1` | 1.46195 ± 0.000734872 (W 0.00242031) | 1.46181 ± 0.00147255 (W 0.00191678) | 1.46341 ± 0.00138566 (W 0.00244106) | · | · |  |
| `gemm/768x768x768/b1` | 5.06971 ± 0.0490644 (W 0.00373134) | 5.00275 ± 0.00836696 (W 0.00159597) | 5.15862 ± 0.0126155 (W 0.00821441) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.336459 ± 0.00193884 (W 0.00171238) | 0.335769 ± 0.00171311 (W 0.00120093) | 0.247433 ± 0.00050038 (W 0.00126241) | · | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.217233 ± 0.000540278 (W 0.00115057) | 0.218343 ± 0.00119755 (W 0.00112015) | 0.228593 ± 0.00788752 (W 0.00225767) | · | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.206643 ± 0.000712917 (W 0.00101445) | 0.206363 ± 0.000764308 (W 0.000801393) | 0.225923 ± 0.000931254 (W 0.001035) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185134 ± 0.00210174 (W 0.00107455) | 0.185524 ± 0.000875043 (W 0.00133739) | 0.185334 ± 0.000316439 (W 0.00104765) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 2.12211e-05 (W 2.07364e-05) | 0.00163 ± 5.7735e-06 (W 2.54951e-05) | 0.00169 ± 0 (W 2.86356e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012169 ± 4.95681e-05 (W 2.47245e-05) | 0.012189 ± 9.80833e-05 (W 3.11014e-05) | 0.01141 ± 3.99625e-05 (W 3.13576e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038699 ± 3.05505e-05 (W 3.31391e-05) | 0.038718 ± 0.00013631 (W 0.000842498) | 0.039039 ± 0.000216564 (W 7.1114e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091347 ± 0.000205508 (W 0.000633222) | 0.091027 ± 0.000105311 (W 0.000674146) | 0.094437 ± 9.50438e-05 (W 0.00103915) | · | · |  |
| `gemm/192x192x192/b1` | 0.30591 ± 0.00070059 (W 0.00134661) | 0.305911 ± 0.000297305 (W 0.00145369) | 0.304921 ± 0.000400712 (W 0.00104336) | · | · |  |
| `gemm/256x256x256/b1` | 0.731347 ± 0.00362994 (W 0.00109499) | 0.730137 ± 0.00201545 (W 0.00119222) | 0.726877 ± 0.000926139 (W 0.00112921) | · | · |  |
| `gemm/384x384x384/b1` | 2.43164 ± 0.00547829 (W 0.00172853) | 2.4386 ± 0.00780986 (W 0.00594141) | 2.42106 ± 0.000546016 (W 0.00147762) | · | · |  |
| `gemm/512x512x512/b1` | 5.72975 ± 0.00877075 (W 0.00338107) | 5.74152 ± 0.00825354 (W 0.00254574) | 14.483 ± 0.0638579 (W 0.0177202) | · | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5568 ± 0.0556073 (W 0.0153039) | 19.6066 ± 0.0346737 (W 0.0143603) | 19.8209 ± 0.099482 (W 0.0161856) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761276 ± 0.00134797 (W 0.00166823) | 0.762486 ± 0.00132388 (W 0.00168893) | 0.683249 ± 0.00157054 (W 0.00265419) | · | 🔴 colmat 1.11× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.803875 ± 0.0101567 (W 0.0024388) | 0.801904 ± 0.00210571 (W 0.00570001) | 0.734977 ± 0.00226654 (W 0.0013982) | · | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.770275 ± 0.00170934 (W 0.00168609) | 0.774995 ± 0.00598846 (W 0.00127701) | 0.730027 ± 0.00600152 (W 0.00112672) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.757426 ± 0.00794197 (W 0.00122668) | 0.757256 ± 0.00407645 (W 0.0100654) | 0.921131 ± 0.00681107 (W 0.00443) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 2.19591e-05) | 0.00162 ± 1e-05 (W 3.36155e-05) | 0.00171 ± 1.1547e-05 (W 3.16228e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012199 ± 4.12351e-05 (W 2.6025e-05) | 0.01219 ± 2.70247e-05 (W 4.30848e-05) | 0.01135 ± 6.65833e-05 (W 3.81615e-05) | · | 🔴 colmat 1.07× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038728 ± 3.25115e-05 (W 9.32588e-05) | 0.038749 ± 9.11062e-05 (W 6.44065e-05) | 0.039099 ± 0.000153948 (W 6.65823e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.090977 ± 0.000127671 (W 0.000124158) | 0.090927 ± 0.000202237 (W 0.00010139) | 0.093927 ± 0.000383536 (W 0.000303447) | · | · |  |
| `gemm/192x192x192/b1` | 0.30547 ± 0.00100497 (W 0.00119056) | 0.305751 ± 9.23598e-05 (W 0.00112274) | 0.30483 ± 0.00144109 (W 0.00151171) | · | · |  |
| `gemm/256x256x256/b1` | 0.731316 ± 0.00124733 (W 0.00109104) | 0.733107 ± 0.000984733 (W 0.00130282) | 0.723697 ± 0.00235118 (W 0.00111471) | · | · |  |
| `gemm/384x384x384/b1` | 2.43331 ± 0.00251217 (W 0.00202414) | 2.43397 ± 0.00246867 (W 0.00549332) | 2.42373 ± 0.00376285 (W 0.00655179) | · | · |  |
| `gemm/512x512x512/b1` | 5.73359 ± 0.00606397 (W 0.00742787) | 5.73667 ± 0.00805656 (W 0.00763733) | 14.5891 ± 0.0624123 (W 0.0242825) | · | 🔵 colmat 2.54× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5774 ± 0.0357126 (W 0.012904) | 19.6287 ± 0.0284537 (W 0.01278) | 19.7984 ± 0.114404 (W 0.0166403) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.797365 ± 0.00107777 (W 0.00134697) | 0.795205 ± 0.00358937 (W 0.00141014) | 0.683468 ± 0.00440797 (W 0.00111792) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.799835 ± 0.00106227 (W 0.00232184) | 0.802445 ± 0.00473012 (W 0.00215008) | 0.845784 ± 0.00156999 (W 0.00189101) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.755146 ± 0.00901982 (W 0.00153643) | 0.755027 ± 0.00501117 (W 0.00127568) | 0.912001 ± 0.00532686 (W 0.00636418) | · | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.770826 ± 0.00421226 (W 0.00113491) | 0.769606 ± 0.000828674 (W 0.00115029) | 0.728287 ± 0.00484891 (W 0.00100114) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.182874 ± 0.00122147 (W 0.000943202) | 0.554152 ± 0.00486796 (W 0.00407456) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.188344 ± 0.000115326 (W 0.000867767) | 0.283351 ± 0.00308424 (W 0.00396742) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.59068 ± 0.0696769 (W 0.0211899) | 24.9785 ± 0.186588 (W 0.0357672) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.82559 ± 0.0110447 (W 0.0056302) | 10.0664 ± 0.0575487 (W 0.0144357) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.08439 ± 0.0141846 (W 0.00974011) | 69.6924 ± 0.641453 (W 0.144139) | - | 🔵 colmat 13.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.0026 ± 0.0128572 (W 0.0508319) | 12.8825 ± 0.0871076 (W 0.0202213) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.160245 ± 0.000747095 (W 0.000443543) | 2.08433 ± 0.0112418 (W 0.0124163) | - | 🔵 colmat 13.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.251922 ± 0.00451811 (W 0.00157663) | 0.32011 ± 0.00169673 (W 0.00161617) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.570231 ± 0.00163895 (W 0.00149244) | 0.786305 ± 0.015156 (W 0.00292969) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.497234 ± 0.00112354 (W 0.0014939) | 0.540663 ± 0.00103621 (W 0.00335127) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.367 ± 0.0711791 (W 0.145773) | 56.5016 ± 0.227075 (W 0.0530544) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 28.7573 ± 0.177505 (W 0.49178) | 33.9547 ± 0.0545563 (W 0.0381033) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 29.23 ± 0.0285046 (W 0.0210782) | 30.8725 ± 0.0437682 (W 0.0220197) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 34.1776 ± 0.432683 (W 0.808899) | 47.2203 ± 0.465822 (W 0.135449) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.445725 ± 0.00208314 (W 0.0011892) | 0.507304 ± 0.00102295 (W 0.0019746) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.787085 ± 0.000446356 (W 0.000931075) | 0.818604 ± 0.0066971 (W 0.00207439) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.502344 ± 0.00255893 (W 0.00234303) | 1.16056 ± 0.000962377 (W 0.00482326) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 13.3196 ± 0.0584847 (W 0.0686209) | 46.7405 ± 0.0878625 (W 0.0569328) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.556 ± 0.0496222 (W 0.0163237) | 12.383 ± 0.0600653 (W 0.0221376) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.565992 ± 0.00618193 (W 0.00339029) | 0.575802 ± 0.000895584 (W 0.00370316) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.739917 ± 0.00261712 (W 0.00255649) | 1.37907 ± 0.00488174 (W 0.00432787) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.835805 ± 0.000448164 (W 0.00468239) | 0.941541 ± 0.00366507 (W 0.00315672) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.674 ± 1.15271 (W 0.0296061) | 61.1591 ± 0.830237 (W 1.36132) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 27.8299 ± 0.0669206 (W 0.0385448) | 31.5971 ± 0.0829373 (W 0.0555429) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 14.0405 ± 0.618559 (W 0.0242518) | 12.7315 ± 0.586004 (W 0.0204153) | - | 🔴 colmat 1.10× slower than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.174 ± 0.0360725 (W 0.709948) | 17.3588 ± 2.84801 (W 0.484216) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.588192 ± 0.00337157 (W 0.00358351) | 0.595701 ± 0.00856537 (W 0.00406376) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.366239 ± 0.00080077 (W 0.00145942) | 0.456726 ± 0.0070216 (W 0.00212351) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.606121 ± 0.00266287 (W 0.00551065) | 0.899471 ± 0.000667346 (W 0.00419274) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.608441 ± 0.00157105 (W 0.00366027) | 0.896992 ± 0.0028054 (W 0.0036116) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.9607 ± 0.0248378 (W 0.0183167) | 23.5599 ± 0.0258386 (W 0.0215357) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.9616 ± 0.00267685 (W 0.0170306) | 23.5243 ± 0.0224115 (W 0.0238455) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.9049 ± 0.00719706 (W 0.00855225) | 19.6218 ± 0.0213244 (W 0.0175254) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.9033 ± 0.0467749 (W 0.0139449) | 19.5801 ± 0.00480532 (W 0.0110593) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.551483 ± 0.001905 (W 0.00206714) | 0.851763 ± 0.00213979 (W 0.0015419) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.552882 ± 0.00178921 (W 0.00238868) | 0.852023 ± 0.00127165 (W 0.000857949) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.09871 ± 0.00150214 (W 0.00339849) | 1.40342 ± 0.000913707 (W 0.00437022) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.09793 ± 0.00348679 (W 0.0030304) | 1.40908 ± 0.000557043 (W 0.00345136) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 36.2347 ± 0.0290625 (W 0.0568397) | 39.6651 ± 0.0814281 (W 0.0533603) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.445 ± 0.0340756 (W 0.0403156) | 39.6525 ± 0.0108767 (W 0.0389296) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 32.1709 ± 0.0156573 (W 0.0263424) | 35.7285 ± 0.0754948 (W 0.0335164) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 32.2943 ± 0.0598232 (W 0.0281181) | 35.7958 ± 0.00657893 (W 0.0227439) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.04966 ± 0.0104579 (W 0.00667929) | 1.36406 ± 0.000819898 (W 0.00398187) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.04067 ± 0.00502408 (W 0.00243528) | 1.37335 ± 0.00124503 (W 0.00670078) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.224033 ± 0.00107538 (W 0.00269499) | 0.219123 ± 0.00198309 (W 0.00184662) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.226063 ± 0.00178551 (W 0.00304926) | 0.221493 ± 0.00126808 (W 0.00221505) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.6107 ± 0.165149 (W 0.0175401) | 13.5817 ± 0.328431 (W 0.356505) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.5795 ± 0.137443 (W 0.0181599) | 14.5116 ± 0.553486 (W 0.0860224) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.123376 ± 0.000207926 (W 0.000887142) | 0.216314 ± 0.00108048 (W 0.0011469) | 0.142396 ± 0.000543857 (W 0.00102496) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.131226 ± 0.00284666 (W 0.000677739) | 0.224933 ± 0.000918767 (W 0.00272629) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.47707 ± 0.0312934 (W 0.0047514) | 5.82196 ± 0.00721158 (W 0.0148426) | 5.4414 ± 0.0286514 (W 0.00510844) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.50576 ± 0.0264797 (W 0.00383188) | 5.92927 ± 0.00885736 (W 0.013709) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.61692 ± 0.0268239 (W 0.00353967) | 7.2429 ± 0.0150937 (W 0.00518081) | 14.7195 ± 0.0102724 (W 0.0204603) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.74517 ± 0.0268719 (W 0.00455752) | 6.24125 ± 0.0503226 (W 0.015207) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.178924 ± 0.00136966 (W 0.00130593) | 0.170795 ± 0.00100428 (W 0.00108958) | 0.136006 ± 0.000185338 (W 0.000825874) | · | 🔴 colmat 1.32× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.185934 ± 0.00126028 (W 0.0010902) | 0.180374 ± 0.00023516 (W 0.000967474) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.472375 ± 0.00114089 (W 0.00106791) | 0.521634 ± 0.00168653 (W 0.00166861) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.436547 ± 0.00269284 (W 0.00138716) | 0.484545 ± 0.000696348 (W 0.00155624) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.5792 ± 0.0607429 (W 0.0610244) | 30.7477 ± 0.0189771 (W 0.0412054) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 26.659 ± 0.0671997 (W 0.0247325) | 27.6532 ± 0.119267 (W 0.0301444) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 36.5961 ± 0.134949 (W 0.0701632) | 47.3606 ± 0.60081 (W 0.0521299) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 31.2749 ± 0.437183 (W 0.0510264) | 40.5114 ± 0.0968013 (W 0.0452285) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.769985 ± 0.00744939 (W 0.00124548) | 0.715208 ± 0.00420851 (W 0.00189248) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.737597 ± 0.005405 (W 0.00114792) | 0.674888 ± 0.00388125 (W 0.00370508) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.373648 ± 0.00148998 (W 0.00121432) | 0.439416 ± 0.00341311 (W 0.00135279) | 0.404948 ± 0.00358145 (W 0.00557138) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 10.6608 ± 0.0169257 (W 0.00784482) | 11.1149 ± 0.0200303 (W 0.00461841) | 13.0367 ± 0.0285752 (W 0.0111572) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.99531 ± 0.0276089 (W 0.00754997) | 9.8601 ± 0.0406287 (W 0.00880022) | 54.2185 ± 0.0933872 (W 0.065137) | · | 🔵 colmat 5.42× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.286561 ± 0.00177787 (W 0.00141861) | 0.275122 ± 0.00182 (W 0.00158478) | 0.671749 ± 0.0177167 (W 0.00404455) | · | 🔵 colmat 2.34× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.606451 ± 0.0046199 (W 0.00191982) | 0.669358 ± 0.00301493 (W 0.00132576) | 0.86804 ± 0.0117497 (W 0.00476516) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.776435 ± 0.00196939 (W 0.00329779) | 0.888732 ± 0.00293146 (W 0.000816658) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 23.5363 ± 0.0354242 (W 0.0331885) | 23.9531 ± 0.0343959 (W 0.0483455) | 32.5861 ± 0.251983 (W 0.0472868) | · | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.224 ± 0.0610891 (W 0.0224314) | 27.212 ± 0.0603503 (W 0.0142463) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.5878 ± 0.047565 (W 0.0139779) | 10.4312 ± 0.0329967 (W 0.00735486) | 55.2846 ± 0.109692 (W 0.0866359) | · | 🔵 colmat 5.22× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.9648 ± 0.0398345 (W 0.0472031) | 10.906 ± 0.0291847 (W 0.0314557) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.303521 ± 0.00287612 (W 0.00164235) | 0.29495 ± 0.00211923 (W 0.0013404) | 0.707218 ± 0.00721844 (W 0.00649152) | · | 🔵 colmat 2.33× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.31107 ± 0.00133188 (W 0.00159089) | 0.302451 ± 0.00265078 (W 0.00126305) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.55624 ± 0.00313428 (W 0.00145283) | 0.84275 ± 0.00246334 (W 0.00264734) | 0.615621 ± 0.00255627 (W 0.00491783) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.553622 ± 0.00285479 (W 0.00236306) | 0.843664 ± 0.00125432 (W 0.00156525) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.8514 ± 0.0326726 (W 0.019898) | 19.6321 ± 0.0333524 (W 0.0164524) | 19.3037 ± 0.0420281 (W 0.0192335) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.8508 ± 0.0124157 (W 0.0119042) | 19.6027 ± 0.0196567 (W 0.012766) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.9421 ± 0.0309168 (W 0.0346132) | 23.6416 ± 0.0357638 (W 0.0307724) | 41.1416 ± 0.36409 (W 0.0458117) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.9057 ± 0.0158603 (W 0.0155797) | 23.5875 ± 0.03757 (W 0.0207338) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.601711 ± 0.00496378 (W 0.00745799) | 0.883382 ± 0.0051401 (W 0.00379637) | 1.35669 ± 0.0036461 (W 0.0037572) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.606571 ± 0.00113406 (W 0.00270362) | 0.885872 ± 0.00374643 (W 0.00384038) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.05182 ± 0.00262827 (W 0.00431791) | 1.36544 ± 0.00521494 (W 0.00251135) | 1.44865 ± 0.019962 (W 0.00739057) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.05421 ± 0.00199673 (W 0.00432673) | 1.36949 ± 0.00393962 (W 0.00582218) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 32.1222 ± 0.0142107 (W 0.0250112) | 35.7545 ± 0.0137019 (W 0.0386418) | 53.5352 ± 1.6905 (W 0.236549) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 32.2826 ± 0.0481476 (W 0.0427147) | 35.8458 ± 0.0135776 (W 0.0294831) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 36.1935 ± 0.0490102 (W 0.0635087) | 39.6353 ± 0.0304385 (W 0.0151346) | 89.2078 ± 0.720636 (W 1.3336) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.3624 ± 0.069749 (W 0.0254479) | 39.7465 ± 0.0518469 (W 0.0516002) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.09029 ± 0.00116606 (W 0.00428505) | 1.40986 ± 0.000288358 (W 0.00211548) | 2.50704 ± 0.0170496 (W 0.00552668) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.09458 ± 0.00190269 (W 0.00571246) | 1.41508 ± 0.00189683 (W 0.00243552) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.241292 ± 0.000530792 (W 0.00152378) | 0.238993 ± 0.000156142 (W 0.00130879) | 0.32906 ± 0.00288688 (W 0.00307969) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.238363 ± 0.00133651 (W 0.00155708) | 0.239402 ± 0.00116132 (W 0.00136639) | 0.461485 ± 0.00288998 (W 0.00275802) | · | 🔵 colmat 1.94× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.7552 ± 0.0410227 (W 0.0106537) | 12.8285 ± 0.0617265 (W 0.0161237) | 18.3932 ± 0.449473 (W 0.233913) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.7649 ± 0.123108 (W 0.0482028) | 12.8125 ± 0.0869544 (W 0.0230601) | 19.078 ± 0.754738 (W 0.0353325) | · | 🔵 colmat 1.49× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.462746 ± 0.00251584 (W 0.00133848) | 0.92566 ± 0.0255522 (W 0.00778134) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.487404 ± 0.00335199 (W 0.00126305) | 0.539414 ± 0.00169773 (W 0.00209324) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 18.1527 ± 0.0472639 (W 0.0226724) | 50.558 ± 0.137516 (W 0.120398) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 20.1643 ± 0.223093 (W 0.0444119) | 26.0502 ± 0.165313 (W 0.0148238) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.3055 ± 0.0697664 (W 0.0164595) | 81.7196 ± 0.214219 (W 0.0568227) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 21.3234 ± 0.361708 (W 0.0747928) | 22.4585 ± 0.192216 (W 0.0303894) | - | 🔵 colmat 1.05× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.443945 ± 0.00120777 (W 0.00135495) | 2.36862 ± 0.00395127 (W 0.00941185) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.526803 ± 0.00148309 (W 0.00122538) | 0.577742 ± 0.0028933 (W 0.00243441) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.24955 ± 0.00576311 (W 0.00221111) | 1.81456 ± 0.0634097 (W 0.0151711) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.1623 ± 0.0119318 (W 0.000922278) | 1.1733 ± 0.00541987 (W 0.00190692) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 70.1029 ± 0.27647 (W 0.0782827) | 110.924 ± 0.240678 (W 0.164989) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 67.3572 ± 0.0944143 (W 0.0889189) | 73.1505 ± 0.407278 (W 2.14716) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 66.6822 ± 0.191918 (W 0.172037) | 67.0214 ± 0.119661 (W 0.104423) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 75.4187 ± 0.969658 (W 0.134305) | 94.4345 ± 2.0523 (W 0.189924) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.00645 ± 0.000361432 (W 0.00107899) | 1.06785 ± 0.00443278 (W 0.00177067) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.4005 ± 0.0107246 (W 0.00150294) | 1.6683 ± 0.061185 (W 0.00584584) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.16823 ± 0.00549451 (W 0.00185649) | 2.23454 ± 0.0800837 (W 0.00683169) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 40.4331 ± 0.26434 (W 0.0913842) | 96.8458 ± 2.00216 (W 1.48655) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 37.121 ± 0.137334 (W 0.024374) | 38.1103 ± 0.0336145 (W 0.0238501) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.22055 ± 0.00469043 (W 0.00355571) | 1.25837 ± 0.00143004 (W 0.00309664) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.97937 ± 0.014097 (W 0.00285467) | 2.88399 ± 0.0158564 (W 0.0066096) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 2.28489 ± 0.0159712 (W 0.00304918) | 2.44632 ± 0.00927247 (W 0.00281461) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 94.1095 ± 1.74861 (W 0.567048) | 158.842 ± 0.83537 (W 1.38393) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 93.2826 ± 0.489076 (W 0.0686643) | 102.143 ± 0.151343 (W 0.241489) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 39.4989 ± 0.0850478 (W 0.0445) | 40.1741 ± 0.0958202 (W 0.0365753) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 40.4665 ± 0.167072 (W 0.0187536) | 42.6543 ± 0.382629 (W 0.0559071) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.28286 ± 0.0129578 (W 0.0105426) | 1.31688 ± 0.00770883 (W 0.0026229) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.14152 ± 0.00164324 (W 0.00145229) | 1.2148 ± 0.0308709 (W 0.00290311) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.32676 ± 0.0197215 (W 0.00215061) | 1.64172 ± 0.00171089 (W 0.00632708) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.33138 ± 0.00467275 (W 0.00180046) | 1.64647 ± 0.00325559 (W 0.00150032) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 50.8364 ± 2.75975 (W 0.0543687) | 56.9045 ± 0.108687 (W 0.0286903) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 50.7325 ± 0.0713961 (W 0.0484731) | 56.6646 ± 0.153708 (W 0.0505702) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 42.3243 ± 0.0248084 (W 0.0557313) | 47.766 ± 0.0594797 (W 0.0611355) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 42.3304 ± 0.268762 (W 0.0448047) | 47.7723 ± 0.0914899 (W 0.035332) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.24247 ± 0.00217996 (W 0.00194063) | 1.56535 ± 0.00793179 (W 0.0024094) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.24849 ± 0.00912265 (W 0.00201682) | 1.5849 ± 0.009388 (W 0.00326873) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.51193 ± 0.00501166 (W 0.00193827) | 2.86424 ± 0.0124238 (W 0.00567963) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.5197 ± 0.0138958 (W 0.00149688) | 2.87338 ± 0.00687298 (W 0.00932132) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 107.789 ± 0.0731544 (W 0.065892) | 112.881 ± 0.108318 (W 0.118688) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 108.148 ± 0.236786 (W 0.0563161) | 113.284 ± 0.256427 (W 0.134532) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 99.8108 ± 0.153504 (W 0.0542226) | 104.082 ± 0.232702 (W 0.0587536) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 99.9687 ± 0.0276049 (W 0.0688638) | 104.282 ± 0.0348763 (W 0.0715851) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.44565 ± 0.0153676 (W 0.00204921) | 2.81914 ± 0.0135878 (W 0.00151084) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.45607 ± 0.00469024 (W 0.00234514) | 2.82028 ± 0.0121131 (W 0.0064167) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.771846 ± 0.00130439 (W 0.000993579) | 0.779135 ± 0.0151561 (W 0.000954605) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.770276 ± 0.00191445 (W 0.000717138) | 0.780715 ± 0.0148812 (W 0.00133044) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 49.3423 ± 0.0667657 (W 0.0253659) | 48.85 ± 0.1212 (W 0.0585517) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.3271 ± 0.095054 (W 0.0428353) | 48.7769 ± 0.128261 (W 0.0675452) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.402817 ± 0.00293516 (W 0.00144857) | 0.434217 ± 0.00312003 (W 0.00113828) | 0.394528 ± 0.00232729 (W 0.00126747) | 🔵 colmat 1.08× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.415187 ± 0.00458747 (W 0.00117627) | 0.458766 ± 0.00733206 (W 0.00331261) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.6258 ± 0.0399499 (W 0.0150073) | 16.4005 ± 0.00340476 (W 0.0204789) | 17.8926 ± 0.0317632 (W 0.0208685) | · | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 16.007 ± 0.0161036 (W 0.0135598) | 16.721 ± 0.0395691 (W 0.0144329) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 17.1666 ± 0.0352775 (W 0.0183421) | 17.915 ± 0.0295056 (W 0.0189496) | 34.9041 ± 0.0267004 (W 0.0329994) | · | 🔵 colmat 2.03× faster than `lapack-aocl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.8444 ± 0.184041 (W 0.0273451) | 17.0119 ± 0.025295 (W 0.0235898) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.448405 ± 0.000120168 (W 0.00170289) | 0.441556 ± 0.00172123 (W 0.00109858) | 0.344869 ± 0.00368172 (W 0.005585) | · | 🔴 colmat 1.30× slower than `lapack-aocl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.466985 ± 0.00100446 (W 0.00185838) | 0.461045 ± 0.00157615 (W 0.00196932) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.10046 ± 0.0120795 (W 0.0025082) | 1.09591 ± 0.00293765 (W 0.0029684) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.09146 ± 0.00487857 (W 0.000906017) | 1.09326 ± 0.00393538 (W 0.00130577) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 67.5997 ± 0.698871 (W 0.109161) | 67.3095 ± 0.0619507 (W 0.225945) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 64.2226 ± 0.241636 (W 0.0610249) | 63.9287 ± 0.0843375 (W 0.0500752) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 80.3397 ± 0.0999652 (W 0.164573) | 97.597 ± 0.605027 (W 0.240365) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 73.6946 ± 0.610088 (W 0.062584) | 90.385 ± 0.951622 (W 0.180501) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.3631 ± 0.00929786 (W 0.00173494) | 1.51837 ± 0.0161035 (W 0.0079701) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.35814 ± 0.141583 (W 0.00283534) | 1.48027 ± 0.0203923 (W 0.005438) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.995878 ± 0.0121969 (W 0.00179595) | 1.1089 ± 0.00514804 (W 0.00200049) | 0.841554 ± 0.00927151 (W 0.00303855) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 33.8362 ± 0.0880522 (W 0.035153) | 35.1889 ± 0.0116674 (W 0.0335341) | 49.8352 ± 1.28988 (W 0.385249) | · | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 34.8017 ± 0.0901335 (W 0.0388676) | 35.4638 ± 0.104762 (W 0.0273105) | 66.7325 ± 0.428587 (W 0.0738901) | · | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.998338 ± 0.00301306 (W 0.00157801) | 1.01219 ± 0.00603394 (W 0.00137255) | 1.25094 ± 0.0133767 (W 0.00115625) | · | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.82849 ± 0.00973764 (W 0.0027256) | 1.95982 ± 0.00696548 (W 0.00237363) | 2.28728 ± 0.0406341 (W 0.00468994) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.19626 ± 0.0107203 (W 0.0027282) | 2.3542 ± 0.00203237 (W 0.0033298) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 83.0041 ± 0.161789 (W 0.0763997) | 84.886 ± 0.0371561 (W 0.0732637) | 114.571 ± 0.377514 (W 0.408308) | · | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 90.4592 ± 0.218638 (W 0.163249) | 92.7081 ± 0.0582291 (W 0.0904294) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 37.0129 ± 0.157596 (W 0.0262494) | 37.8081 ± 0.160851 (W 0.0390186) | 71.3436 ± 0.376725 (W 0.280993) | · | 🔵 colmat 1.93× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 37.0249 ± 0.0851176 (W 0.038303) | 37.617 ± 0.112797 (W 0.0310112) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.05966 ± 0.000930316 (W 0.00131302) | 1.0847 ± 0.0064891 (W 0.00397826) | 1.4085 ± 0.0176819 (W 0.00462428) | · | 🔵 colmat 1.33× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 1.07664 ± 0.00331353 (W 0.00172201) | 1.09922 ± 0.00304394 (W 0.0026377) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.2509 ± 0.0055284 (W 0.00174665) | 1.59266 ± 0.0202225 (W 0.00398199) | 1.16676 ± 0.0225968 (W 0.00615905) | 🔵 colmat 1.27× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.25292 ± 0.0113368 (W 0.00161265) | 1.57312 ± 0.000430558 (W 0.00343733) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 42.2379 ± 0.130163 (W 0.0635875) | 47.7031 ± 0.125771 (W 0.0317493) | 57.6012 ± 2.14313 (W 0.261289) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 42.2733 ± 0.133249 (W 0.0464038) | 47.9308 ± 0.0916217 (W 0.0622445) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 55.4108 ± 2.76105 (W 2.07396) | 61.0968 ± 2.44926 (W 0.0966323) | 136.389 ± 0.232971 (W 0.165051) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.92 of the difference) | 🔵 colmat 2.46× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 55.4756 ± 2.8747 (W 0.0479729) | 57.1957 ± 2.45695 (W 0.0852006) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.33607 ± 0.0134015 (W 0.00604451) | 1.64361 ± 0.00450033 (W 0.0031606) | 2.4138 ± 0.0262224 (W 0.00418416) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.33457 ± 0.0133602 (W 0.00142954) | 1.64277 ± 0.0119095 (W 0.00339739) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.43063 ± 0.0123851 (W 0.0022506) | 2.79954 ± 0.0121892 (W 0.00259619) | 2.81219 ± 0.0195659 (W 0.00599931) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.4404 ± 0.014368 (W 0.00363735) | 2.80383 ± 0.00409064 (W 0.00612811) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 99.575 ± 0.0948496 (W 0.0731556) | 103.823 ± 0.0680679 (W 0.0629422) | 139.783 ± 3.11747 (W 0.513213) | · | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 99.5545 ± 0.0891818 (W 0.0677741) | 104.168 ± 0.2246 (W 0.0652241) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 108.151 ± 0.0686571 (W 0.0637303) | 113.004 ± 0.417728 (W 0.11462) | 299.973 ± 4.32379 (W 2.3509) | · | 🔵 colmat 2.77× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 108.421 ± 0.112974 (W 0.0550115) | 113.458 ± 0.236404 (W 0.143867) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.53079 ± 0.0153622 (W 0.00285165) | 2.89059 ± 0.0125613 (W 0.00471819) | 5.1698 ± 0.0781037 (W 0.011503) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.54505 ± 0.0181142 (W 0.00197817) | 2.90834 ± 0.00520746 (W 0.00487984) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.807805 ± 0.0144818 (W 0.00236519) | 0.816934 ± 0.0130365 (W 0.00104956) | 1.05605 ± 0.00519685 (W 0.00256806) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.810905 ± 0.0125372 (W 0.00144326) | 0.818054 ± 0.0118169 (W 0.00171588) | 1.35512 ± 0.00761222 (W 0.00267877) | · | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 48.7174 ± 0.0765666 (W 0.0370068) | 48.8981 ± 0.0372016 (W 0.0485659) | 52.8709 ± 0.419628 (W 0.0249096) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 48.8186 ± 0.0646551 (W 0.0608655) | 48.9215 ± 0.028453 (W 0.0657664) | 66.3522 ± 0.0762335 (W 0.0614615) | · | 🔵 colmat 1.36× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187554 ± 0.00109436 (W 0.00080861) | 0.504084 ± 0.00208512 (W 0.000989682) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.157375 ± 0.000375011 (W 0.00165579) | 0.189164 ± 0.00257001 (W 0.00363648) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.7594 ± 0.0109267 (W 0.0246765) | 16.8621 ± 0.187503 (W 0.0183646) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.96205 ± 0.0785756 (W 0.034612) | 5.84153 ± 0.0273184 (W 0.0109912) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.95395 ± 0.0100813 (W 0.00226115) | 42.5949 ± 0.255905 (W 0.0544743) | - | 🔵 colmat 14.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 6.00154 ± 0.0456804 (W 0.0522616) | 8.92306 ± 0.632707 (W 0.0190358) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.107897 ± 0.000171747 (W 0.000760793) | 2.06334 ± 0.0178883 (W 0.0117937) | - | 🔵 colmat 19.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.230383 ± 0.000765659 (W 0.000979559) | 0.289351 ± 0.000717379 (W 0.00120006) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.386168 ± 0.0058943 (W 0.0111163) | 0.598971 ± 0.0074193 (W 0.00219507) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.32022 ± 0.00114405 (W 0.00163847) | 0.33758 ± 0.000795443 (W 0.00664007) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 16.2886 ± 0.118045 (W 0.137702) | 31.302 ± 0.175063 (W 0.0716944) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 14.9346 ± 0.0375035 (W 0.246413) | 17.6582 ± 0.0845419 (W 0.0361346) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 14.4674 ± 0.0501164 (W 0.0245953) | 15.9044 ± 0.031291 (W 0.0161997) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.1999 ± 0.0829013 (W 0.677256) | 31.2132 ± 1.59598 (W 0.669128) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.236863 ± 0.000862576 (W 0.000729187) | 0.30392 ± 0.000800687 (W 0.00219453) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.675978 ± 0.00118104 (W 0.000765183) | 0.690388 ± 0.011044 (W 0.00171717) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.415537 ± 0.00550448 (W 0.00109336) | 0.979829 ± 0.00128048 (W 0.00146761) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.08735 ± 0.0325984 (W 0.0443822) | 31.2988 ± 0.00202513 (W 0.0536692) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 8.90177 ± 0.373252 (W 0.0108659) | 9.06593 ± 0.401089 (W 0.0283966) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.508283 ± 0.00504827 (W 0.00337014) | 0.515553 ± 0.000855991 (W 0.0031901) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.528853 ± 0.00215037 (W 0.0014667) | 1.10519 ± 0.00203952 (W 0.00145552) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.552003 ± 0.00383311 (W 0.00299238) | 0.646319 ± 0.00162088 (W 0.00147437) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.1505 ± 0.172695 (W 0.0831702) | 38.2616 ± 0.0856978 (W 0.0656592) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 16.0639 ± 0.138149 (W 0.0165011) | 18.5764 ± 0.64337 (W 0.0105824) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 9.47272 ± 0.323931 (W 0.0181312) | 9.55157 ± 0.282402 (W 0.00789563) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.77954 ± 0.0251734 (W 0.508592) | 12.3215 ± 0.130275 (W 0.0823282) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.524314 ± 0.00459061 (W 0.00370547) | 0.527833 ± 0.000729178 (W 0.00480848) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.370768 ± 0.00148018 (W 0.00169386) | 0.449916 ± 0.000561721 (W 0.00228839) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.471285 ± 0.00158576 (W 0.00429357) | 0.706408 ± 0.00508843 (W 0.00285948) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.471955 ± 0.00138719 (W 0.00400359) | 0.706238 ± 0.00467876 (W 0.00389012) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.7709 ± 0.0541236 (W 0.0101247) | 15.1771 ± 0.585765 (W 0.0109718) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.7816 ± 0.0305631 (W 0.00671577) | 15.2907 ± 0.549018 (W 0.0295664) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.63793 ± 0.0538822 (W 0.0072731) | 13.2 ± 0.0334417 (W 0.00888378) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.6267 ± 0.0798041 (W 0.00751027) | 13.1668 ± 0.034454 (W 0.00909906) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.438227 ± 0.000740169 (W 0.00102426) | 0.684719 ± 0.000833523 (W 0.00153868) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.437836 ± 0.000244336 (W 0.00140348) | 0.686158 ± 0.00143279 (W 0.00139441) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.793964 ± 0.000464285 (W 0.00420075) | 0.928831 ± 0.00105078 (W 0.00213082) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.795535 ± 0.000400038 (W 0.0024368) | 1.02887 ± 0.000540608 (W 0.00304569) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.1458 ± 0.0714018 (W 0.0133294) | 23.7019 ± 0.0259274 (W 0.0179066) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.3046 ± 0.103457 (W 0.0107181) | 23.8103 ± 0.296846 (W 0.0169236) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.0564 ± 0.0771321 (W 0.0147408) | 22.276 ± 0.392559 (W 0.00659187) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.1895 ± 0.125803 (W 0.00618349) | 21.9522 ± 0.250203 (W 0.0249961) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.772246 ± 0.00102916 (W 0.00236383) | 0.91626 ± 0.00751279 (W 0.0111735) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.773005 ± 0.000585275 (W 0.00162011) | 0.996918 ± 0.00191715 (W 0.00321638) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.107246 ± 0.000883589 (W 0.000188816) | 0.105137 ± 0.000874248 (W 0.00113915) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.106897 ± 0.000544114 (W 0.0012618) | 0.104977 ± 0.000436257 (W 0.000439036) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.16543 ± 0.00240049 (W 0.00912943) | 6.16749 ± 0.0162707 (W 0.00651932) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.20025 ± 0.095276 (W 0.00615063) | 6.17157 ± 0.00362313 (W 0.00957518) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.084947 ± 0.000607399 (W 0.000487706) | 0.148225 ± 0.00111072 (W 0.00122895) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.090108 ± 0.000756446 (W 0.00111612) | 0.151895 ± 0.000908534 (W 0.00177074) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.56438 ± 0.0072911 (W 0.00283178) | 3.50449 ± 0.0493797 (W 0.00407372) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.61411 ± 0.00540049 (W 0.00337212) | 3.57643 ± 0.064371 (W 0.00894287) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.75768 ± 0.00735167 (W 0.00575782) | 3.49442 ± 0.00984137 (W 0.0052058) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.7405 ± 0.00620484 (W 0.00418776) | 3.48915 ± 0.020969 (W 0.00541703) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.154695 ± 0.000680612 (W 0.000384253) | 0.146326 ± 0.000280238 (W 0.00088201) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.159605 ± 0.0010351 (W 0.0010465) | 0.150535 ± 0.00109024 (W 0.000888296) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.267392 ± 0.00705622 (W 0.000878495) | 0.31657 ± 0.000165227 (W 0.00228993) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.251172 ± 0.0077145 (W 0.000894679) | 0.30132 ± 0.000794674 (W 0.00161962) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 14.8844 ± 0.0632482 (W 0.0435212) | 15.9064 ± 0.0295477 (W 0.0235971) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.3529 ± 0.0154494 (W 0.0246427) | 14.3722 ± 0.0319126 (W 0.00798201) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 20.6458 ± 1.05996 (W 0.0456325) | 24.1598 ± 0.100577 (W 0.0772529) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 18.0391 ± 0.122402 (W 0.0220776) | 22.7752 ± 0.209596 (W 0.0559821) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.6236 ± 0.00386933 (W 0.00144053) | 0.554582 ± 0.00848755 (W 0.00395225) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.611431 ± 0.0032805 (W 0.00103251) | 0.547183 ± 0.00944528 (W 0.00525607) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.274021 ± 0.000907322 (W 0.000832322) | 0.368168 ± 0.0015401 (W 0.00098481) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.65842 ± 0.0149918 (W 0.00502068) | 7.61399 ± 0.00931265 (W 0.00546272) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.00088 ± 0.0464243 (W 0.0097038) | 6.9017 ± 0.0175808 (W 0.00956588) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.232293 ± 0.00020664 (W 0.000957309) | 0.225142 ± 0.00216988 (W 0.00069877) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.406037 ± 0.000466083 (W 0.00211896) | 0.499864 ± 0.00133267 (W 0.00148738) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.482565 ± 0.00169418 (W 0.00278704) | 0.60692 ± 0.0021904 (W 0.00244618) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 13.6374 ± 0.066693 (W 0.00759365) | 14.5855 ± 0.100182 (W 0.0156894) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 14.9362 ± 0.00704984 (W 0.0129483) | 16.2794 ± 0.136189 (W 0.0113256) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.34709 ± 0.00704167 (W 0.00720979) | 7.29148 ± 0.0358381 (W 0.0102739) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.45283 ± 0.0289206 (W 0.00766675) | 7.32305 ± 0.0278049 (W 0.00658069) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.247622 ± 0.00125496 (W 0.000840161) | 0.239532 ± 0.00201859 (W 0.00139865) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.30264 ± 0.00407047 (W 0.00192062) | 0.297351 ± 0.0003916 (W 0.00159927) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.440427 ± 0.000905124 (W 0.00189964) | 0.684298 ± 0.000363731 (W 0.00121567) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.440926 ± 0.00117717 (W 0.00141466) | 0.685589 ± 0.000654554 (W 0.00143957) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.56995 ± 0.0255939 (W 0.00941696) | 13.1804 ± 0.0689113 (W 0.0113137) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.58061 ± 0.0281991 (W 0.00878576) | 13.1816 ± 0.0820619 (W 0.0199859) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.7557 ± 0.0306654 (W 0.0124016) | 15.1729 ± 0.0471176 (W 0.0103339) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.7192 ± 0.0304432 (W 0.00855623) | 15.1963 ± 0.0786515 (W 0.0152904) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.468335 ± 0.000205994 (W 0.00222352) | 0.705668 ± 0.00154942 (W 0.00210963) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.469705 ± 0.00202471 (W 0.0041193) | 0.704748 ± 0.00276943 (W 0.00218295) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.771026 ± 0.00555427 (W 0.00143352) | 0.92675 ± 0.0115206 (W 0.00195946) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.773616 ± 0.00977457 (W 0.00156439) | 1.01368 ± 0.00553572 (W 0.00840485) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.2828 ± 0.203245 (W 0.0226051) | 21.7257 ± 0.0606499 (W 0.0282563) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.3711 ± 0.164979 (W 0.0161203) | 21.64 ± 0.0957774 (W 0.0279674) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 22.1904 ± 0.0760491 (W 0.0249862) | 23.6765 ± 0.033655 (W 0.00994877) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 22.375 ± 0.0721424 (W 0.0219784) | 23.7198 ± 0.0602064 (W 0.035011) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.788335 ± 0.00357595 (W 0.0035311) | 0.92626 ± 0.00459915 (W 0.00124388) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.791615 ± 0.00276659 (W 0.00423775) | 1.02438 ± 0.000847119 (W 0.00453048) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122256 ± 0.000528744 (W 0.000997181) | 0.123506 ± 0.00111665 (W 0.000928779) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122256 ± 0.000605723 (W 0.00117439) | 0.123136 ± 0.000835484 (W 0.000259334) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.39454 ± 0.0167801 (W 0.0103307) | 6.37617 ± 0.0032724 (W 0.00382239) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.38097 ± 0.00378824 (W 0.00249925) | 6.3765 ± 0.0531814 (W 0.00438776) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.367289 ± 0.000444016 (W 0.000994651) | 0.602651 ± 0.0105343 (W 0.00249985) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.354839 ± 0.00117695 (W 0.00255698) | 0.339319 ± 0.00168562 (W 0.00451138) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.0279 ± 0.0373348 (W 0.0076993) | 26.2257 ± 0.0125367 (W 0.0747101) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.3628 ± 0.109418 (W 0.0435467) | 12.8923 ± 0.0406745 (W 0.023347) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.25941 ± 0.013505 (W 0.00640609) | 78.6696 ± 1.33221 (W 0.156558) | - | 🔵 colmat 8.50× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.6181 ± 0.024419 (W 0.0118671) | 15.5396 ± 0.0984077 (W 0.0191293) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.291011 ± 0.000190832 (W 0.00147917) | 2.3508 ± 0.00853227 (W 0.0107027) | - | 🔵 colmat 8.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.392398 ± 0.000523928 (W 0.00178148) | 0.440906 ± 0.000783411 (W 0.00187525) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.762975 ± 0.00135253 (W 0.00146148) | 0.876272 ± 0.00503512 (W 0.00534211) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.678349 ± 0.000485325 (W 0.00309903) | 0.665559 ± 0.00298186 (W 0.00312879) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 36.0371 ± 0.024041 (W 0.0452105) | 61.3527 ± 3.62586 (W 0.0796921) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 34.6265 ± 0.344311 (W 0.334237) | 39.7693 ± 0.0217318 (W 0.0333024) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 33.0812 ± 0.0561968 (W 0.0126447) | 34.7008 ± 0.0638898 (W 0.0771353) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 41.4865 ± 0.63195 (W 0.646992) | 54.1357 ± 0.303158 (W 0.0809004) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.509604 ± 0.00108696 (W 0.000878443) | 0.567782 ± 0.000604676 (W 0.00137976) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.9503 ± 0.00326384 (W 0.00101138) | 0.94686 ± 0.00283512 (W 0.00225353) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.802205 ± 0.00116288 (W 0.00132725) | 1.93653 ± 0.00592367 (W 0.00064907) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 22.8544 ± 0.108767 (W 0.0443441) | 51.6114 ± 0.0186575 (W 0.113476) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 21.4648 ± 0.036078 (W 0.0119395) | 21.8423 ± 0.56685 (W 0.0119503) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.826524 ± 0.0038984 (W 0.00382857) | 0.820324 ± 0.00304454 (W 0.00264762) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.21441 ± 0.0016575 (W 0.00540473) | 2.3791 ± 0.00751217 (W 0.00145523) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.30661 ± 0.0019889 (W 0.00114369) | 1.48378 ± 0.00166529 (W 0.00214649) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 47.6958 ± 1.32821 (W 0.0589098) | 78.1396 ± 3.95189 (W 0.134043) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 48.5639 ± 0.0739926 (W 0.0345907) | 53.2803 ± 0.0226387 (W 0.040762) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 23.4494 ± 0.116997 (W 0.0267253) | 23.0287 ± 0.0475789 (W 0.0121772) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 23.6711 ± 0.0432745 (W 0.0355926) | 30.0215 ± 2.6189 (W 0.164943) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.864622 ± 0.00136688 (W 0.00351629) | 0.858673 ± 0.00208539 (W 0.00140963) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.730167 ± 0.0030907 (W 0.00122791) | 0.818005 ± 0.00792248 (W 0.00311636) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.869502 ± 0.00174608 (W 0.00305772) | 1.16573 ± 0.00327008 (W 0.00342414) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.870542 ± 0.00319123 (W 0.00237503) | 1.16882 ± 0.00118267 (W 0.00380369) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.8524 ± 0.0508757 (W 0.0377391) | 32.6753 ± 0.0454604 (W 0.0213268) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.8591 ± 0.036728 (W 0.0169961) | 32.6556 ± 0.000857378 (W 0.0206082) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.8533 ± 0.0383499 (W 0.0101626) | 28.557 ± 0.0134297 (W 0.0117419) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.8652 ± 0.0205837 (W 0.0226312) | 28.6159 ± 0.0385429 (W 0.0100214) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.819585 ± 0.000889005 (W 0.00117976) | 1.1018 ± 0.000710422 (W 0.00128276) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.820154 ± 0.00164898 (W 0.0017303) | 1.1021 ± 0.0013329 (W 0.00149685) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.53354 ± 0.00356106 (W 0.00442755) | 1.72088 ± 0.000606853 (W 0.00302312) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.53778 ± 0.00159211 (W 0.00432314) | 1.72832 ± 0.00206944 (W 0.00249217) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 56.8847 ± 0.0508381 (W 0.0245554) | 60.7716 ± 0.0177231 (W 0.0343699) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 57.0692 ± 0.0560887 (W 0.0366946) | 60.8069 ± 0.0258947 (W 0.0329689) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 53.1107 ± 0.024334 (W 0.0467374) | 57.1597 ± 0.0870912 (W 0.054402) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 53.1709 ± 0.184123 (W 0.0555403) | 57.1582 ± 0.0571839 (W 0.0495281) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.49504 ± 0.00186213 (W 0.00222398) | 1.71199 ± 0.00181373 (W 0.00198982) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.49707 ± 0.00131114 (W 0.00244855) | 1.71927 ± 0.0170895 (W 0.00200023) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.405327 ± 0.000676181 (W 0.000989905) | 0.407108 ± 0.00108806 (W 0.00172741) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.404587 ± 0.000758573 (W 0.00169465) | 0.405647 ± 0.00324781 (W 0.0010498) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 23.8423 ± 0.187975 (W 0.0332606) | 23.5289 ± 0.0211555 (W 0.0107763) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 23.7598 ± 0.179642 (W 0.076151) | 23.5832 ± 0.0503037 (W 0.0183363) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.262152 ± 0.000423202 (W 0.00138157) | 0.271941 ± 0.00210701 (W 0.00255308) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.272361 ± 0.00145279 (W 0.00233333) | 0.281761 ± 0.00103317 (W 0.0014783) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.51967 ± 0.0100647 (W 0.0105993) | 8.64245 ± 0.0155323 (W 0.0057215) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.65614 ± 0.00726791 (W 0.00651608) | 8.75733 ± 0.0222504 (W 0.00780462) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.79459 ± 0.0127493 (W 0.0135651) | 9.27201 ± 0.0225782 (W 0.00634932) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 9.99285 ± 0.0195007 (W 0.0125077) | 9.2679 ± 0.0251311 (W 0.0121541) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.303661 ± 0.00066109 (W 0.00106762) | 0.29423 ± 0.000895115 (W 0.00103659) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.313521 ± 0.000258083 (W 0.00100099) | 0.30367 ± 0.000348884 (W 0.00143939) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.595171 ± 0.00109074 (W 0.00106173) | 0.604411 ± 0.001485 (W 0.00176352) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.599392 ± 0.00107182 (W 0.00125767) | 0.610451 ± 0.0015119 (W 0.00204491) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 34.3802 ± 0.0117516 (W 0.028295) | 34.9797 ± 0.00719499 (W 0.0148646) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 32.9188 ± 0.0188005 (W 0.035078) | 33.5177 ± 0.00370084 (W 0.032845) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 41.9337 ± 0.0166798 (W 0.101955) | 52.2958 ± 0.101016 (W 0.0515105) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 37.8464 ± 0.333302 (W 0.428484) | 47.865 ± 0.0839026 (W 0.0672883) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.878583 ± 0.0449657 (W 0.000867989) | 0.807154 ± 0.259218 (W 0.0033969) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.863582 ± 0.00406085 (W 0.00099245) | 0.799085 ± 0.000924455 (W 0.00320884) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.62619 ± 0.00313243 (W 0.00126014) | 0.772775 ± 0.0016044 (W 0.00125363) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 19.6109 ± 0.00583603 (W 0.0100413) | 21.0497 ± 0.0288297 (W 0.00651035) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 19.7628 ± 0.051092 (W 0.0222597) | 20.0002 ± 0.0385435 (W 0.0124566) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.609071 ± 0.00243968 (W 0.001143) | 0.6163 ± 0.000852837 (W 0.00143478) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.0501 ± 0.0010929 (W 0.00141258) | 1.19958 ± 0.001615 (W 0.00128358) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.22682 ± 0.00510612 (W 0.00286599) | 1.43475 ± 0.0045608 (W 0.00190832) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 44.1578 ± 0.0558393 (W 0.0219509) | 45.6587 ± 0.0570678 (W 0.0234811) | - | · | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 46.6896 ± 0.0561176 (W 0.0257362) | 48.9453 ± 0.0282915 (W 0.0553346) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 20.9642 ± 0.0466014 (W 0.01779) | 21.2103 ± 0.0275712 (W 0.0237494) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 20.9467 ± 0.043161 (W 0.0256705) | 21.6411 ± 0.0302937 (W 0.0119155) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.645139 ± 0.00223388 (W 0.0014339) | 0.655519 ± 0.00424025 (W 0.00147629) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.654709 ± 0.00145935 (W 0.00164534) | 0.668149 ± 0.00109436 (W 0.0014649) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.821064 ± 0.00226615 (W 0.004105) | 1.10111 ± 0.000525192 (W 0.00140615) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.820014 ± 0.00106354 (W 0.000905794) | 1.09979 ± 0.00147524 (W 0.00153237) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.8298 ± 0.0168372 (W 0.0154629) | 28.6158 ± 0.00625173 (W 0.0299704) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.8184 ± 0.0370155 (W 0.0142142) | 28.5984 ± 0.0105419 (W 0.0184442) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.8908 ± 0.021764 (W 0.0283881) | 32.6627 ± 0.0137377 (W 0.0235475) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.8476 ± 0.0301042 (W 0.0386664) | 32.6729 ± 0.0287215 (W 0.02101) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.871543 ± 0.000989514 (W 0.00602547) | 1.15609 ± 0.00388786 (W 0.00331159) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.874392 ± 0.00476171 (W 0.004552) | 1.15842 ± 0.00213394 (W 0.00207118) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.48626 ± 0.00255946 (W 0.00882443) | 1.69391 ± 0.0015469 (W 0.0027265) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.48622 ± 0.00368601 (W 0.00229468) | 1.70123 ± 0.000760037 (W 0.00143042) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 52.7251 ± 0.0819264 (W 0.0261923) | 56.8524 ± 0.0284826 (W 0.035699) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 53.0186 ± 0.0773779 (W 0.0416781) | 56.9319 ± 0.0261133 (W 0.0275977) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 57.0313 ± 0.0508317 (W 0.0301639) | 60.9984 ± 0.18913 (W 0.0827209) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 57.2131 ± 0.0439374 (W 0.0442514) | 60.9775 ± 0.0460812 (W 0.0622197) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.56009 ± 0.00083682 (W 0.00819812) | 1.73889 ± 0.00325406 (W 0.00307309) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.56351 ± 0.00167544 (W 0.00692925) | 1.74427 ± 0.00221002 (W 0.001698) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.430266 ± 0.0009847 (W 0.00154373) | 0.430527 ± 0.000877996 (W 0.00135556) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.429107 ± 0.0015227 (W 0.000999826) | 0.428436 ± 0.000808022 (W 0.00139633) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 23.9832 ± 0.0297188 (W 0.0223537) | 24.0528 ± 0.0181278 (W 0.0186928) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.041 ± 0.0467116 (W 0.0234838) | 24.0625 ± 0.00864358 (W 0.0257759) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `solve/1024x64`, `solve/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `solve/256x4096`, `solve/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `aed2f0749989b6dea3bbf54b761d1c0f923e620a3e8640bdf2fce17328a11182`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 1 --label p276.2-small-aocl-t1-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T023658Z-p276.2-small-aocl-t1-a/`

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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 24 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2951688 kHz, mean 2977336.918 kHz, median 2977635.0 kHz; max 44 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 6549 sample(s))
</details>

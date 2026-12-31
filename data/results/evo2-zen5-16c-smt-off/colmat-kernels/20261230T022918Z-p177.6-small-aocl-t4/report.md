# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-30T03:33:08.209068Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.99%, worst 389.43% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 285 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.46%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00121 ± 1.73205e-05 (W 1.8061e-05) | 0.002029 ± 3.76431e-05 (W 0.000141527) | 0.00089 ± 1.52753e-05 (W 2.40832e-05) | 🔵 colmat 1.68× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00266 ± 5.85947e-05 (W 8.98566e-05) | 0.010729 ± 0.00053147 (W 0.000623165) | 0.00337 ± 9.60902e-05 (W 9.93982e-05) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006109 ± 4.00042e-05 (W 3.36482e-05) | 0.023179 ± 0.00842158 (W 0.00914138) | 0.00674 ± 0.000104083 (W 6.19855e-05) | 🔵 colmat 3.79× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 1.10× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01389 ± 7.95005e-05 (W 5.83121e-05) | 0.051258 ± 0.000556444 (W 0.0119986) | 0.013559 ± 3.05505e-05 (W 8.07917e-05) | 🔵 colmat 3.69× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042179 ± 0.000115902 (W 4.93386e-05) | 0.078457 ± 0.00179012 (W 0.00170381) | 0.039968 ± 0.000170608 (W 7.9764e-05) | 🔵 colmat 1.86× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097386 ± 0.000203299 (W 0.00015575) | 0.126356 ± 0.0080458 (W 0.0110848) | 0.099577 ± 0.00518895 (W 0.000786416) | 🔵 colmat 1.30× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32088 ± 0.00122231 (W 0.00199092) | 0.32701 ± 0.00336555 (W 0.00407443) | 0.34319 ± 0.0230377 (W 0.00108281) | · | · | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.783105 ± 0.00315034 (W 0.00389731) | 0.783105 ± 0.00215562 (W 0.00368339) | 1.11584 ± 0.0189059 (W 0.00982869) | · | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60435 ± 0.0210911 (W 0.0069769) | 2.60271 ± 0.00620069 (W 0.00698818) | 3.06966 ± 0.0411611 (W 0.00651642) | · | 🔵 colmat 1.18× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.134495 ± 0.000984536 (W 0.00103713) | 0.186984 ± 0.000647482 (W 0.00118774) | 0.113117 ± 0.000387892 (W 0.000367482) | 🔵 colmat 1.39× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.144255 ± 0.00448356 (W 0.000669835) | 0.207733 ± 0.00775129 (W 0.00201398) | 0.173965 ± 0.0132301 (W 0.00150805) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.098607 ± 0.000967178 (W 0.000211746) | 0.120046 ± 0.000697209 (W 0.00219822) | 0.097947 ± 0.000969347 (W 0.000797954) | 🔵 colmat 1.22× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107697 ± 0.000853834 (W 0.00126162) | 0.119186 ± 0.000589619 (W 0.00141129) | 0.127866 ± 0.00422586 (W 0.00094238) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0012 ± 1e-05 (W 1.14018e-05) | 0.00205 ± 8.0829e-05 (W 7.35677e-05) | 0.00088 ± 2.51661e-05 (W 2.68328e-05) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00256 ± 6.1101e-05 (W 1.92146e-05) | 0.010819 ± 0.000319197 (W 0.000571412) | 0.00333 ± 5.50757e-05 (W 7.34384e-05) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00604 ± 3.10966e-05 (W 3.994e-05) | 0.038359 ± 0.0087259 (W 0.0085153) | 0.00674 ± 0.000113578 (W 6.16863e-05) | 🔵 colmat 6.35× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01385 ± 0.00011662 (W 5.10715e-05) | 0.050538 ± 0.00612985 (W 0.00924312) | 0.01359 ± 4.50925e-05 (W 0.000113015) | 🔵 colmat 3.65× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042029 ± 0.000140607 (W 0.000138367) | 0.078757 ± 0.000600991 (W 0.00310685) | 0.039838 ± 4.63717e-05 (W 9.68726e-05) | 🔵 colmat 1.87× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.097887 ± 0.000287066 (W 0.000167242) | 0.126856 ± 0.00212495 (W 0.00890279) | 0.102237 ± 0.00581861 (W 0.000539936) | 🔵 colmat 1.30× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32137 ± 0.00143855 (W 0.00113797) | 0.329159 ± 0.00438501 (W 0.00397135) | 0.31738 ± 0.00506206 (W 0.00149767) | · | · |  |
| `gemm/512x512x512/b1` | 0.785395 ± 0.00303427 (W 0.00203635) | 0.782266 ± 0.00178433 (W 0.00207091) | 1.13766 ± 0.0175831 (W 0.0148165) | · | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 2.60286 ± 0.00616243 (W 0.00758024) | 2.60223 ± 0.00226365 (W 0.00845633) | 2.64274 ± 0.276575 (W 0.00479363) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.095947 ± 0.000237557 (W 0.000261687) | 0.405157 ± 0.00292211 (W 0.00433479) | 0.100717 ± 0.000636344 (W 0.00139226) | 🔵 colmat 4.22× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.144435 ± 0.00462078 (W 0.00188597) | 0.186834 ± 0.0113074 (W 0.00168792) | 0.186464 ± 0.0114291 (W 0.0070598) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.107437 ± 0.00260935 (W 0.000228517) | 0.119667 ± 0.000799325 (W 0.000992809) | 0.130276 ± 0.00315107 (W 0.00096012) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097917 ± 0.00154971 (W 0.00101612) | 0.120656 ± 0.000687697 (W 0.00125496) | 0.097797 ± 0.000629325 (W 0.000293206) | 🔵 colmat 1.23× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 3.51188e-05 (W 7.20153e-05) | 0.00328 ± 1.1547e-05 (W 3.52023e-05) | 0.00255 ± 3.95011e-05 (W 5.47832e-05) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00716 ± 3.9879e-05 (W 4.14994e-05) | 0.019809 ± 0.000854244 (W 0.00202873) | 0.00782 ± 2.3388e-05 (W 7.84939e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0207 ± 1.51767e-05 (W 1.94242e-05) | 0.042119 ± 0.000177455 (W 0.00137972) | 0.021479 ± 4.78226e-05 (W 9.52591e-05) | 🔵 colmat 2.03× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047019 ± 0.000179258 (W 4.47359e-05) | 0.065858 ± 0.00276266 (W 0.00170071) | 0.049439 ± 0.0001205 (W 0.000277015) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.155895 ± 0.000453689 (W 0.000519788) | 0.159155 ± 0.00118264 (W 0.00155957) | 0.165085 ± 0.00129167 (W 0.00108862) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.376818 ± 0.00572045 (W 0.0018633) | 0.381278 ± 0.000919474 (W 0.00158752) | 0.474545 ± 0.00168797 (W 0.00181082) | · | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23618 ± 0.00220123 (W 0.00306547) | 1.2332 ± 0.00192429 (W 0.00487354) | 1.32787 ± 0.00431722 (W 0.00294234) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.93045 ± 0.0150933 (W 0.00474679) | 2.92604 ± 0.00647509 (W 0.00409546) | 3.7572 ± 0.00714147 (W 0.00860435) | · | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0049 ± 0.0789309 (W 0.00914962) | 9.9808 ± 0.0532804 (W 0.0278247) | 12.6619 ± 0.0271657 (W 0.00697336) | · | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.385648 ± 0.00719671 (W 0.00173598) | 0.558322 ± 0.00202621 (W 0.00221152) | 0.397968 ± 0.00868568 (W 0.00156277) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.408957 ± 0.00385903 (W 0.00181366) | 0.488184 ± 0.00769385 (W 0.00458168) | 0.366229 ± 0.00861272 (W 0.00201522) | 🔵 colmat 1.19× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.375618 ± 0.00211851 (W 0.000875116) | 0.406257 ± 0.00274382 (W 0.00456572) | 0.392498 ± 0.000478226 (W 0.00186897) | 🔵 colmat 1.08× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382398 ± 0.000556274 (W 0.00166573) | 0.398397 ± 0.00176671 (W 0.00144099) | 0.470076 ± 0.106162 (W 0.00177731) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00169 ± 4.50925e-05 (W 3.67723e-05) | 0.00326 ± 2e-05 (W 3.36155e-05) | 0.00252 ± 6.65833e-05 (W 7.36885e-05) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00715 ± 1.52753e-05 (W 3.10838e-05) | 0.019249 ± 0.000546111 (W 0.00155503) | 0.007809 ± 3.5171e-05 (W 0.000653323) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` (marginal: spread 0.99 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020779 ± 5.22526e-05 (W 5.31159e-05) | 0.042758 ± 0.00093161 (W 0.00257352) | 0.021389 ± 0.000105832 (W 8.69494e-05) | 🔵 colmat 2.06× faster than `faer` | · |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046978 ± 0.000136346 (W 7.85449e-05) | 0.065708 ± 0.000725465 (W 0.00161148) | 0.049469 ± 9.11062e-05 (W 0.000139815) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.156185 ± 0.00074023 (W 0.000271514) | 0.160025 ± 0.000793725 (W 0.00110486) | 0.164255 ± 0.00161274 (W 0.000857526) | · | 🔵 colmat 1.05× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.371159 ± 0.00440161 (W 0.00158947) | 0.381458 ± 0.0009943 (W 0.00206315) | 0.477105 ± 0.00067471 (W 0.00116877) | · | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 1.23502 ± 0.00168146 (W 0.00397153) | 1.23334 ± 0.00148244 (W 0.00456302) | 1.33007 ± 0.00834001 (W 0.00398741) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.92185 ± 0.00079467 (W 0.0041009) | 2.91698 ± 0.0059727 (W 0.00400407) | 3.77913 ± 0.0131291 (W 0.0126512) | · | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 9.93671 ± 0.0219224 (W 0.00890685) | 9.97045 ± 0.0283847 (W 0.0159646) | 12.7277 ± 0.0158916 (W 0.0112711) | · | 🔵 colmat 1.28× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.346 ± 0.00122953 (W 0.00170774) | 0.982749 ± 0.00333386 (W 0.00358844) | 0.391978 ± 0.000405832 (W 0.0015922) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.408347 ± 0.00187733 (W 0.00222612) | 0.463326 ± 0.00329448 (W 0.00373206) | 0.425206 ± 0.00531073 (W 0.0022859) | 🔵 colmat 1.13× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.380918 ± 0.00261664 (W 0.0067968) | 0.397247 ± 0.00110135 (W 0.00198461) | 0.469635 ± 0.00779123 (W 0.00189803) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.375798 ± 0.00325565 (W 0.0012665) | 0.410018 ± 0.00429687 (W 0.00448483) | 0.392558 ± 0.000626826 (W 0.00119084) | 🔵 colmat 1.09× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 0 (W 3.06301e-05) | 0.00166 ± 0.000110151 (W 9.52365e-05) | 0.00186 ± 7.81025e-05 (W 6.81909e-05) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00196 ± 6.08276e-05 (W 0.000135757) | 0.00581 ± 0.000310532 (W 0.000515216) | 0.00302 ± 3.4641e-05 (W 6.89202e-05) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00346 ± 2.08167e-05 (W 3.64692e-05) | 0.019709 ± 0.000459903 (W 0.000505557) | 0.00483 ± 4.20357e-05 (W 8.96616e-05) | 🔵 colmat 5.70× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00683 ± 9.66282e-05 (W 3.46598e-05) | 0.044628 ± 0.000626881 (W 0.00356834) | 0.007729 ± 4.59021e-05 (W 7.43189e-05) | 🔵 colmat 6.53× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02108 ± 9.48701e-05 (W 4.15488e-05) | 0.114836 ± 0.00142728 (W 0.0237831) | 0.02737 ± 5.32948e-05 (W 0.000114779) | 🔵 colmat 5.45× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050789 ± 0.000164531 (W 0.000278063) | 0.127546 ± 0.00732263 (W 0.0113411) | 0.048279 ± 0.000168277 (W 7.31116e-05) | 🔵 colmat 2.51× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158325 ± 0.000418904 (W 0.0011223) | 0.230063 ± 0.000665157 (W 0.00455804) | 0.154115 ± 0.000731348 (W 0.0009446) | 🔵 colmat 1.45× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.372148 ± 0.00219523 (W 0.00123681) | 0.441786 ± 0.0108887 (W 0.0168267) | 0.479165 ± 0.0317486 (W 0.00225207) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 1.29107 ± 0.000321466 (W 0.00615723) | 1.29364 ± 0.00272072 (W 0.0043541) | 1.33392 ± 0.00413598 (W 0.00570592) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064478 ± 0.000312143 (W 0.000232637) | 0.177384 ± 0.00107604 (W 0.000975498) | 0.054099 ± 0.000226606 (W 0.000904462) | 🔵 colmat 2.75× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.049499 ± 0.000453053 (W 0.000185246) | 0.084427 ± 0.000955528 (W 0.000977128) | 0.049239 ± 0.000212431 (W 0.000717997) | 🔵 colmat 1.71× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.048059 ± 0.000647868 (W 0.00080117) | 0.060878 ± 0.00062554 (W 0.000670022) | 0.047558 ± 7.82326e-05 (W 0.000103296) | 🔵 colmat 1.27× faster than `faer` | · |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052198 ± 0.00223467 (W 0.000169912) | 0.065848 ± 0.00122769 (W 0.00239082) | 0.059078 ± 0.000941223 (W 0.00121153) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 3.20936e-05) | 0.00172 ± 4.3589e-05 (W 6.68581e-05) | 0.00184 ± 1.52753e-05 (W 4.84768e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00189 ± 1.52753e-05 (W 8.34865e-05) | 0.00596 ± 0.000294461 (W 0.000950085) | 0.00302 ± 3.78594e-05 (W 5.45179e-05) | 🔵 colmat 3.15× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00341 ± 3.40637e-05 (W 4.21213e-05) | 0.019519 ± 0.000155532 (W 0.000791384) | 0.00483 ± 4.16333e-05 (W 8.63782e-05) | 🔵 colmat 5.72× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00672 ± 6.12127e-05 (W 4.63271e-05) | 0.044258 ± 0.000561469 (W 0.0047623) | 0.00772 ± 3.4641e-05 (W 6.10844e-05) | 🔵 colmat 6.59× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02109 ± 3.17857e-05 (W 3.16433e-05) | 0.114936 ± 0.00141282 (W 0.0193839) | 0.027399 ± 0.000133717 (W 0.000139177) | 🔵 colmat 5.45× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.050669 ± 0.000147751 (W 0.000224199) | 0.116367 ± 0.00113602 (W 0.0120056) | 0.048249 ± 0.000155017 (W 0.000676781) | 🔵 colmat 2.30× faster than `faer` | · |  |
| `gemm/384x384x384/b1` | 0.158165 ± 0.000793242 (W 0.000213495) | 0.226353 ± 0.00201286 (W 0.00475279) | 0.154815 ± 0.000582866 (W 0.0012306) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/512x512x512/b1` | 0.370598 ± 0.0018397 (W 0.00140837) | 0.447956 ± 0.0026241 (W 0.0168719) | 0.497794 ± 0.0118998 (W 0.00333632) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 1.29243 ± 0.00220195 (W 0.00656038) | 1.29036 ± 0.010469 (W 0.00284716) | 1.34479 ± 0.00710967 (W 0.00526012) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084897 ± 0.000968624 (W 0.000151711) | 0.239682 ± 0.00106208 (W 0.00460822) | 0.126346 ± 0.000426158 (W 0.000584051) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.057838 ± 0.000456016 (W 0.00016258) | 0.067198 ± 0.000163707 (W 0.000347082) | 0.057908 ± 0.000629238 (W 0.000670246) | 🔵 colmat 1.16× faster than `faer` | · |  |
| `gemm/4096x64x64/b1` | 0.052248 ± 0.000861863 (W 0.00010872) | 0.065977 ± 0.00186827 (W 0.00167103) | 0.059618 ± 0.000960746 (W 0.000828106) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048329 ± 0.000612977 (W 5.63045e-05) | 0.060868 ± 0.000378021 (W 0.00072244) | 0.047579 ± 0.000188813 (W 0.000108259) | 🔵 colmat 1.26× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0018 ± 5.03322e-05 (W 1.9804e-05) | 0.0028 ± 1.52753e-05 (W 0.000145774) | 0.00214 ± 4.04145e-05 (W 7.85493e-05) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0039 ± 4.08697e-05 (W 2.89517e-05) | 0.013219 ± 0.000395462 (W 0.00070031) | 0.004669 ± 2.28108e-05 (W 8.78191e-05) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010799 ± 3.19427e-05 (W 5.61899e-05) | 0.043088 ± 0.000529047 (W 0.00116767) | 0.011419 ± 2.3388e-05 (W 9.09412e-05) | 🔵 colmat 3.99× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024979 ± 5.85947e-05 (W 5.42052e-05) | 0.049939 ± 0.00646951 (W 0.00872349) | 0.02512 ± 4.89932e-05 (W 7.52994e-05) | 🔵 colmat 2.00× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077948 ± 7.35323e-05 (W 0.000129786) | 0.108456 ± 0.00113346 (W 0.00194698) | 0.077558 ± 0.000251064 (W 0.000865269) | 🔵 colmat 1.39× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.183985 ± 0.000881696 (W 0.00143682) | 0.212623 ± 0.00138924 (W 0.00640291) | 0.189304 ± 0.00568783 (W 0.00134345) | 🔵 colmat 1.16× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.614151 ± 0.00364559 (W 0.00148809) | 0.61659 ± 0.00122718 (W 0.00353392) | 0.610041 ± 0.00048645 (W 0.00115462) | · | · |  |
| `gemm/512x512x512/b1` | 1.48256 ± 0.000475202 (W 0.00325782) | 1.48008 ± 0.00336951 (W 0.00489805) | 2.2115 ± 0.00492873 (W 0.0109963) | · | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.93968 ± 0.00123488 (W 0.00695461) | 4.95498 ± 0.0167816 (W 0.0104711) | 5.14501 ± 0.0514583 (W 0.0158585) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209803 ± 0.000791404 (W 0.00159906) | 0.281971 ± 0.00112349 (W 0.000859527) | 0.208154 ± 0.000465224 (W 0.0010026) | 🔵 colmat 1.34× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.205094 ± 0.00155718 (W 0.00106087) | 0.261822 ± 0.00502245 (W 0.00857344) | 0.192154 ± 0.00094016 (W 0.00089709) | 🔵 colmat 1.28× faster than `faer` | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.194254 ± 0.00019975 (W 0.00130031) | 0.216474 ± 0.000192095 (W 0.00135228) | 0.183355 ± 0.000809154 (W 0.000870248) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195384 ± 0.00314859 (W 0.00100691) | 0.205324 ± 0.000510033 (W 0.001285) | 0.244363 ± 0.00103185 (W 0.00136355) | · | 🔵 colmat 1.25× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00138 ± 4.16333e-05 (W 1.30384e-05) | 0.00277 ± 2.04206e-05 (W 0.000136126) | 0.00216 ± 2.51661e-05 (W 0.000154661) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00389 ± 8.14453e-05 (W 2.70185e-05) | 0.01324 ± 0.00035512 (W 0.0007138) | 0.00467 ± 2.08167e-05 (W 0.000126013) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01083 ± 6.1403e-05 (W 2.05256e-05) | 0.043098 ± 0.000110092 (W 0.000608184) | 0.01141 ± 2.04206e-05 (W 0.000104117) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025019 ± 5.85947e-05 (W 3.64033e-05) | 0.048298 ± 0.00583483 (W 0.0070869) | 0.025249 ± 0.000130512 (W 0.000105471) | 🔵 colmat 1.93× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077868 ± 0.000118773 (W 8.40315e-05) | 0.111016 ± 0.000200517 (W 0.00486375) | 0.077658 ± 0.000176976 (W 0.000364763) | 🔵 colmat 1.43× faster than `faer` | · |  |
| `gemm/256x256x256/b1` | 0.184424 ± 0.000869329 (W 0.00125657) | 0.212933 ± 0.001249 (W 0.00684911) | 0.191074 ± 0.0130321 (W 0.000784939) | 🔵 colmat 1.15× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.613181 ± 0.00296718 (W 0.00178956) | 0.61754 ± 0.00104819 (W 0.00193163) | 0.610891 ± 0.00207422 (W 0.0016434) | · | · |  |
| `gemm/512x512x512/b1` | 1.47688 ± 0.00186968 (W 0.00356092) | 1.47971 ± 0.00383237 (W 0.00336323) | 2.20616 ± 0.0116191 (W 0.00502041) | · | 🔵 colmat 1.49× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 4.93839 ± 0.0133458 (W 0.00345111) | 4.93872 ± 0.00941055 (W 0.00406043) | 5.07997 ± 0.0393508 (W 0.0126033) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202104 ± 0.000537197 (W 0.00133581) | 0.515934 ± 0.00201966 (W 0.0050763) | 0.174024 ± 0.000612454 (W 0.00132621) | 🔵 colmat 2.55× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.204634 ± 0.000975027 (W 0.00140385) | 0.232632 ± 0.00192606 (W 0.00191236) | 0.220733 ± 0.00371562 (W 0.00227481) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.192974 ± 0.00266504 (W 0.00105843) | 0.205093 ± 0.000954343 (W 0.00113228) | 0.245452 ± 0.00295526 (W 0.00149051) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193864 ± 0.000310698 (W 0.00116434) | 0.217083 ± 0.00146766 (W 0.00171317) | 0.182614 ± 0.000181751 (W 0.00103057) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00474 ± 5.50757e-05 (W 1.89526e-05) | 0.005249 ± 8.12219e-05 (W 2.36897e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00595 ± 6.65833e-05 (W 5.95836e-05) | 0.00494 ± 2.5632e-05 (W 4.82514e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017799 ± 0.0001505 (W 0.000172442) | 0.023709 ± 0.000265029 (W 9.77405e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.0209 ± 0.00014121 (W 0.000106091) | 0.019729 ± 0.000983158 (W 0.00102691) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.042488 ± 0.000679336 (W 0.000892912) | 0.056798 ± 0.000500233 (W 0.000676824) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.041409 ± 0.000190788 (W 0.000304628) | 0.047598 ± 0.000513086 (W 0.00146746) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.073968 ± 0.00112948 (W 0.00135074) | 0.180544 ± 0.00342788 (W 0.00201748) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.073118 ± 0.00103326 (W 0.000561956) | 0.097047 ± 0.00181464 (W 0.00244406) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.233662 ± 0.000540972 (W 0.00147691) | 1.53736 ± 0.00938069 (W 0.0321484) | - | 🔵 colmat 6.58× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.442946 ± 0.00359323 (W 0.00375851) | 0.505994 ± 0.00402396 (W 0.00351275) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.9648 ± 0.00479618 (W 0.00239294) | 9.50253 ± 0.388584 (W 0.404636) | - | 🔵 colmat 9.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.85462 ± 0.0208687 (W 0.0040651) | 3.93465 ± 0.0109747 (W 0.0299469) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.176444 ± 0.000156205 (W 0.00160428) | 0.591971 ± 0.00638571 (W 0.00610113) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.196893 ± 0.00113014 (W 0.00149289) | 0.27802 ± 0.00539924 (W 0.00242871) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.7309 ± 0.0485974 (W 0.00637931) | 22.2859 ± 0.195355 (W 0.0646394) | - | 🔵 colmat 8.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.59387 ± 0.0229438 (W 0.0214974) | 7.99628 ± 0.0255016 (W 0.016062) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.7044 ± 0.0726919 (W 0.0052044) | 28.9912 ± 6.7933 (W 7.37237) | - | 🔵 colmat 17.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.03056 ± 0.127225 (W 0.132204) | 13.4184 ± 28.959 (W 0.75864) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075437 ± 0.000351796 (W 0.00170779) | 1.09651 ± 0.254068 (W 0.206168) | - | 🔵 colmat 14.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.143696 ± 0.0012674 (W 0.00109825) | 0.254242 ± 0.0103773 (W 0.0130615) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00669 ± 6.35085e-05 (W 5.17803e-05) | 0.00571 ± 1.12694e-05 (W 3.39146e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00868 ± 3.59212e-05 (W 4.44657e-05) | 0.00693 ± 2.88675e-05 (W 5.44353e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.031039 ± 7.76745e-05 (W 8.15475e-05) | 0.028799 ± 0.000297714 (W 8.13634e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.036099 ± 9.29157e-05 (W 6.59257e-05) | 0.030989 ± 0.000261024 (W 0.000103586) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.105137 ± 0.00171068 (W 0.00145124) | 0.085457 ± 0.000245011 (W 0.000159907) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.119206 ± 0.00104697 (W 0.00174277) | 0.089317 ± 0.000130767 (W 0.00146127) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205023 ± 0.00115317 (W 0.00101094) | 0.209834 ± 0.00103944 (W 0.00120523) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.223083 ± 0.000509542 (W 0.000838298) | 0.206693 ± 0.000345558 (W 0.00142985) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.780226 ± 0.00487858 (W 0.00198964) | 2.08825 ± 0.00576001 (W 0.00651558) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.97807 ± 0.00406301 (W 0.00271204) | 1.84721 ± 0.00374394 (W 0.0063999) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.39116 ± 0.00839386 (W 0.00579593) | 12.33 ± 0.0758381 (W 0.0180567) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.29564 ± 0.00971859 (W 0.0101862) | 12.0241 ± 0.62531 (W 0.0163528) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.332819 ± 0.00182448 (W 0.00136889) | 0.805664 ± 0.0013703 (W 0.00190816) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.357819 ± 0.00074715 (W 0.00180856) | 0.545722 ± 0.000939261 (W 0.00245826) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.68064 ± 0.0451975 (W 0.016122) | 32.0719 ± 0.0811868 (W 0.026738) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 9.75845 ± 0.0433123 (W 0.0647167) | 16.2006 ± 0.272058 (W 0.0755104) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.32627 ± 0.0185578 (W 0.0113929) | 10.4905 ± 0.0836373 (W 0.0180796) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 12.6667 ± 0.0960138 (W 0.0254141) | 28.3293 ± 2.02649 (W 0.390136) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.241862 ± 0.00047571 (W 0.00171281) | 0.514124 ± 0.000890749 (W 0.00271674) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.550313 ± 0.00275139 (W 0.00181902) | 0.828974 ± 0.00728344 (W 0.00387361) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00259 ± 5.7735e-06 (W 2.04939e-05) | 0.00273 ± 6.08276e-06 (W 1.73205e-05) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00221 ± 2.08167e-05 (W 2.69481e-05) | 0.00212 ± 0.000138349 (W 4.56421e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008589 ± 7.54343e-05 (W 3.72988e-05) | 0.019569 ± 0.000253246 (W 1.49766e-05) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00763 ± 6.08276e-06 (W 8.22271e-05) | 0.010119 ± 0.000751423 (W 4.29802e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018779 ± 0.000100167 (W 7.05004e-05) | 0.032459 ± 0.000135031 (W 0.00376584) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01793 ± 8.90524e-05 (W 9.64069e-05) | 0.023119 ± 0.000939486 (W 0.00031801) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029329 ± 0.000216564 (W 0.000138384) | 0.063148 ± 0.0368454 (W 0.0276548) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034389 ± 0.00010504 (W 0.00037822) | 0.052188 ± 0.000692655 (W 0.00135056) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.100217 ± 0.000331286 (W 0.000430182) | 0.418547 ± 0.0256555 (W 0.0324598) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.132395 ± 0.00069925 (W 0.000411641) | 0.235063 ± 0.0120751 (W 0.0146852) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.417306 ± 0.00399322 (W 0.00193786) | 1.31776 ± 0.0273217 (W 0.0462076) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.537563 ± 0.00980786 (W 0.00178618) | 2.03233 ± 0.341231 (W 0.0203338) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 1e-05 (W 1.87083e-05) | 0.00045 ± 5.7735e-06 (W 1.51658e-05) | 0.00064 ± 0 (W 1.64317e-05) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00115 ± 1e-05 (W 2.30217e-05) | 0.00102 ± 1e-05 (W 1.51658e-05) | 0.00121 ± 1e-05 (W 1.64317e-05) | 🔴 colmat 1.13× slower than `faer` | 🔵 colmat 1.05× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00205 ± 3.05505e-05 (W 3.91152e-05) | 0.00185 ± 1e-05 (W 4.1282e-05) | 0.0018 ± 5.7735e-06 (W 2.23607e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00302 ± 1.1547e-05 (W 4.30116e-05) | 0.00283 ± 2e-05 (W 4.97996e-05) | 0.00241 ± 5.7735e-06 (W 2.09093e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00792 ± 4.16333e-05 (W 8.98454e-05) | 0.007709 ± 6.6335e-05 (W 4.6521e-05) | 0.00536 ± 2.88675e-05 (W 3.08577e-05) | · | 🔴 colmat 1.48× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.020899 ± 0.000310859 (W 0.000144119) | 0.021839 ± 0.000671461 (W 0.000157729) | 0.019819 ± 0.000139954 (W 0.000182858) | · | 🔴 colmat 1.05× slower than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00496 ± 4.04145e-05 (W 4.0917e-05) | 0.00559 ± 3.05505e-05 (W 1.91364e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00694 ± 1e-05 (W 7.29191e-05) | 0.00557 ± 2e-05 (W 3.22056e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01707 ± 0.00038553 (W 0.000244285) | 0.024649 ± 0.000323471 (W 0.00059454) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022369 ± 1.52753e-05 (W 0.000100823) | 0.02 ± 0.000611776 (W 0.000771487) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.034619 ± 0.000456545 (W 0.00035033) | 0.054859 ± 0.000190815 (W 0.000476152) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.043919 ± 0.000276225 (W 0.000160933) | 0.046319 ± 0.000464432 (W 0.000371017) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.057418 ± 0.00044652 (W 0.00034634) | 0.143016 ± 0.00429649 (W 0.00212087) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.074368 ± 0.000355949 (W 0.000249816) | 0.094227 ± 0.00287655 (W 0.00162122) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.233023 ± 0.000843267 (W 0.00107441) | 1.10036 ± 0.0114405 (W 0.0339334) | - | 🔵 colmat 4.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.273511 ± 0.000834286 (W 0.00266984) | 0.461366 ± 0.00747131 (W 0.00502123) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.910612 ± 0.00739074 (W 0.00230011) | 7.11552 ± 0.159218 (W 0.255306) | - | 🔵 colmat 7.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.12942 ± 0.0123931 (W 0.00351521) | 3.65675 ± 0.0313131 (W 0.0433656) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01335 ± 0.000144627 (W 5.92731e-05) | 0.028939 ± 0.000328075 (W 0.000235011) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.026729 ± 0.000225906 (W 8.47349e-05) | 0.138926 ± 0.000998048 (W 0.00150664) | - | 🔵 colmat 5.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.062868 ± 0.000275923 (W 0.000714948) | 0.286901 ± 0.00201835 (W 0.00231322) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.121726 ± 0.000549939 (W 0.000623001) | 0.479665 ± 0.00182402 (W 0.0019787) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.435007 ± 0.000756252 (W 0.00182409) | 2.0431 ± 0.0172874 (W 0.0120798) | - | 🔵 colmat 4.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.79988 ± 0.013805 (W 0.00714613) | 12.3622 ± 0.0175019 (W 0.0334547) | - | 🔵 colmat 6.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.347809 ± 4.16333e-05 (W 0.00165578) | 2.05593 ± 0.0766807 (W 0.0552298) | - | 🔵 colmat 5.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.19502 ± 0.00846005 (W 0.0135827) | 48.9639 ± 0.19201 (W 0.259583) | - | 🔵 colmat 9.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.6074 ± 3.4555 (W 0.0493318) | 5.69395 ± 9.62514 (W 0.0437191) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.390868 ± 0.000605833 (W 0.00338542) | 0.445826 ± 0.00281072 (W 0.00357372) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021569 ± 0.000204158 (W 7.16331e-05) | 0.036769 ± 0.000200083 (W 0.000367192) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01415 ± 0.000129114 (W 6.26602e-05) | 0.031329 ± 0.000205994 (W 0.000329196) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.054679 ± 0.00021394 (W 0.000639832) | 0.161615 ± 0.0012388 (W 0.00127981) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.051138 ± 0.000222614 (W 0.000212331) | 0.122196 ± 0.000415853 (W 0.00122137) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.107797 ± 0.000187705 (W 0.000380237) | 0.328139 ± 0.00343527 (W 0.00130947) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.130236 ± 0.000364737 (W 0.0016636) | 0.259632 ± 0.00224007 (W 0.00270358) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.210384 ± 0.00121714 (W 0.00172622) | 0.562823 ± 0.00349338 (W 0.00262379) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.257522 ± 0.00176434 (W 0.00127251) | 0.423466 ± 0.000717147 (W 0.00264533) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.62617 ± 0.00187855 (W 0.00198051) | 2.22 ± 0.00529609 (W 0.0130591) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.95095 ± 0.00398555 (W 0.00239949) | 1.42283 ± 0.00858469 (W 0.00490002) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 3.34896 ± 0.0525689 (W 0.00869838) | 13.9864 ± 0.0934328 (W 0.0572634) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.20744 ± 0.0101623 (W 0.0199264) | 6.62496 ± 0.22704 (W 0.0124864) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.459925 ± 0.00123569 (W 0.00374479) | 2.06168 ± 0.0451714 (W 0.0599794) | - | 🔵 colmat 4.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.650289 ± 0.00111355 (W 0.0030435) | 0.887052 ± 0.0100569 (W 0.0170012) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 10.5094 ± 0.0648266 (W 0.0835842) | 52.3311 ± 0.205309 (W 0.224038) | - | 🔵 colmat 4.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 13.5569 ± 0.127053 (W 0.0460149) | 16.9501 ± 0.110501 (W 0.14799) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 6.34543 ± 13.028 (W 0.0289518) | 5.98084 ± 2.66062 (W 0.0256719) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.64025 ± 0.0308373 (W 0.239334) | 74.0084 ± 56.8445 (W 0.0853238) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.408837 ± 0.00243241 (W 0.00354136) | 0.460006 ± 0.00346282 (W 0.00297221) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.226233 ± 0.00225906 (W 0.00169432) | 0.33658 ± 0.0115902 (W 0.00268826) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039649 ± 0.000205695 (W 7.71894e-05) | 0.093617 ± 0.000119304 (W 0.00113636) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039809 ± 0.000123423 (W 7.34724e-05) | 0.093827 ± 7.93725e-05 (W 0.000117771) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.143165 ± 0.000243064 (W 0.000225021) | 0.343119 ± 0.000846719 (W 0.00102193) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.143865 ± 0.000309791 (W 0.000917127) | 0.343349 ± 0.00121215 (W 0.00100892) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.353729 ± 0.000860019 (W 0.000690501) | 0.786265 ± 0.0017027 (W 0.00125858) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.355719 ± 0.00173828 (W 0.00130258) | 0.788325 ± 0.00367114 (W 0.00116788) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.672329 ± 0.00157386 (W 0.00275852) | 1.4383 ± 0.00420102 (W 0.00306124) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.672698 ± 0.00059127 (W 0.00290659) | 1.44311 ± 0.00117698 (W 0.00589846) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.91359 ± 0.00432701 (W 0.00540672) | 6.88393 ± 0.00967388 (W 0.00392064) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.91392 ± 0.0252953 (W 0.0123659) | 6.91099 ± 0.0137203 (W 0.0262362) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.0747 ± 0.74406 (W 0.0298611) | 30.401 ± 1.17967 (W 0.0211632) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 16.0845 ± 0.749504 (W 0.0577965) | 30.4516 ± 0.726294 (W 0.0910766) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.557852 ± 0.00226934 (W 0.00566415) | 0.992687 ± 0.00969801 (W 0.00710453) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.558023 ± 0.00188551 (W 0.00402655) | 0.991089 ± 0.00113209 (W 0.00598028) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 12.8081 ± 0.0533349 (W 0.0183905) | 19.5804 ± 0.135607 (W 0.0304652) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 12.8251 ± 0.0242396 (W 0.0168868) | 19.6013 ± 0.0778669 (W 0.0301325) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.778 ± 0.00363898 (W 0.0171675) | 15.6559 ± 0.146935 (W 0.0320573) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.80168 ± 0.0192899 (W 0.0109334) | 15.5132 ± 0.0317769 (W 0.0203144) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.508244 ± 0.000791475 (W 0.00208286) | 0.94731 ± 0.00390715 (W 0.00687525) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.510024 ± 0.00124605 (W 0.00191839) | 0.95223 ± 0.00717677 (W 0.00630155) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095807 ± 0.00100012 (W 0.000140641) | 0.121746 ± 0.000276062 (W 0.000217714) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096487 ± 0.000942143 (W 0.000192951) | 0.122196 ± 0.000819898 (W 0.000539181) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31227 ± 0.0013302 (W 0.000959036) | 0.599481 ± 0.000669801 (W 0.00101006) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.3136 ± 0.000885739 (W 0.0018254) | 0.604011 ± 0.00136544 (W 0.00154574) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63296 ± 0.00285388 (W 0.00182762) | 1.38552 ± 0.00217924 (W 0.00235729) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63613 ± 0.00116018 (W 0.00174384) | 1.39114 ± 0.00215226 (W 0.00217843) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.13471 ± 0.00137442 (W 0.00205729) | 1.80828 ± 0.0063313 (W 0.007041) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13996 ± 0.0028461 (W 0.00314583) | 1.81752 ± 0.00390484 (W 0.00652989) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.42822 ± 0.00794522 (W 0.00488037) | 8.39878 ± 0.0140982 (W 0.0103342) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.43401 ± 0.0155471 (W 0.00920433) | 8.44887 ± 0.0158647 (W 0.0121334) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 23.6484 ± 0.781674 (W 0.0774141) | 37.0049 ± 0.110068 (W 0.0329732) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 22.5042 ± 0.820041 (W 0.0392151) | 37.2345 ± 0.0317442 (W 0.122884) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.765895 ± 0.00621681 (W 0.0060595) | 1.36715 ± 0.00842633 (W 0.0053215) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.777855 ± 0.00479571 (W 0.00471527) | 1.37221 ± 0.00739404 (W 0.00547423) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 17.6974 ± 0.0204165 (W 0.0340944) | 25.3347 ± 0.0331328 (W 0.0156241) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 17.8916 ± 0.0176701 (W 0.0290283) | 25.4058 ± 0.0879778 (W 0.0324805) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 13.6917 ± 0.0681385 (W 0.0326581) | 21.4338 ± 0.114716 (W 0.0183278) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 13.8504 ± 0.238986 (W 0.0310493) | 21.4906 ± 0.00529155 (W 0.0188226) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.722667 ± 0.00175604 (W 0.00192106) | 1.33082 ± 0.00259484 (W 0.0017008) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.731047 ± 0.00536138 (W 0.00196045) | 1.33993 ± 0.00258552 (W 0.00430097) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.041979 ± 0.000202073 (W 0.000164919) | 0.075717 ± 0.00062946 (W 0.000106232) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.042098 ± 0.000291497 (W 0.000785377) | 0.076108 ± 0.000371618 (W 0.000855331) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114317 ± 0.000275379 (W 0.000605293) | 0.31942 ± 0.000485695 (W 0.00111546) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.121377 ± 0.000790026 (W 0.00227762) | 0.3203 ± 0.000216333 (W 0.000831685) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227783 ± 0.00119559 (W 0.001029) | 0.753996 ± 0.00180914 (W 0.00133693) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.229183 ± 0.000359635 (W 0.00126059) | 0.755326 ± 0.00315297 (W 0.00173871) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.399308 ± 0.00129841 (W 0.00174251) | 1.43582 ± 0.00182582 (W 0.00137922) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.402527 ± 0.00133332 (W 0.00165784) | 1.44238 ± 0.00123426 (W 0.00162609) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.41956 ± 0.0123658 (W 0.00317907) | 4.36618 ± 0.0132124 (W 0.00755539) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.40899 ± 0.00397976 (W 0.00218518) | 4.37767 ± 0.0231067 (W 0.00741007) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.34314 ± 0.0525497 (W 0.0222785) | 15.8791 ± 0.31625 (W 0.0195168) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.2551 ± 0.0193499 (W 0.0156099) | 15.9798 ± 0.352024 (W 0.0170066) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.189284 ± 0.000312623 (W 0.00100373) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.925681 ± 0.00229497 (W 0.0013392) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.24304 ± 0.00723767 (W 0.0035483) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.40653 ± 0.0106697 (W 0.00467633) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 22.7802 ± 0.0290988 (W 0.0232978) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 150.624 ± 0.374871 (W 0.0520786) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00498 ± 2.46374e-05 (W 0.000121367) | 0.0046 ± 2.08167e-05 (W 6.87117e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.005159 ± 0.00010591 (W 0.000242157) | 0.0046 ± 1.47309e-05 (W 3.11448e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.012749 ± 0.000130767 (W 0.000273023) | 0.012349 ± 8.5049e-05 (W 0.000229172) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.012939 ± 0.000321352 (W 0.000155812) | 0.01256 ± 0.000134525 (W 0.000267638) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.025839 ± 0.000306431 (W 0.000247484) | 0.025449 ± 0.000439181 (W 0.000323081) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.026079 ± 0.000253792 (W 0.000581008) | 0.025779 ± 0.000285715 (W 0.000329166) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043859 ± 0.000105057 (W 0.000468359) | 0.041568 ± 0.000343279 (W 0.000208476) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.044029 ± 0.000127189 (W 0.000851535) | 0.041288 ± 0.000349619 (W 0.00043553) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.238593 ± 0.000432936 (W 0.000882104) | 0.238972 ± 0.00267317 (W 0.00231322) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.238882 ± 0.000623736 (W 0.00148917) | 0.241763 ± 0.00173766 (W 0.00271417) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.62733 ± 0.00438592 (W 0.00445135) | 1.85092 ± 0.055494 (W 0.00513951) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.62703 ± 0.00626972 (W 0.00197506) | 1.85624 ± 0.0064729 (W 0.00916296) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.083417 ± 0.00154991 (W 0.00241099) | 0.074377 ± 0.00103546 (W 0.00099386) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.080318 ± 8.55395e-05 (W 0.00158144) | 0.075297 ± 0.0012106 (W 0.00095159) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.70688 ± 0.036176 (W 0.00616952) | 3.63409 ± 0.227147 (W 0.0254323) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.70484 ± 0.0441375 (W 0.00710077) | 3.65805 ± 0.0898707 (W 0.0988478) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00378 ± 4.93288e-05 (W 4.49444e-05) | 0.0039 ± 5.50757e-05 (W 4.04623e-05) | 0.00286 ± 7.23418e-05 (W 3.89872e-05) | · | 🔴 colmat 1.32× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00474 ± 2.64575e-05 (W 5.76125e-05) | 0.00486 ± 3.4641e-05 (W 3.73256e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01457 ± 0.000102144 (W 0.000128896) | 0.016369 ± 9.02053e-05 (W 0.000525947) | 0.01795 ± 0.000148763 (W 3.055e-05) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016579 ± 0.000186815 (W 0.000141422) | 0.01906 ± 0.000345558 (W 0.000615216) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027059 ± 0.000412432 (W 0.000112027) | 0.036619 ± 0.000106927 (W 0.000262761) | 0.045948 ± 0.000426122 (W 7.88562e-05) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.031949 ± 6.80686e-05 (W 0.000240687) | 0.045969 ± 0.000672681 (W 0.00126045) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.049948 ± 0.000343585 (W 0.000412693) | 0.071998 ± 0.00159728 (W 0.0029181) | 0.080078 ± 0.000401082 (W 0.000583898) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057168 ± 0.000482632 (W 0.000267163) | 0.081468 ± 0.00113406 (W 0.00196516) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.189454 ± 0.000947259 (W 0.00147898) | 0.385638 ± 0.00944344 (W 0.0102718) | 0.270121 ± 0.00125007 (W 0.00153038) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.374678 ± 0.00147976 (W 0.00181946) | 0.405117 ± 0.00316313 (W 0.00701777) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.790415 ± 0.00293785 (W 0.00148839) | 1.80082 ± 0.048289 (W 0.0459337) | 1.97969 ± 0.0032261 (W 0.00972304) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.58845 ± 0.0123276 (W 0.00659933) | 1.88469 ± 0.0116865 (W 0.0580079) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111606 ± 0.000560937 (W 0.000406854) | 0.211744 ± 0.000318821 (W 0.00228869) | 0.133066 ± 0.00205456 (W 0.00101805) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129256 ± 0.000703017 (W 0.000539266) | 0.227712 ± 0.00215928 (W 0.00160957) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.99149 ± 0.00769825 (W 0.00840437) | 3.65883 ± 0.00327638 (W 0.014746) | 4.54233 ± 0.0166218 (W 0.00714649) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-aocl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.22001 ± 0.0198868 (W 0.00725012) | 3.89175 ± 0.00945506 (W 0.014057) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.58718 ± 0.00144222 (W 0.00296692) | 2.89217 ± 0.259061 (W 0.222893) | 4.7082 ± 0.00848033 (W 0.0134332) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.81193 ± 0.0027648 (W 0.00364562) | 2.8185 ± 0.122713 (W 0.228881) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.059188 ± 0.000497427 (W 0.000255578) | 0.084917 ± 0.0107058 (W 0.0157988) | 0.066128 ± 0.000682862 (W 0.000849576) | 🔵 colmat 1.43× faster than `faer` (marginal: spread 0.73 of the difference) | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071847 ± 0.000690657 (W 0.000283225) | 0.099217 ± 0.00178072 (W 0.0136315) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.006459 ± 0.000106444 (W 1.88202e-05) | 0.00588 ± 5.03322e-05 (W 2.93632e-05) | 0.02304 ± 0.000158925 (W 3.76988e-05) | 🔴 colmat 1.10× slower than `faer` | 🔵 colmat 3.57× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00742 ± 0.000120968 (W 4.46677e-05) | 0.00688 ± 6.08276e-05 (W 4.72144e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.030509 ± 0.000281603 (W 5.85662e-05) | 0.028829 ± 3.51188e-05 (W 3.48167e-05) | 0.154415 ± 0.000270555 (W 0.000106814) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 5.06× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032069 ± 0.000310054 (W 7.51665e-05) | 0.030369 ± 3.51188e-05 (W 6.45755e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.104637 ± 0.000696211 (W 0.00056358) | 0.086177 ± 0.000409512 (W 0.00063187) | 0.502044 ± 0.00081265 (W 0.00113677) | 🔴 colmat 1.21× slower than `faer` | 🔵 colmat 4.80× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.107966 ± 0.00150401 (W 0.00190513) | 0.087797 ± 0.000160053 (W 0.00145299) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205704 ± 0.00174804 (W 0.00132028) | 0.204493 ± 0.000722531 (W 0.0012753) | 1.18149 ± 0.00467507 (W 0.00136829) | · | 🔵 colmat 5.74× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.205253 ± 0.000723996 (W 0.00102949) | 0.191614 ± 0.000446356 (W 0.00178176) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.769996 ± 0.00934123 (W 0.00183875) | 1.88788 ± 0.0119919 (W 0.00562859) | 10.1885 ± 0.0345238 (W 0.010088) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 13.23× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.907231 ± 0.0041791 (W 0.00239913) | 1.74497 ± 0.0049029 (W 0.00650946) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.67925 ± 0.0201421 (W 0.00902429) | 10.5894 ± 0.0131311 (W 0.0186896) | 265.161 ± 1.11975 (W 0.0744233) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 72.07× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.0257 ± 0.0295947 (W 0.014364) | 9.97405 ± 0.122451 (W 0.0188289) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.276161 ± 0.000741105 (W 0.00174021) | 0.530764 ± 0.000715645 (W 0.00387059) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.289111 ± 0.000577815 (W 0.0018018) | 0.490265 ± 0.0050012 (W 0.0030781) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.82322 ± 0.018894 (W 0.00533172) | 10.3247 ± 0.0219621 (W 0.0242987) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.28493 ± 0.0250469 (W 0.00767468) | 9.78034 ± 0.0559084 (W 0.0141686) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 12.0416 ± 0.102476 (W 0.0148185) | 22.7608 ± 0.138468 (W 0.0199042) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.4491 ± 0.0241993 (W 0.0164292) | 20.7169 ± 0.0514752 (W 0.137582) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.502004 ± 0.00214262 (W 0.00169661) | 0.740667 ± 0.00314138 (W 0.00220274) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.483055 ± 0.000280554 (W 0.00151738) | 0.684778 ± 0.00453017 (W 0.0045713) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00171 ± 0.000120968 (W 3.45138e-05) | 0.00173 ± 0.000110151 (W 1.87083e-05) | 0.00175 ± 1.67432e-05 (W 3.75127e-05) | · | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00219 ± 0.000135769 (W 4.72229e-05) | 0.00213 ± 0.00010116 (W 3.63318e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00627 ± 4.72582e-05 (W 2.78604e-05) | 0.00889 ± 0.000774231 (W 2.62355e-05) | 0.009149 ± 0.000121657 (W 0.000144223) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00766 ± 5.56776e-05 (W 4.72144e-05) | 0.01013 ± 0.000724592 (W 3.64582e-05) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.015089 ± 4.72582e-05 (W 9.06604e-05) | 0.020679 ± 0.000931116 (W 0.000208217) | 0.01741 ± 4.32474e-05 (W 9.03122e-05) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017999 ± 2.70247e-05 (W 5.36777e-05) | 0.024509 ± 0.000635164 (W 0.000284568) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024579 ± 4.3589e-05 (W 0.000141351) | 0.041339 ± 0.0017106 (W 0.0013615) | 0.032929 ± 0.00043501 (W 0.000793297) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.03104 ± 0.000215523 (W 0.000218347) | 0.046938 ± 0.00197661 (W 0.00159392) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.082487 ± 0.000227809 (W 0.000553409) | 0.172325 ± 0.00391485 (W 0.0034112) | 0.090767 ± 0.000895668 (W 0.00159124) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.107637 ± 0.00505107 (W 0.000638024) | 0.195224 ± 0.00272864 (W 0.00532356) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.349269 ± 0.00922858 (W 0.00126873) | 0.554583 ± 0.00975909 (W 0.0263973) | 0.381508 ± 0.00796895 (W 0.00557932) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-aocl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.434336 ± 0.00339524 (W 0.00181694) | 0.652919 ± 0.0130766 (W 0.0168056) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1e-05 (W 1.92666e-05) | 0.0005 ± 1e-05 (W 1.30384e-05) | 0.00053 ± 5.7735e-06 (W 2.44949e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` (marginal: spread 0.61 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00135 ± 1e-05 (W 2.12132e-05) | 0.00124 ± 5.7735e-06 (W 8.94427e-06) | 0.00097 ± 1.52753e-05 (W 1.51658e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00238 ± 5.7735e-06 (W 3e-05) | 0.00228 ± 5.03322e-05 (W 3.89872e-05) | 0.00146 ± 1.1547e-05 (W 1.95755e-05) | · | 🔴 colmat 1.63× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00344 ± 4.50925e-05 (W 6.74626e-05) | 0.00328 ± 2.88675e-05 (W 3.50885e-05) | 0.00199 ± 1e-05 (W 1.64317e-05) | · | 🔴 colmat 1.73× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00858 ± 6.03352e-05 (W 8.07539e-05) | 0.008289 ± 2.51064e-05 (W 0.000104438) | 0.00446 ± 1.73205e-05 (W 8.84308e-06) | · | 🔴 colmat 1.92× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.024109 ± 0.000220061 (W 0.000468328) | 0.025669 ± 0.000560119 (W 0.000363431) | 0.01857 ± 0.000204287 (W 0.000264876) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.72 of the difference) | 🔴 colmat 1.30× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00444 ± 2.04206e-05 (W 3.70702e-05) | 0.004239 ± 3.04467e-05 (W 5.00719e-05) | 0.003249 ± 4.62637e-05 (W 3.12122e-05) | · | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00547 ± 4.72582e-05 (W 5.90186e-05) | 0.00525 ± 7.2111e-05 (W 3.32896e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01541 ± 0.000150688 (W 9.64795e-05) | 0.0163 ± 0.000109697 (W 0.000332738) | 0.016389 ± 0.000180306 (W 3.31858e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.017559 ± 7.50355e-05 (W 0.000111845) | 0.01875 ± 0.00020297 (W 0.000613451) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029449 ± 6.9282e-05 (W 0.000172829) | 0.035649 ± 0.000313741 (W 0.0004032) | 0.040758 ± 4.90951e-05 (W 0.000177193) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.033949 ± 0.000145029 (W 0.00015225) | 0.045249 ± 0.000230413 (W 0.00138341) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.050198 ± 0.000444759 (W 0.000445489) | 0.067428 ± 0.00101845 (W 0.00196437) | 0.068817 ± 0.000294347 (W 0.000124419) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.057168 ± 0.00039128 (W 0.000208399) | 0.079897 ± 0.000533526 (W 0.00108328) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.182064 ± 0.000903567 (W 0.00127522) | 0.3414 ± 0.00741835 (W 0.00798398) | 0.188924 ± 0.00425514 (W 0.00464047) | 🔵 colmat 1.88× faster than `faer` | · |  |
| `solve/n256/b1 [api-inclusive]` | 0.373748 ± 0.00300113 (W 0.00325109) | 0.364388 ± 0.00243102 (W 0.00802979) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.720638 ± 0.00427079 (W 0.00172989) | 1.47827 ± 0.0175979 (W 0.0464984) | 0.742757 ± 0.00106978 (W 0.00381917) | 🔵 colmat 2.05× faster than `faer` | · |  |
| `solve/n512/b1 [api-inclusive]` | 1.53996 ± 0.00796852 (W 0.00578324) | 1.66044 ± 0.00761045 (W 0.0383306) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00568 ± 0.000135192 (W 4.75416e-05) | 0.021489 ± 0.000190875 (W 0.000158105) | 0.0048 ± 1.52753e-05 (W 3.66224e-05) | 🔵 colmat 3.78× faster than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020709 ± 0.000117898 (W 5.72818e-05) | 0.098117 ± 0.00202944 (W 0.00104522) | 0.025369 ± 8.14453e-05 (W 6.93556e-05) | 🔵 colmat 4.74× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.052149 ± 0.00113609 (W 4.30488e-05) | 0.189154 ± 0.000721411 (W 0.00116174) | 0.076498 ± 0.000182008 (W 0.000803695) | 🔵 colmat 3.63× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.107937 ± 0.000181475 (W 0.000956608) | 0.279691 ± 0.000597857 (W 0.00106332) | 0.181505 ± 0.00127536 (W 0.00303005) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.383678 ± 0.000796513 (W 0.00179593) | 0.835814 ± 0.000540334 (W 0.00470533) | 0.653049 ± 0.000774231 (W 0.00618747) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 1.61457 ± 0.00243247 (W 0.00585164) | 2.55005 ± 0.00975123 (W 0.00604229) | 2.94066 ± 0.0142391 (W 0.0147144) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.30194 ± 0.000786162 (W 0.00164146) | 0.526662 ± 0.00236955 (W 0.00396155) | 0.411447 ± 0.007334 (W 0.005977) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 4.78447 ± 0.00676393 (W 0.00976109) | 8.17135 ± 0.00804008 (W 0.0152009) | 4.41317 ± 0.0389802 (W 0.0147719) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.92253 ± 0.00772483 (W 0.00387421) | 3.15066 ± 0.0624952 (W 0.00314888) | 16.1563 ± 0.0360131 (W 0.0289196) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 5.53× faster than `lapack-aocl` |  |
| `qr_factor/64x1024/b1` | 0.129186 ± 0.000879223 (W 0.000909159) | 0.157155 ± 0.000486406 (W 0.00152458) | 0.671449 ± 0.0118722 (W 0.00412173) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 5.20× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01147 ± 9.60902e-05 (W 4.13558e-05) | 0.02941 ± 0.00011537 (W 0.000373426) | 0.011449 ± 4.59021e-05 (W 4.37641e-05) | 🔵 colmat 2.56× faster than `faer` | · | dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01292 ± 3.23574e-05 (W 6.12397e-05) | 0.031119 ± 0.000115326 (W 0.000279321) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.042608 ± 0.000201329 (W 0.00011677) | 0.116896 ± 0.000562539 (W 0.00127075) | 0.094227 ± 0.000482113 (W 0.000779596) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.046488 ± 0.000149132 (W 0.00068274) | 0.122066 ± 0.00119976 (W 0.00136472) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.091127 ± 0.000890112 (W 0.00025807) | 0.230712 ± 0.0021247 (W 0.00122675) | 0.200463 ± 0.00160256 (W 0.00378525) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.119846 ± 0.00116357 (W 0.00101894) | 0.254992 ± 0.00303076 (W 0.00180826) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.178775 ± 0.00124958 (W 0.00133123) | 0.351779 ± 0.00351571 (W 0.00160449) | 0.470915 ± 0.00388444 (W 0.00990779) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.241332 ± 0.000523794 (W 0.00249116) | 0.411527 ± 0.00536337 (W 0.00225276) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.571322 ± 0.00028589 (W 0.00226247) | 1.02356 ± 0.00303803 (W 0.00378121) | 1.86792 ± 0.0200583 (W 0.013685) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 3.27× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 0.882563 ± 0.0047809 (W 0.00318894) | 1.32542 ± 0.00165844 (W 0.0106027) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.75135 ± 0.0164909 (W 0.0025692) | 3.70197 ± 0.0163446 (W 0.0121023) | 11.517 ± 0.0222593 (W 0.0550277) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-aocl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.95241 ± 0.0100922 (W 0.0091516) | 4.89678 ± 0.190752 (W 0.00769943) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.391898 ± 0.001435 (W 0.00223963) | 0.61841 ± 0.00604541 (W 0.00323559) | 0.754615 ± 0.00182311 (W 0.00718624) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.578991 ± 0.00268519 (W 0.00197287) | 0.846852 ± 0.00705472 (W 0.0167486) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.88838 ± 0.0994456 (W 0.0254712) | 11.9651 ± 0.0389664 (W 0.0283916) | 12.4763 ± 0.0905788 (W 0.0182455) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 11.8865 ± 0.0114292 (W 0.0174206) | 15.7594 ± 1.76355 (W 0.0295233) | - | 🔵 colmat 1.33× faster than `faer` (marginal: spread 0.82 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.11282 ± 0.00378759 (W 0.00389006) | 3.24753 ± 0.0119664 (W 0.00719491) | 17.2245 ± 0.0660759 (W 0.0258435) | · | 🔵 colmat 5.53× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 3.43005 ± 0.00914953 (W 0.0056696) | 3.49894 ± 0.0728638 (W 0.0115703) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.140926 ± 0.000439261 (W 0.000418139) | 0.171424 ± 0.000853382 (W 0.00148369) | 0.734837 ± 0.00102647 (W 0.00377614) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 5.21× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.154115 ± 0.00138011 (W 0.00100377) | 0.190074 ± 0.00166197 (W 0.000915412) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039378 ± 8.49137e-05 (W 6.65748e-05) | 0.095007 ± 0.000320832 (W 0.000577131) | 0.079657 ± 7.63763e-05 (W 5.95676e-05) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040139 ± 0.000210239 (W 9.52591e-05) | 0.095197 ± 0.00019218 (W 0.000128141) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145795 ± 6.02771e-05 (W 0.000123448) | 0.357419 ± 0.000930756 (W 0.00118259) | 0.145115 ± 0.00165418 (W 0.000680289) | 🔵 colmat 2.45× faster than `faer` | · |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146256 ± 0.000660908 (W 0.000262871) | 0.357159 ± 0.0011429 (W 0.00120471) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.360699 ± 0.000605828 (W 0.00149354) | 0.787546 ± 0.000984833 (W 0.00116013) | 0.346209 ± 0.0023993 (W 0.00116579) | 🔵 colmat 2.18× faster than `faer` | · |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.360599 ± 0.000932877 (W 0.00165595) | 0.794385 ± 0.00463519 (W 0.00187871) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.659919 ± 0.00158336 (W 0.00184798) | 1.3934 ± 0.00171193 (W 0.00241382) | 0.714377 ± 0.00144841 (W 0.00221487) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.658339 ± 0.00112882 (W 0.00233455) | 1.39916 ± 0.0112491 (W 0.00477564) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.82815 ± 0.0100445 (W 0.0066777) | 6.75767 ± 0.0170013 (W 0.00605362) | 3.95787 ± 0.021857 (W 0.00931046) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 2.83314 ± 0.00847203 (W 0.0091904) | 6.77775 ± 0.00842632 (W 0.00703812) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.0714 ± 0.0542001 (W 0.0299867) | 28.3522 ± 0.0918526 (W 0.0370928) | 28.688 ± 0.0292377 (W 0.0990316) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 13.997 ± 0.0507033 (W 0.0303416) | 28.4411 ± 0.0539405 (W 0.0195651) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.505614 ± 0.00258684 (W 0.00175394) | 0.93806 ± 0.00214078 (W 0.00314853) | 0.65201 ± 0.00248998 (W 0.00454556) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.509394 ± 0.000626642 (W 0.00156769) | 0.93735 ± 0.00242916 (W 0.00488251) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.70784 ± 0.01668 (W 0.0119991) | 15.5229 ± 0.0241325 (W 0.0307356) | 11.0395 ± 0.352275 (W 0.015866) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.72048 ± 0.0115495 (W 0.019537) | 15.543 ± 0.02031 (W 0.0268528) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.735 ± 0.02224 (W 0.0125952) | 19.6569 ± 0.0943516 (W 0.0227803) | 40.0628 ± 0.538967 (W 0.34849) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 3.15× faster than `lapack-aocl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 12.7444 ± 0.0245836 (W 0.0238661) | 19.6524 ± 0.0997258 (W 0.0204882) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.550562 ± 0.00359607 (W 0.00485071) | 0.985149 ± 0.0112646 (W 0.00689768) | 1.3634 ± 0.00310624 (W 0.00529937) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.551942 ± 0.00106022 (W 0.00429724) | 0.979339 ± 0.00171716 (W 0.00603469) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.097197 ± 0.000968366 (W 0.000643327) | 0.123836 ± 0.0008994 (W 0.00111165) | 0.112507 ± 0.000310054 (W 0.000105647) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.097997 ± 0.000140119 (W 0.000908774) | 0.124316 ± 0.000589604 (W 0.00130623) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31431 ± 0.0081185 (W 0.00137256) | 0.62913 ± 0.00136881 (W 0.00130277) | 0.421367 ± 0.000596769 (W 0.00295064) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31616 ± 0.00508362 (W 0.000987234) | 0.63114 ± 0.00388738 (W 0.0011335) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.63419 ± 0.00191678 (W 0.00277618) | 1.38111 ± 0.00265074 (W 0.00169894) | 0.858913 ± 0.00293083 (W 0.00505783) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.63749 ± 0.00135632 (W 0.003333) | 1.38984 ± 0.00268554 (W 0.00767144) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11559 ± 0.00126052 (W 0.00256509) | 1.80031 ± 0.00105314 (W 0.00808602) | 1.57106 ± 0.00710818 (W 0.0103196) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11818 ± 0.00448546 (W 0.00298925) | 1.80531 ± 0.00635416 (W 0.00746885) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.33754 ± 0.00850683 (W 0.00924978) | 8.33434 ± 0.00807789 (W 0.0078485) | 7.57742 ± 0.0499297 (W 0.0108029) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.34465 ± 0.00525553 (W 0.0113361) | 8.39432 ± 0.00812206 (W 0.0190373) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.4705 ± 0.0635282 (W 0.0453317) | 35.1032 ± 0.0640639 (W 0.0527707) | 50.7876 ± 0.465528 (W 0.394012) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 20.4864 ± 0.0846222 (W 0.0457452) | 35.1526 ± 0.0646887 (W 0.14504) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.728928 ± 0.00177531 (W 0.00216458) | 1.32814 ± 0.00697655 (W 0.00473619) | 1.30363 ± 0.00804579 (W 0.00796727) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.79× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.736596 ± 0.00522072 (W 0.00174974) | 1.32918 ± 0.0087704 (W 0.00758031) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 13.7214 ± 0.0283125 (W 0.0218648) | 21.3811 ± 0.0312164 (W 0.0348651) | 25.0769 ± 0.851963 (W 0.0390937) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 13.9138 ± 0.0243728 (W 0.0184399) | 21.5568 ± 0.0715808 (W 0.0378373) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 17.6858 ± 0.0407161 (W 0.0326752) | 25.4126 ± 0.0232311 (W 0.0348158) | 78.1095 ± 2.00654 (W 1.31264) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 4.42× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 17.8028 ± 0.0249518 (W 0.0354036) | 25.5189 ± 0.118783 (W 0.0635846) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.776565 ± 0.00276782 (W 0.00571247) | 1.36882 ± 0.0156107 (W 0.00462056) | 2.89946 ± 0.0134233 (W 0.0252762) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 3.73× faster than `lapack-aocl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.783955 ± 0.00349695 (W 0.00294331) | 1.37478 ± 0.00326411 (W 0.00610337) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.042109 ± 0.000294868 (W 0.000205223) | 0.075628 ± 0.000259744 (W 0.000703671) | 0.072227 ± 0.000412044 (W 8.73167e-05) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.042069 ± 0.000270001 (W 0.000192897) | 0.076128 ± 0.000150622 (W 0.000111069) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.114336 ± 0.000116234 (W 0.000380722) | 0.32006 ± 0.000288444 (W 0.00150311) | 0.65375 ± 0.00185743 (W 0.00395345) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 5.72× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.120906 ± 0.000797392 (W 0.00154583) | 0.32069 ± 0.00104456 (W 0.000777581) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.227423 ± 0.000526783 (W 0.00181106) | 0.750626 ± 0.00176006 (W 0.00139041) | 0.611221 ± 0.00340304 (W 0.00449379) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.228052 ± 0.00108987 (W 0.00111955) | 0.751196 ± 0.00260911 (W 0.00284314) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.398177 ± 0.00139175 (W 0.00204235) | 1.43308 ± 0.00140692 (W 0.00219014) | 1.0973 ± 0.00790975 (W 0.0103157) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.399917 ± 0.0014245 (W 0.00290968) | 1.43557 ± 0.00169562 (W 0.00436881) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.37808 ± 0.00306387 (W 0.00198178) | 4.33075 ± 0.011118 (W 0.00547367) | 4.40133 ± 0.00700786 (W 0.0102857) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.38485 ± 0.00322014 (W 0.00421322) | 4.34567 ± 0.026443 (W 0.00745847) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.19245 ± 0.00729067 (W 0.0216417) | 15.0212 ± 0.014239 (W 0.00741319) | 22.712 ± 0.101744 (W 0.0205229) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 6.16182 ± 0.0426044 (W 0.012994) | 15.1641 ± 0.0127086 (W 0.0166265) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.203794 ± 0.000608632 (W 0.00174133) | - | 0.199254 ± 0.000727278 (W 0.000962676) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.916272 ± 0.00283073 (W 0.0013569) | - | 0.877313 ± 0.00139468 (W 0.00159902) | - | · | `*` one row has no measurement here |
| `eig/n96/b1` | 3.09477 ± 0.0049823 (W 0.00357916) | - | 4.07559 ± 0.00810549 (W 0.00648331) | - | 🔵 colmat 1.32× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.21348 ± 0.0118679 (W 0.00551511) | - | 7.65493 ± 0.062432 (W 0.0106689) | - | 🔵 colmat 1.47× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 22.2041 ± 0.0901849 (W 0.0302572) | - | 26.186 ± 0.0835694 (W 0.0199155) | - | 🔵 colmat 1.18× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 153.711 ± 0.834294 (W 0.121327) | - | 304.138 ± 7.59516 (W 0.514813) | - | 🔵 colmat 1.98× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0048 ± 6.50641e-05 (W 7.64853e-05) | 0.00454 ± 3.51188e-05 (W 7.61656e-05) | 0.014339 ± 3.61985e-05 (W 3.40044e-05) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 2.99× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00478 ± 1.73205e-05 (W 6.65147e-05) | 0.00461 ± 4.3589e-05 (W 5.06952e-05) | 0.0067 ± 0.000131149 (W 2.80036e-05) | · | 🔵 colmat 1.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01207 ± 0.000104083 (W 0.000251996) | 0.01147 ± 0.000424194 (W 0.000168414) | 0.037919 ± 0.000160936 (W 0.000693019) | · | 🔵 colmat 3.14× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01223 ± 0.000131149 (W 0.000170497) | 0.01171 ± 7.57188e-05 (W 0.000240202) | 0.067168 ± 0.00114028 (W 0.0022513) | · | 🔵 colmat 5.49× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.024639 ± 0.000235018 (W 0.000205985) | 0.024349 ± 0.000176163 (W 0.000234813) | 0.049229 ± 0.00142131 (W 0.00193388) | · | 🔵 colmat 2.00× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024849 ± 0.000265769 (W 0.000204034) | 0.024379 ± 0.000122639 (W 0.000153063) | 0.120666 ± 0.00157331 (W 0.00366728) | · | 🔵 colmat 4.86× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.043158 ± 3.56417e-05 (W 0.000895492) | 0.042109 ± 4.50592e-05 (W 0.000320277) | 0.182164 ± 0.000533791 (W 0.00316337) | · | 🔵 colmat 4.22× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.042559 ± 0.000617846 (W 0.000296419) | 0.042169 ± 0.00026501 (W 0.000283602) | 0.30036 ± 0.000960425 (W 0.00491486) | · | 🔵 colmat 7.06× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.239063 ± 0.0003747 (W 0.000786503) | 0.239493 ± 0.00113988 (W 0.00284622) | 0.961049 ± 0.00355909 (W 0.00460825) | · | 🔵 colmat 4.02× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.240132 ± 0.00202257 (W 0.000745453) | 0.243352 ± 0.00115474 (W 0.00108122) | 1.23426 ± 0.0079522 (W 0.00835935) | · | 🔵 colmat 5.14× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.62037 ± 0.00186377 (W 0.00580056) | 1.85118 ± 0.0100349 (W 0.00731704) | 7.84872 ± 0.099151 (W 0.0145481) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 4.84× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.62442 ± 0.00187467 (W 0.00606825) | 1.85305 ± 0.0229829 (W 0.00345447) | 8.53885 ± 0.0744709 (W 0.0156172) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 5.26× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.103616 ± 0.0028872 (W 0.00150827) | 0.101217 ± 0.00270207 (W 0.00107461) | 0.197194 ± 0.00202968 (W 0.00207946) | · | 🔵 colmat 1.90× faster than `lapack-aocl` | `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.100087 ± 0.000336056 (W 0.00069647) | 0.100467 ± 0.00181653 (W 0.00114773) | 0.345089 ± 0.00424051 (W 0.00464854) | · | 🔵 colmat 3.45× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.46019 ± 0.0237128 (W 0.00475828) | 4.45029 ± 0.209001 (W 0.00696424) | 6.74422 ± 1.22353 (W 0.0215532) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-aocl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.43751 ± 0.00587801 (W 0.00609031) | 7.34791 ± 1.83778 (W 0.322655) | 7.66964 ± 1.65707 (W 0.0304741) | 🔵 colmat 2.14× faster than `faer` (marginal: spread 0.86 of the difference) | 🔵 colmat 2.23× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00943 ± 0.000180831 (W 4.77933e-05) | 0.00707 ± 9.70069e-05 (W 3.57519e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01115 ± 0.000172434 (W 0.000120243) | 0.00752 ± 7.81025e-05 (W 5.03408e-05) | - | 🔴 colmat 1.48× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037469 ± 0.000248898 (W 0.000273918) | 0.031889 ± 0.00129001 (W 0.000134052) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.039079 ± 0.000250267 (W 0.0001895) | 0.030889 ± 0.000124781 (W 0.000105214) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.078687 ± 0.000400546 (W 0.00105019) | 0.078758 ± 0.000208087 (W 0.000814854) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.119097 ± 0.000287698 (W 0.000751181) | 0.077848 ± 0.0017486 (W 0.00149099) | - | 🔴 colmat 1.53× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.131426 ± 0.00065191 (W 0.000877297) | 0.370468 ± 0.00244566 (W 0.0034045) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.216793 ± 0.000635164 (W 0.000895695) | 0.182134 ± 0.004314 (W 0.00226556) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.489514 ± 0.000975773 (W 0.00174124) | 2.85526 ± 0.0701019 (W 0.084881) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.897412 ± 0.00363541 (W 0.00205576) | 1.06063 ± 0.188135 (W 0.00950805) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.17348 ± 0.00391017 (W 0.00444317) | 11.2247 ± 0.120421 (W 0.195346) | - | 🔵 colmat 5.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.73288 ± 0.0112468 (W 0.00726924) | 5.0014 ± 0.671448 (W 0.0796235) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.347029 ± 0.000928134 (W 0.00221202) | 0.878501 ± 0.0484027 (W 0.0101716) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.375858 ± 0.000660667 (W 0.00144924) | 0.460225 ± 0.00466598 (W 0.00235996) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.69332 ± 0.0811932 (W 0.0394236) | 42.1004 ± 0.414547 (W 0.0720381) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.5415 ± 0.0641629 (W 0.0428359) | 17.4133 ± 0.0535484 (W 0.0197409) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.58052 ± 0.681843 (W 0.0115174) | 25.3958 ± 27.4785 (W 7.06636) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.81459 ± 0.216197 (W 0.0168286) | 13.4974 ± 5.96763 (W 0.941981) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163695 ± 0.00296631 (W 0.00165484) | 0.754056 ± 0.258767 (W 0.211929) | - | 🔵 colmat 4.61× faster than `faer` (marginal: spread 0.76 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.234103 ± 0.000260256 (W 0.00123295) | 0.379258 ± 0.0492122 (W 0.0229813) | - | 🔵 colmat 1.62× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010169 ± 9.61787e-05 (W 4.57526e-05) | 0.0094 ± 4.0501e-05 (W 4.9983e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01304 ± 0.00012741 (W 4.65972e-05) | 0.01039 ± 0.000100947 (W 5.61632e-05) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.066197 ± 0.000292079 (W 0.000256026) | 0.056728 ± 9.53939e-05 (W 0.000180774) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.076427 ± 0.000277308 (W 0.000400751) | 0.060468 ± 0.000396106 (W 0.000232528) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.164955 ± 0.0016588 (W 0.000733982) | 0.174104 ± 0.000573673 (W 0.000797556) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.223783 ± 0.000767094 (W 0.0022214) | 0.176064 ± 0.000685371 (W 0.000883409) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.272571 ± 0.00164041 (W 0.00176779) | 0.524333 ± 0.000600542 (W 0.0056931) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.375018 ± 0.00272142 (W 0.00239769) | 0.509704 ± 0.00198228 (W 0.0042088) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.17882 ± 0.00470771 (W 0.0030816) | 4.2694 ± 0.0400414 (W 0.00964745) | - | 🔵 colmat 3.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.5887 ± 0.0145128 (W 0.00431452) | 4.17781 ± 0.0198476 (W 0.0111609) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 6.67262 ± 0.0289583 (W 0.0108645) | 18.8423 ± 0.095417 (W 0.0177884) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 8.24152 ± 0.0477785 (W 0.0107732) | 19.4761 ± 0.762943 (W 0.0278097) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.554083 ± 0.000528425 (W 0.00233083) | 1.80929 ± 0.0569295 (W 0.0131715) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.595311 ± 0.0058024 (W 0.00169755) | 1.20646 ± 0.036857 (W 0.00160298) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 20.2678 ± 0.0491806 (W 0.0340763) | 55.739 ± 0.43845 (W 0.0401606) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.8487 ± 0.183574 (W 0.0448393) | 34.0265 ± 1.23396 (W 0.0328599) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 18.2622 ± 0.112927 (W 0.0245291) | 20.9694 ± 1.83775 (W 0.0231961) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 24.1568 ± 0.436774 (W 0.110154) | 49.7933 ± 17.4275 (W 0.21944) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.424697 ± 0.000733278 (W 0.0020211) | 1.08423 ± 0.00449669 (W 0.00217422) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.63291 ± 0.00335845 (W 0.00380556) | 1.56719 ± 0.0493634 (W 0.00666662) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.004 ± 3.27159e-05 (W 3.91152e-05) | 0.00687 ± 1e-05 (W 1.24579e-05) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00342 ± 5.22526e-05 (W 4.32435e-05) | 0.00348 ± 7.50555e-05 (W 4.39318e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018539 ± 0.000246307 (W 8.80244e-05) | 0.050329 ± 7.25282e-05 (W 0.00018236) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.0179 ± 0.000150865 (W 6.6538e-05) | 0.02046 ± 6.00028e-05 (W 4.43768e-05) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043739 ± 0.000362133 (W 0.000224079) | 0.085517 ± 0.0017715 (W 0.072205) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044629 ± 0.000379566 (W 0.000216079) | 0.050239 ± 0.000168049 (W 0.000482447) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077058 ± 0.0003995 (W 0.000255476) | 0.492984 ± 0.00820681 (W 0.0692672) | - | 🔵 colmat 6.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.084237 ± 0.000164418 (W 0.000208553) | 0.106747 ± 0.000957401 (W 0.00115428) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.266162 ± 0.00169993 (W 0.00170707) | 1.18565 ± 0.00408148 (W 0.00565814) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.30411 ± 0.00169158 (W 0.00136076) | 0.501844 ± 0.0510308 (W 0.00408734) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.03668 ± 0.00783498 (W 0.00258155) | 2.94782 ± 0.00913133 (W 0.0406897) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.42712 ± 0.00909863 (W 0.00658039) | 2.20077 ± 0.0383366 (W 0.0575761) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.000859 ± 1.00167e-05 (W 2.91548e-05) | 0.0007 ± 1e-05 (W 2.70185e-05) | 0.00087 ± 5.7735e-06 (W 1.22474e-05) | 🔴 colmat 1.23× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00202 ± 1.76163e-05 (W 2.30217e-05) | 0.00176 ± 1.52753e-05 (W 1.94936e-05) | 0.00183 ± 1.1547e-05 (W 9.1214e-06) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00359 ± 2.08167e-05 (W 3.36155e-05) | 0.00321 ± 0 (W 2.57915e-05) | 0.00304 ± 3.51188e-05 (W 1.92354e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00534 ± 2.3094e-05 (W 2.94483e-05) | 0.004799 ± 2.02567e-05 (W 1.92666e-05) | 0.00448 ± 2.02567e-05 (W 2.17071e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01383 ± 0.000148763 (W 0.000132058) | 0.015219 ± 0.000144742 (W 8.46422e-05) | 0.01306 ± 7.2111e-05 (W 4.54566e-05) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.036639 ± 0.000142244 (W 0.000305739) | 0.041908 ± 7.50355e-05 (W 0.000327428) | 0.052709 ± 0.00392308 (W 0.00226186) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0097 ± 5.7735e-06 (W 5.51652e-05) | 0.00775 ± 4.32474e-05 (W 4.78978e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01206 ± 6.08276e-06 (W 5.41692e-05) | 0.00838 ± 8.96289e-05 (W 3.54584e-05) | - | 🔴 colmat 1.44× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033869 ± 7.81025e-05 (W 0.000270795) | 0.033039 ± 0.000200083 (W 0.000140641) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040429 ± 8.69502e-05 (W 0.000237369) | 0.032399 ± 7.02377e-05 (W 0.00021429) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068158 ± 0.000660025 (W 0.000944243) | 0.081527 ± 0.00035144 (W 0.000985829) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080488 ± 0.000232594 (W 0.000319378) | 0.079847 ± 0.00125473 (W 0.00135277) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.112417 ± 0.000505154 (W 0.000425342) | 0.257002 ± 0.00223858 (W 0.00342729) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.139915 ± 0.000425226 (W 0.000922987) | 0.174014 ± 0.00148227 (W 0.00240388) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.471255 ± 0.00128858 (W 0.00115416) | 2.17671 ± 0.000895005 (W 0.037627) | - | 🔵 colmat 4.62× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.557802 ± 0.00395733 (W 0.00215815) | 0.95302 ± 0.016764 (W 0.0102686) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.11594 ± 0.00937059 (W 0.00399523) | 8.48263 ± 0.0632411 (W 0.265704) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.81993 ± 0.0110135 (W 0.0387756) | 4.88115 ± 0.0566979 (W 0.0595679) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.024549 ± 0.000211266 (W 0.000207774) | 0.039829 ± 0.000273008 (W 0.000424267) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.059198 ± 0.0009517 (W 0.000161924) | 0.184785 ± 0.00140789 (W 0.00136642) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.181975 ± 0.000460305 (W 0.00123499) | 0.366639 ± 0.00304744 (W 0.00198818) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.285631 ± 0.00135311 (W 0.00172296) | 0.6509 ± 0.00231234 (W 0.0023729) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.920091 ± 0.00295605 (W 0.00380062) | 3.20275 ± 0.0178915 (W 0.0122096) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 4.40041 ± 0.00341405 (W 0.0041536) | 13.6487 ± 0.965424 (W 0.0255652) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.650319 ± 0.00217234 (W 0.00266241) | 2.47732 ± 0.061374 (W 0.0356454) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 14.2379 ± 0.0309358 (W 0.0300876) | 80.667 ± 5.41985 (W 0.406436) | - | 🔵 colmat 5.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.9899 ± 11.3963 (W 0.0639375) | 12.5814 ± 5.96461 (W 0.0260019) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.538373 ± 0.00747788 (W 0.0031997) | 0.595871 ± 0.000847191 (W 0.00311441) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.046038 ± 0.000252844 (W 0.000208094) | 0.061138 ± 0.000432474 (W 0.000389269) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02466 ± 0.000776361 (W 7.728e-05) | 0.054468 ± 0.000313209 (W 0.0002945) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.101357 ± 0.000304566 (W 0.000452486) | 0.247722 ± 0.00106598 (W 0.00143371) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.104227 ± 0.000545191 (W 0.000468236) | 0.210093 ± 0.000349429 (W 0.00174076) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.267121 ± 0.000661355 (W 0.00118295) | 0.467746 ± 0.00446251 (W 0.00166213) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.335049 ± 0.000793492 (W 0.00164641) | 0.430127 ± 0.00376993 (W 0.00205519) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.448956 ± 0.00112012 (W 0.00194589) | 0.824454 ± 0.00256256 (W 0.00223362) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.572092 ± 0.00238453 (W 0.0032788) | 0.724477 ± 0.00345465 (W 0.00141822) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.53156 ± 0.0113729 (W 0.00405795) | 3.85822 ± 0.0533425 (W 0.0134603) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.15516 ± 0.00311424 (W 0.00699797) | 2.99293 ± 0.0199531 (W 0.0132216) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.88238 ± 0.306999 (W 0.0107269) | 17.4417 ± 0.0650235 (W 0.0363793) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.6976 ± 0.0181404 (W 0.0269662) | 13.4306 ± 0.0801013 (W 0.0187936) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.919741 ± 0.00214746 (W 0.002072) | 2.62409 ± 0.0238078 (W 0.0285784) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.33626 ± 0.0043401 (W 0.00427084) | 1.6787 ± 0.0228363 (W 0.0224676) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 32.4713 ± 1.11126 (W 0.847423) | 94.5408 ± 0.296996 (W 0.381908) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 37.0379 ± 0.231647 (W 0.149667) | 52.2558 ± 0.828279 (W 2.48068) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 12.6209 ± 0.271365 (W 0.0174319) | 15.6825 ± 1.697 (W 0.02594) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.7036 ± 0.0156814 (W 0.0329331) | 17.8105 ± 15.7099 (W 0.020451) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.583472 ± 0.0110553 (W 0.00296621) | 0.6399 ± 0.00139393 (W 0.00370999) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.466666 ± 0.00499699 (W 0.00124458) | 0.572322 ± 0.00357199 (W 0.00180873) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049709 ± 0.000296193 (W 6.68079e-05) | 0.106736 ± 0.00013027 (W 0.00077867) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.050099 ± 0.000268068 (W 4.15006e-05) | 0.107097 ± 0.000137369 (W 0.000935091) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.218033 ± 0.00109168 (W 0.000489896) | 0.426936 ± 0.00149237 (W 0.00141643) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.217913 ± 0.000809154 (W 0.000846599) | 0.428667 ± 0.000744923 (W 0.00116586) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.533231 ± 0.00476139 (W 0.00327662) | 0.992799 ± 0.00452313 (W 0.000845399) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.539211 ± 0.00292984 (W 0.0050919) | 0.993958 ± 0.00259336 (W 0.00184067) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.04325 ± 0.00193533 (W 0.00555918) | 1.96007 ± 0.00529283 (W 0.00410212) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.04568 ± 0.00412941 (W 0.00581208) | 1.96612 ± 0.0014835 (W 0.00459288) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 5.02392 ± 0.0216607 (W 0.0262551) | 10.8091 ± 0.0814231 (W 0.0137858) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 5.06543 ± 0.130696 (W 0.0110852) | 10.9063 ± 0.0850614 (W 0.0138228) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 25.3115 ± 0.298162 (W 0.352726) | 41.2494 ± 1.21472 (W 0.0836921) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 25.5666 ± 0.148841 (W 0.317801) | 39.4751 ± 0.223484 (W 0.0608545) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.97116 ± 0.00969268 (W 0.00211459) | 1.4533 ± 0.00589189 (W 0.00503584) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.971409 ± 0.00889363 (W 0.00228369) | 1.46199 ± 0.00946989 (W 0.00505582) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.7224 ± 0.100641 (W 0.0402345) | 39.0679 ± 0.052953 (W 0.0431508) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.7711 ± 0.39976 (W 0.0461362) | 43.7764 ± 5.40064 (W 0.03239) | - | 🔵 colmat 1.58× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 19.1264 ± 0.203629 (W 0.0378667) | 30.1365 ± 0.0290263 (W 0.0358782) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 19.1029 ± 0.0660305 (W 0.021142) | 30.2507 ± 0.512806 (W 0.0413828) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.907951 ± 0.00211544 (W 0.00293695) | 1.39437 ± 0.00483497 (W 0.00767647) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.910871 ± 0.00258881 (W 0.00283953) | 1.39268 ± 0.00614616 (W 0.00952395) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.125546 ± 0.000490748 (W 0.0001868) | 0.155885 ± 0.00093179 (W 0.000671603) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126006 ± 6.50641e-05 (W 0.000203298) | 0.156166 ± 0.00222481 (W 0.000264674) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.433576 ± 0.0010243 (W 0.00173781) | 0.738486 ± 0.00108422 (W 0.00154924) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.435966 ± 0.00162521 (W 0.00143646) | 0.738117 ± 0.00221332 (W 0.0016932) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.922531 ± 0.00632068 (W 0.00661038) | 1.78469 ± 0.000785271 (W 0.00195993) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.930731 ± 0.00506497 (W 0.006814) | 1.79174 ± 0.00120601 (W 0.00464872) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.71549 ± 0.00581501 (W 0.00394754) | 2.54818 ± 0.00456686 (W 0.00591468) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.71312 ± 0.0103655 (W 0.00729086) | 2.5528 ± 0.00433585 (W 0.00752016) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.55436 ± 0.149163 (W 0.0288293) | 13.5123 ± 0.0312719 (W 0.0259582) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 7.53548 ± 0.0173806 (W 0.0138764) | 13.4587 ± 0.0840053 (W 0.0286142) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 38.3678 ± 0.0797927 (W 0.0469723) | 52.8515 ± 0.776797 (W 0.121568) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 38.8116 ± 0.271745 (W 0.0874003) | 53.8975 ± 0.293664 (W 0.544082) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.41492 ± 0.00980281 (W 0.00390719) | 2.08277 ± 0.00705056 (W 0.00360755) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.43292 ± 0.00714906 (W 0.00304485) | 2.10318 ± 0.00360452 (W 0.00627737) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 44.2895 ± 0.992802 (W 0.111447) | 59.694 ± 3.90756 (W 0.112982) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 44.5662 ± 0.165695 (W 0.0517537) | 60.0049 ± 3.30021 (W 0.229128) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 35.9675 ± 0.288195 (W 0.0768463) | 47.4086 ± 0.246684 (W 0.0414152) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.0881 ± 0.00692021 (W 0.109775) | 47.7018 ± 0.0862698 (W 0.0496509) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.36314 ± 0.00649247 (W 0.00413064) | 2.04957 ± 0.0100457 (W 0.00360706) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.38888 ± 0.00820052 (W 0.00423396) | 2.08188 ± 0.0223256 (W 0.00403721) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052168 ± 0.000149968 (W 0.000163647) | 0.093727 ± 0.000119304 (W 0.000125499) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.052808 ± 3e-05 (W 0.000155603) | 0.094157 ± 0.000361156 (W 0.00109828) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166965 ± 0.000651997 (W 0.000771428) | 0.396487 ± 0.00069532 (W 0.00127747) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.168485 ± 0.000971202 (W 0.000746298) | 0.398518 ± 0.00114382 (W 0.00104634) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348619 ± 0.000527352 (W 0.00211174) | 0.927341 ± 0.000869387 (W 0.00162387) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.349939 ± 0.000906035 (W 0.00144754) | 0.931951 ± 0.00187649 (W 0.00173165) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.60576 ± 0.00145194 (W 0.001853) | 1.81674 ± 0.00351961 (W 0.00139427) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.60908 ± 0.00150618 (W 0.00157922) | 1.81479 ± 0.00257532 (W 0.00262918) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.45852 ± 0.011728 (W 0.00585243) | 7.04491 ± 0.0144885 (W 0.0100349) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 2.45851 ± 0.0118532 (W 0.00363551) | 7.06991 ± 0.0237798 (W 0.00618984) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.2956 ± 0.0947358 (W 0.033836) | 26.8217 ± 0.116168 (W 0.0253272) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 13.406 ± 0.0265952 (W 0.0104961) | 26.909 ± 0.169268 (W 0.503052) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.409217 ± 0.000506853 (W 0.00136746) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.19342 ± 0.00108133 (W 0.00341177) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.71693 ± 0.022858 (W 0.00737672) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1888 ± 0.0252167 (W 0.0171378) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 46.6555 ± 0.238038 (W 0.0587009) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 192.266 ± 0.354084 (W 0.237179) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00948 ± 9.49228e-05 (W 0.000148816) | 0.013769 ± 8.14453e-05 (W 5.23765e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00958 ± 0.000110817 (W 8.76088e-05) | 0.01378 ± 2.09841e-05 (W 7.95506e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036459 ± 7.82326e-05 (W 0.00043462) | 0.036159 ± 0.000298161 (W 0.00101756) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036629 ± 0.000105453 (W 0.000263101) | 0.036529 ± 9.71253e-05 (W 0.000328695) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.076867 ± 0.000341717 (W 0.000491319) | 0.078098 ± 0.000187172 (W 0.000872918) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.076388 ± 0.000372116 (W 0.00102465) | 0.078427 ± 0.000309452 (W 0.000416209) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.124926 ± 0.000618088 (W 0.000809811) | 0.125276 ± 0.00089202 (W 0.00141734) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.124416 ± 0.000620734 (W 0.000750979) | 0.124686 ± 0.000327159 (W 0.00168623) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.768244 ± 0.0107983 (W 0.00286408) | 0.772166 ± 0.00243235 (W 0.00220064) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.768766 ± 0.0055014 (W 0.00298636) | 0.792475 ± 0.00993769 (W 0.00268607) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.32621 ± 0.00999633 (W 0.00627766) | 5.32251 ± 0.0271456 (W 0.00958737) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.33189 ± 0.0201346 (W 0.0090656) | 5.3123 ± 0.0494844 (W 0.00156584) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.214164 ± 0.00045323 (W 0.00152939) | 0.227423 ± 0.00542382 (W 0.00101553) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.214743 ± 0.00116895 (W 0.000877467) | 0.231043 ± 0.00653193 (W 0.00113601) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.836 ± 0.0728384 (W 0.130379) | 13.2056 ± 0.0865861 (W 0.0526991) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.6926 ± 0.0316206 (W 0.0855343) | 13.1886 ± 0.038799 (W 0.08249) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00849 ± 6.245e-05 (W 6.18724e-05) | 0.0065 ± 6.02771e-05 (W 3.67723e-05) | 0.00454 ± 0.00021166 (W 2.59654e-05) | 🔴 colmat 1.31× slower than `faer` | 🔴 colmat 1.87× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009809 ± 3.04467e-05 (W 8.11369e-05) | 0.007589 ± 4.00042e-05 (W 5.36498e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030819 ± 0.000311401 (W 0.000300782) | 0.026419 ± 0.000154306 (W 5.71839e-05) | 0.022109 ± 0.000698947 (W 0.00020115) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.39× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.034828 ± 0.000135967 (W 0.000228544) | 0.029739 ± 0.0001253 (W 0.000787953) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.062069 ± 0.000196359 (W 0.000440995) | 0.068398 ± 0.000645936 (W 0.000818855) | 0.050469 ± 9.88956e-05 (W 0.000477286) | 🔵 colmat 1.10× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-aocl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.107756 ± 0.000201743 (W 0.00092889) | 0.073127 ± 0.000140998 (W 0.00109436) | - | 🔴 colmat 1.47× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.110147 ± 0.000320516 (W 0.000556585) | 0.146996 ± 0.00139057 (W 0.00218449) | 0.072158 ± 0.00108704 (W 0.000657512) | 🔵 colmat 1.33× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` |  |
| `lu/n128/b1 [api-inclusive]` | 0.199194 ± 0.000975961 (W 0.00235963) | 0.158785 ± 0.0008903 (W 0.00246556) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.428136 ± 0.000265393 (W 0.00212723) | 0.715508 ± 0.00442888 (W 0.0108357) | 0.537063 ± 0.00179918 (W 0.00362507) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `lu/n256/b1 [api-inclusive]` | 0.829394 ± 0.00841952 (W 0.00248643) | 0.768346 ± 0.00636444 (W 0.0116075) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.96898 ± 0.0099712 (W 0.00245037) | 3.03453 ± 0.0305097 (W 0.0839529) | 3.0973 ± 0.00542837 (W 0.00527284) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.45709 ± 0.017248 (W 0.00751664) | 3.17193 ± 0.0242433 (W 0.0493631) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.281001 ± 0.000825682 (W 0.00134549) | 0.362589 ± 0.000992531 (W 0.00202553) | 0.29909 ± 0.00234403 (W 0.00135751) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31868 ± 0.000809032 (W 0.00197926) | 0.395987 ± 0.00171701 (W 0.0021777) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.29955 ± 0.215114 (W 0.0128196) | 7.97547 ± 0.661348 (W 0.0158039) | 6.52899 ± 0.189115 (W 0.0213255) | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.71 of the difference) | · | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 6.82871 ± 0.0440541 (W 0.0120236) | 8.50837 ± 0.337782 (W 0.0418806) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.50833 ± 0.0108861 (W 0.0104032) | 8.11237 ± 0.926318 (W 0.95456) | 12.2881 ± 0.0242799 (W 0.0160282) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.02185 ± 0.0122235 (W 0.014073) | 7.80231 ± 0.567478 (W 0.543256) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.136316 ± 0.000231589 (W 0.000722391) | 0.186134 ± 0.0210796 (W 0.0253866) | 0.128956 ± 0.000497427 (W 0.000633522) | 🔵 colmat 1.37× faster than `faer` (marginal: spread 0.83 of the difference) | 🔴 colmat 1.06× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.165345 ± 0.000538609 (W 0.00100914) | 0.186174 ± 0.0246044 (W 0.0200764) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01046 ± 4.50925e-05 (W 4.11133e-05) | 0.00939 ± 4.93288e-05 (W 3.98146e-05) | 0.104757 ± 0.00256949 (W 0.000102637) | 🔴 colmat 1.11× slower than `faer` | 🔵 colmat 10.02× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011849 ± 9.12159e-05 (W 8.64887e-05) | 0.01048 ± 7.02163e-05 (W 5.29084e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.067588 ± 0.000161091 (W 0.000254592) | 0.056298 ± 0.000174738 (W 0.000789588) | 1.82368 ± 0.00717811 (W 0.00326548) | 🔴 colmat 1.20× slower than `faer` | 🔵 colmat 26.98× faster than `lapack-aocl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.070667 ± 0.000310065 (W 0.000250234) | 0.058858 ± 0.00022053 (W 0.000653031) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.168084 ± 0.00119043 (W 0.0012469) | 0.173795 ± 0.00067827 (W 0.00104919) | 6.25648 ± 0.0233325 (W 0.0176019) | · | 🔵 colmat 37.22× faster than `lapack-aocl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.213573 ± 0.00118655 (W 0.00137134) | 0.174455 ± 0.000331376 (W 0.0010251) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.277871 ± 0.000886927 (W 0.00139669) | 0.493825 ± 0.00444882 (W 0.00413526) | 14.8822 ± 0.053778 (W 0.0130776) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 53.56× faster than `lapack-aocl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.359249 ± 0.00089536 (W 0.00199861) | 0.491194 ± 0.00379233 (W 0.00282105) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.19558 ± 0.00266043 (W 0.00243494) | 3.90432 ± 0.0191776 (W 0.00847004) | 118.237 ± 0.183719 (W 0.122762) | 🔵 colmat 3.27× faster than `faer` | 🔵 colmat 98.89× faster than `lapack-aocl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.53722 ± 0.0132148 (W 0.00431141) | 3.82925 ± 0.00459205 (W 0.0114157) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 7.03718 ± 0.0317749 (W 0.00704701) | 17.2856 ± 0.128107 (W 0.027753) | 971.319 ± 11.3119 (W 2.70588) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 138.03× faster than `lapack-aocl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.96588 ± 0.0359177 (W 0.00932943) | 16.2856 ± 0.0388064 (W 0.0121587) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.493154 ± 0.00242929 (W 0.00228494) | 1.14161 ± 0.0044985 (W 0.00167978) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.525654 ± 0.000687064 (W 0.00219121) | 1.1195 ± 0.00182812 (W 0.0024241) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 19.3166 ± 0.167719 (W 0.0284113) | 21.4106 ± 0.030751 (W 0.024803) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.8829 ± 0.0767483 (W 0.0250972) | 21.0642 ± 2.10915 (W 0.0320451) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 23.6622 ± 1.80669 (W 0.0529413) | 41.1275 ± 0.0414599 (W 0.053194) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 21.4642 ± 0.022439 (W 0.0309588) | 39.0045 ± 0.0360668 (W 0.128986) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.581071 ± 0.00115069 (W 0.00281833) | 1.56687 ± 0.0224733 (W 0.00320169) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.555282 ± 0.00146872 (W 0.00214161) | 1.55989 ± 0.0301954 (W 0.00403385) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00296 ± 8.20183e-05 (W 2.79857e-05) | 0.003 ± 5e-05 (W 1.73205e-05) | 0.029519 ± 0.000140001 (W 5.30396e-05) | · | 🔵 colmat 9.97× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00351 ± 9.29157e-05 (W 2.40873e-05) | 0.00347 ± 1.1547e-05 (W 3.79763e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015499 ± 0.000158219 (W 0.0001275) | 0.018749 ± 0.000175024 (W 4.76372e-05) | 0.062248 ± 0.000648961 (W 0.00168465) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.02× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017659 ± 9.17624e-05 (W 0.000105968) | 0.02024 ± 9.71253e-05 (W 6.77879e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.037749 ± 0.000181475 (W 0.000126965) | 0.045028 ± 9.86577e-05 (W 0.000224749) | 0.095557 ± 0.00058046 (W 0.00126692) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-aocl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043689 ± 8.96679e-05 (W 9.01349e-05) | 0.049708 ± 0.000110151 (W 0.00103922) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.065747 ± 0.000408363 (W 0.000241205) | 0.091157 ± 0.000454313 (W 0.00302043) | 0.134526 ± 0.000398037 (W 0.00262712) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-aocl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076048 ± 0.000200333 (W 0.000150454) | 0.097687 ± 0.00104886 (W 0.00186559) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.235553 ± 0.000757298 (W 0.00183917) | 0.350659 ± 0.000952838 (W 0.00562142) | 0.378798 ± 0.000980272 (W 0.00389732) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.273371 ± 0.000424774 (W 0.00844141) | 0.403178 ± 0.00375525 (W 0.00541879) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.9564 ± 0.0012564 (W 0.00201417) | 1.27939 ± 0.0537393 (W 0.0417796) | 1.26082 ± 0.0145256 (W 0.00519529) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.26917 ± 0.0048724 (W 0.0279967) | 1.38932 ± 0.0345494 (W 0.040435) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0009 ± 1e-05 (W 2.34521e-05) | 0.00084 ± 5.7735e-06 (W 5.47723e-06) | 0.00079 ± 1e-05 (W 2.48998e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00217 ± 3e-05 (W 3.03315e-05) | 0.00206 ± 5.7735e-07 (W 2.38579e-05) | 0.00166 ± 5.7735e-06 (W 2.58844e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00383 ± 2.3094e-05 (W 4.28742e-05) | 0.00359 ± 3.51188e-05 (W 2.04939e-05) | 0.00281 ± 1.52753e-05 (W 1.73205e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00566 ± 1.52753e-05 (W 3.46583e-05) | 0.0051 ± 2.12211e-05 (W 1.52381e-05) | 0.00422 ± 3.05505e-05 (W 3.31662e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.34× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01747 ± 0.0006717 (W 0.000993204) | 0.01724 ± 8.544e-05 (W 7.08964e-05) | 0.013299 ± 0.000144777 (W 9.29855e-05) | · | 🔴 colmat 1.31× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.045859 ± 0.00389645 (W 0.00307919) | 0.043799 ± 0.00134604 (W 0.000235294) | 0.051569 ± 0.00011756 (W 0.000244831) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00941 ± 0.000125301 (W 9.25327e-05) | 0.007139 ± 3.59212e-05 (W 3.79763e-05) | 0.00501 ± 4.16333e-05 (W 3.15309e-05) | 🔴 colmat 1.32× slower than `faer` | 🔴 colmat 1.88× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01063 ± 5.91636e-05 (W 5.36302e-05) | 0.0083 ± 7e-05 (W 2.58496e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031539 ± 0.000112694 (W 0.000196647) | 0.028059 ± 0.000909963 (W 7.87401e-05) | 0.021679 ± 0.000800231 (W 0.000132023) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.45× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.035659 ± 0.000265769 (W 0.000182042) | 0.031199 ± 0.000653631 (W 0.000217899) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.061988 ± 0.000397366 (W 0.000239416) | 0.070258 ± 0.000508901 (W 0.000992027) | 0.043639 ± 0.0001305 (W 0.000165439) | 🔵 colmat 1.13× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-aocl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108157 ± 0.00122556 (W 0.00178072) | 0.078248 ± 0.0013309 (W 0.00259083) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.109906 ± 9.62306e-05 (W 0.000450979) | 0.141485 ± 0.000953845 (W 0.00166519) | 0.065478 ± 0.000242693 (W 0.000422339) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.68× slower than `lapack-aocl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.121876 ± 0.000642106 (W 0.00046216) | 0.153355 ± 0.00161651 (W 0.00177434) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.412427 ± 0.0024621 (W 0.00161213) | 0.63573 ± 0.00840584 (W 0.00505222) | 0.361088 ± 0.00113174 (W 0.00125137) | 🔵 colmat 1.54× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` |  |
| `solve/n256/b1 [api-inclusive]` | 0.493594 ± 0.198402 (W 0.0018272) | 0.697068 ± 0.00220842 (W 0.0108158) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.94282 ± 0.00330324 (W 0.00399955) | 2.81998 ± 0.00981495 (W 0.0625866) | 2.17818 ± 0.00669707 (W 0.00508866) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n512/b1 [api-inclusive]` | 3.42478 ± 0.0165832 (W 0.00742157) | 3.0567 ± 0.0167875 (W 0.0627015) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.010029 ± 0.000236468 (W 3.37224e-05) | 0.031059 ± 5e-05 (W 0.000272892) | 0.012889 ± 0.00010208 (W 4.71201e-05) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.051858 ± 0.000157735 (W 8.69494e-05) | 0.134246 ± 0.00261023 (W 0.00160308) | 0.061318 ± 0.00043589 (W 9.44987e-05) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` |  |
| `qr_factor/n96/b1` | 0.166535 ± 0.000293871 (W 0.000832628) | 0.269411 ± 0.00297629 (W 0.00155862) | 0.172164 ± 0.00137286 (W 0.00613495) | 🔵 colmat 1.62× faster than `faer` | · |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.268921 ± 0.00225125 (W 0.00140937) | 0.412446 ± 0.00301859 (W 0.0026741) | 0.374178 ± 0.00184571 (W 0.0013014) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `qr_factor/n256/b1` | 0.855591 ± 0.00056433 (W 0.00319634) | 1.43513 ± 0.00848257 (W 0.00478035) | 1.82882 ± 0.0159969 (W 0.0128575) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `qr_factor/n512/b1` | 4.23812 ± 0.0260871 (W 0.00712494) | 5.18006 ± 0.0331411 (W 0.00936385) | 8.3138 ± 0.0603168 (W 0.0170443) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.596312 ± 0.00197135 (W 0.00286681) | 0.911321 ± 0.00319866 (W 0.00177727) | 0.857433 ± 0.0011566 (W 0.00439716) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-aocl` |  |
| `qr_factor/4096x256/b1` | 12.4969 ± 0.0357179 (W 0.0123241) | 18.8423 ± 0.0302479 (W 0.0180725) | 34.2824 ± 0.4921 (W 0.11789) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.44898 ± 0.0560067 (W 0.00811614) | 9.58843 ± 0.0558893 (W 0.0302836) | 47.5161 ± 1.43153 (W 0.103362) | · | 🔵 colmat 5.03× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.33054 ± 0.000597746 (W 0.00113903) | 0.362158 ± 0.0015594 (W 0.00115075) | 1.2745 ± 0.0213039 (W 0.00388169) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02128 ± 6.68356e-05 (W 4.40375e-05) | 0.052508 ± 0.000274336 (W 0.000291438) | 0.024379 ± 0.000320468 (W 6.83827e-05) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023319 ± 8.7178e-05 (W 9.39691e-05) | 0.054788 ± 0.000489439 (W 0.000658308) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.093967 ± 0.00122087 (W 0.000179232) | 0.192754 ± 0.00217663 (W 0.00137638) | 0.159815 ± 0.000512602 (W 0.00218074) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.099527 ± 0.000197122 (W 0.000413679) | 0.212693 ± 0.000879267 (W 0.00183203) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.243013 ± 0.00055675 (W 0.000936051) | 0.357709 ± 0.00390655 (W 0.0020875) | 0.342359 ± 0.00110718 (W 0.00333847) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-aocl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.323738 ± 0.00144452 (W 0.00293936) | 0.428985 ± 0.00512991 (W 0.00275093) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.413396 ± 0.00212438 (W 0.00208272) | 0.570851 ± 0.00116936 (W 0.00147886) | 0.665729 ± 0.00262081 (W 0.00295392) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.556553 ± 0.00144781 (W 0.00204408) | 0.708486 ± 0.00251646 (W 0.00243083) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.44765 ± 0.00254622 (W 0.00403375) | 2.05175 ± 0.0128707 (W 0.00449624) | 3.25583 ± 0.0164482 (W 0.0115149) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-aocl` |  |
| `qr/n256/b1 [api-inclusive]` | 2.09327 ± 0.0120402 (W 0.00391161) | 2.68255 ± 0.01573 (W 0.00914008) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 8.04985 ± 0.0527714 (W 0.0209809) | 9.10876 ± 0.046272 (W 0.00734617) | 15.5584 ± 0.608222 (W 0.0238694) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 10.3885 ± 0.0307318 (W 0.0182925) | 11.5798 ± 0.0265729 (W 0.0121086) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.861703 ± 0.00174546 (W 0.00344314) | 1.17372 ± 0.00431618 (W 0.00326047) | 1.52701 ± 0.0135731 (W 0.00615364) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-aocl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.2577 ± 0.00358119 (W 0.00291573) | 1.59739 ± 0.00788824 (W 0.0258534) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.925 ± 0.0802245 (W 0.0330749) | 32.5646 ± 11.3014 (W 0.147617) | 56.224 ± 0.662546 (W 0.392341) | · | 🔵 colmat 2.09× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 34.4415 ± 0.281203 (W 0.286067) | 42.1243 ± 4.51405 (W 0.333895) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.1217 ± 0.0336331 (W 0.0214312) | 10.2822 ± 0.0505723 (W 0.0360101) | 49.4621 ± 0.68005 (W 0.119678) | · | 🔵 colmat 4.89× faster than `lapack-aocl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.5441 ± 0.0636076 (W 0.0206991) | 10.7898 ± 0.0500133 (W 0.0641346) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.366949 ± 0.00148018 (W 0.00110127) | 0.408857 ± 0.00246658 (W 0.00185682) | 1.36074 ± 0.0167691 (W 0.00574732) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-aocl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.398657 ± 0.000417968 (W 0.00100771) | 0.447746 ± 0.000950807 (W 0.00165113) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050248 ± 0.0001795 (W 6.52242e-05) | 0.104977 ± 0.000209429 (W 7.64212e-05) | 0.064138 ± 0.000111355 (W 0.000227829) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050468 ± 0.000174319 (W 7.63819e-05) | 0.105657 ± 0.000149901 (W 0.000782563) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.215843 ± 0.000487545 (W 0.00095349) | 0.410805 ± 0.00123139 (W 0.00114421) | 0.232632 ± 0.00166016 (W 0.0010604) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.217313 ± 0.00153013 (W 0.000469132) | 0.412997 ± 0.00153744 (W 0.00117253) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.534494 ± 0.000330631 (W 0.00609071) | 0.972049 ± 0.00432298 (W 0.000763016) | 0.56858 ± 0.00452877 (W 0.00134573) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.538223 ± 0.00151435 (W 0.00490754) | 0.97463 ± 0.00313728 (W 0.00128256) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.03888 ± 0.0114763 (W 0.00630149) | 1.93685 ± 0.0019942 (W 0.00275416) | 1.1611 ± 0.00232368 (W 0.0026625) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.03509 ± 0.00510727 (W 0.00851705) | 1.9413 ± 0.00354171 (W 0.004848) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.79345 ± 0.0222642 (W 0.0165106) | 10.3805 ± 0.0499635 (W 0.0150418) | 6.78942 ± 0.0364482 (W 0.0111524) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-aocl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.81196 ± 0.0363503 (W 0.023077) | 10.5158 ± 0.0542552 (W 0.0225659) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 22.3445 ± 0.142655 (W 0.109723) | 37.8586 ± 0.229212 (W 0.0281578) | 33.4514 ± 0.183605 (W 0.0717397) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-aocl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 22.3498 ± 0.0429531 (W 0.0838703) | 37.6153 ± 0.213106 (W 0.0488531) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.919391 ± 0.0024045 (W 0.00194023) | 1.40359 ± 0.00205826 (W 0.00475302) | 1.1636 ± 0.0129985 (W 0.00362768) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.916911 ± 0.00400558 (W 0.00248936) | 1.40302 ± 0.00522548 (W 0.00269451) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 19.0902 ± 0.0829074 (W 0.0492559) | 30.192 ± 0.0311473 (W 0.0339558) | 43.1115 ± 0.64439 (W 0.151813) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-aocl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 19.1461 ± 0.205595 (W 0.0348889) | 30.235 ± 0.151271 (W 0.0281278) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.7155 ± 0.093355 (W 0.0801601) | 39.0061 ± 2.89581 (W 0.0335614) | 125.886 ± 1.92512 (W 2.45495) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 4.54× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.7783 ± 0.106934 (W 0.0857668) | 39.1158 ± 0.0269251 (W 0.0670326) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.973769 ± 0.00206994 (W 0.00190422) | 1.46185 ± 0.0055583 (W 0.00478163) | 2.41653 ± 0.0377859 (W 0.00883841) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.978589 ± 0.00528771 (W 0.00222785) | 1.45186 ± 0.00583735 (W 0.00502265) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124006 ± 0.000471734 (W 0.000243249) | 0.153985 ± 0.000491664 (W 0.000786174) | 0.137806 ± 0.000646421 (W 0.000943704) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.124476 ± 0.000456107 (W 0.000224989) | 0.153375 ± 0.000919039 (W 0.000787878) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.430926 ± 0.00123856 (W 0.00136379) | 0.758286 ± 0.00109672 (W 0.00120976) | 0.539093 ± 0.000809708 (W 0.00187655) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.432526 ± 6.28517e-05 (W 0.00178844) | 0.758747 ± 0.00039675 (W 0.00132659) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.924551 ± 0.00455441 (W 0.00414797) | 1.76143 ± 0.0038118 (W 0.00304458) | 1.29419 ± 0.00212789 (W 0.00493321) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-aocl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.927231 ± 0.0011432 (W 0.0070685) | 1.76314 ± 0.00386797 (W 0.00322261) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.69037 ± 0.00214514 (W 0.00774756) | 2.54321 ± 0.00518678 (W 0.00774412) | 2.34948 ± 0.00596714 (W 0.00923409) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.6979 ± 0.0101666 (W 0.00540491) | 2.54982 ± 0.0073385 (W 0.0072997) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 7.2454 ± 0.00292011 (W 0.0210442) | 13.037 ± 0.00886557 (W 0.0125065) | 12.0093 ± 0.0934997 (W 0.0187562) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 7.32644 ± 0.0351229 (W 0.0145011) | 13.133 ± 0.0280131 (W 0.0323505) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 35.3007 ± 0.116377 (W 0.0396506) | 52.3723 ± 1.16832 (W 0.102715) | 65.3952 ± 2.14407 (W 0.39074) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 35.692 ± 0.131481 (W 0.0838742) | 50.5525 ± 0.184754 (W 0.087532) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.34645 ± 0.00600914 (W 0.00309444) | 2.02875 ± 0.00872176 (W 0.00289552) | 2.39695 ± 0.0183329 (W 0.00376228) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-aocl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.36683 ± 0.00615398 (W 0.00385808) | 2.03068 ± 0.00870318 (W 0.00431429) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 35.6701 ± 0.463465 (W 0.0547357) | 47.4324 ± 7.01417 (W 0.062866) | 96.9235 ± 7.54752 (W 1.2539) | · | 🔵 colmat 2.72× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 35.6778 ± 0.0608454 (W 0.0490362) | 47.3773 ± 2.04522 (W 0.0348368) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 44.5784 ± 0.144437 (W 0.0768048) | 56.3531 ± 0.112969 (W 0.147762) | 236.797 ± 5.3745 (W 2.11692) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 5.31× faster than `lapack-aocl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 44.4378 ± 0.187859 (W 0.126977) | 56.5091 ± 0.191161 (W 0.131041) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.43365 ± 0.00707778 (W 0.00952192) | 2.11239 ± 0.00794523 (W 0.00347014) | 4.85162 ± 0.126042 (W 0.00673508) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 3.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.44398 ± 0.00584445 (W 0.00466099) | 2.12581 ± 0.00375166 (W 0.0222544) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.052059 ± 0.000234926 (W 0.000127664) | 0.093907 ± 0.000311929 (W 0.000157497) | 0.098137 ± 0.000741728 (W 7.73305e-05) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.052529 ± 0.000251496 (W 0.000137638) | 0.094407 ± 0.000498631 (W 0.000791473) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.166405 ± 0.000636946 (W 0.000318552) | 0.396068 ± 0.00187481 (W 0.00179705) | 0.418737 ± 0.00126147 (W 0.00188384) | 🔵 colmat 2.38× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-aocl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.168085 ± 0.000532666 (W 0.000625155) | 0.397758 ± 0.000379685 (W 0.00141429) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.348399 ± 0.00060542 (W 0.00122781) | 0.925341 ± 0.000613813 (W 0.000877273) | 1.01015 ± 0.00288633 (W 0.00175705) | 🔵 colmat 2.66× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-aocl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.350639 ± 0.00192323 (W 0.00176323) | 0.930541 ± 0.00125216 (W 0.00175934) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.595461 ± 0.00247031 (W 0.00251543) | 1.80822 ± 0.00167497 (W 0.00452653) | 1.95393 ± 0.00478881 (W 0.00667467) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-aocl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.599209 ± 0.00309359 (W 0.00255211) | 1.81132 ± 0.00975928 (W 0.0029082) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.41494 ± 0.00211614 (W 0.00284545) | 6.96234 ± 0.0132648 (W 0.0064201) | 10.8277 ± 0.101748 (W 0.0244425) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 4.48× faster than `lapack-aocl` |  |
| `eigh/n256/b1 [api-inclusive]` | 2.42482 ± 0.0084646 (W 0.00351907) | 6.93753 ± 0.0291899 (W 0.010453) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 13.173 ± 0.0128544 (W 0.0133174) | 25.6448 ± 0.171244 (W 0.0423536) | 69.6841 ± 1.1723 (W 0.20012) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 5.29× faster than `lapack-aocl` |  |
| `eigh/n512/b1 [api-inclusive]` | 13.2698 ± 0.0534295 (W 0.0234333) | 25.8803 ± 0.117578 (W 0.16983) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.408757 ± 0.000852467 (W 0.00151795) | - | 1.10603 ± 0.00877803 (W 0.00125508) | - | 🔵 colmat 2.71× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.18074 ± 0.00381198 (W 0.00551136) | - | 5.84247 ± 0.0273096 (W 0.0129785) | - | 🔵 colmat 2.68× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n96/b1` | 5.8573 ± 0.0116213 (W 0.00841588) | - | 11.2466 ± 0.0344709 (W 0.0132244) | - | 🔵 colmat 1.92× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 10.1825 ± 0.0132671 (W 0.00642225) | - | 20.8639 ± 0.0456413 (W 0.0424391) | - | 🔵 colmat 2.05× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n256/b1` | 46.0329 ± 0.0529815 (W 0.0855052) | - | 70.8547 ± 0.986202 (W 0.0902066) | - | 🔵 colmat 1.54× faster than `lapack-aocl` | `*` one row has no measurement here |
| `eig/n512/b1` | 187.109 ± 0.223675 (W 0.123099) | - | 423.804 ± 1.65887 (W 0.60145) | - | 🔵 colmat 2.27× faster than `lapack-aocl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00958 ± 5.64535e-05 (W 0.000101268) | 0.013719 ± 8.09135e-05 (W 6.58354e-05) | 0.042709 ± 0.000633798 (W 0.000966847) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 4.46× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00978 ± 0.000117886 (W 0.000112903) | 0.013699 ± 4.10731e-05 (W 7.1654e-05) | 0.01116 ± 5e-05 (W 2.87976e-05) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.036449 ± 0.000147986 (W 0.00024773) | 0.035519 ± 0.000117898 (W 0.000149164) | 0.078898 ± 0.0006002 (W 0.000756612) | · | 🔵 colmat 2.16× faster than `lapack-aocl` |  |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.036269 ± 6.96443e-05 (W 0.000174156) | 0.036179 ± 0.000209841 (W 0.000362864) | 0.095957 ± 0.000744782 (W 0.00141263) | · | 🔵 colmat 2.65× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.075408 ± 0.00033759 (W 0.000374031) | 0.076778 ± 0.0002311 (W 0.0009066) | 0.119086 ± 0.000117189 (W 0.00114836) | · | 🔵 colmat 1.58× faster than `lapack-aocl` |  |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.074487 ± 0.000803001 (W 0.00023673) | 0.077057 ± 0.000155522 (W 0.000505044) | 0.166285 ± 0.00145351 (W 0.002088) | · | 🔵 colmat 2.23× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.122496 ± 0.00040501 (W 0.000791909) | 0.122877 ± 0.000771415 (W 0.00127186) | 0.373179 ± 0.00327227 (W 0.00193836) | · | 🔵 colmat 3.05× faster than `lapack-aocl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.121526 ± 0.000377536 (W 0.000667023) | 0.122216 ± 0.000142945 (W 0.000958368) | 0.28834 ± 0.00106708 (W 0.00377205) | · | 🔵 colmat 2.37× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.765575 ± 0.00120212 (W 0.00254092) | 0.771136 ± 0.0153967 (W 0.00310296) | 2.37188 ± 0.0141429 (W 0.0102462) | · | 🔵 colmat 3.10× faster than `lapack-aocl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.766446 ± 0.00162007 (W 0.00222602) | 0.771635 ± 0.00370684 (W 0.00210953) | 1.41569 ± 0.0066008 (W 0.00592274) | · | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 5.29671 ± 0.0531374 (W 0.00462511) | 5.25765 ± 0.0846953 (W 0.00603707) | 12.0322 ± 0.234513 (W 0.0223058) | · | 🔵 colmat 2.27× faster than `lapack-aocl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 5.29889 ± 0.0477339 (W 0.00686098) | 5.2614 ± 0.0828786 (W 0.00666883) | 7.72748 ± 0.538509 (W 0.0410885) | · | 🔵 colmat 1.46× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.223433 ± 0.00126867 (W 0.00124969) | 0.261262 ± 0.00250901 (W 0.00149297) | 0.422806 ± 0.00679483 (W 0.00267722) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-aocl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.225383 ± 0.00129453 (W 0.00123121) | 0.264062 ± 0.00141935 (W 0.00211977) | 0.63544 ± 0.011682 (W 0.00567003) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.1347 ± 0.0277894 (W 0.0215518) | 16.1587 ± 2.39703 (W 0.0558205) | 16.8655 ± 12.0138 (W 0.600283) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.1728 ± 1.13677 (W 0.0356332) | 15.0987 ± 5.20478 (W 0.0374686) | 23.3911 ± 47.8529 (W 0.0665694) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00421 ± 8.66025e-05 (W 4.72229e-05) | 0.00511 ± 0.00012741 (W 2.88097e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00558 ± 6.55744e-05 (W 4.13425e-05) | 0.004729 ± 6.37207e-05 (W 9.13247e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01314 ± 2.36714e-05 (W 6.74263e-05) | 0.02308 ± 7.62693e-05 (W 0.000197639) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.017449 ± 4.3589e-05 (W 0.000154752) | 0.017019 ± 2.64575e-05 (W 0.000127919) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035629 ± 0.000222711 (W 0.00107196) | 0.057818 ± 0.000244336 (W 0.000573581) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036659 ± 0.000110604 (W 0.00016582) | 0.038479 ± 0.000438444 (W 0.000453057) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.057908 ± 0.000546717 (W 0.00140644) | 0.115936 ± 0.00145191 (W 0.0012667) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059678 ± 0.00031 (W 0.000703186) | 0.075807 ± 0.000419166 (W 0.00139535) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.178065 ± 0.0025314 (W 0.00156038) | 0.984659 ± 0.0062728 (W 0.0200043) | - | 🔵 colmat 5.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.291921 ± 0.00118005 (W 0.00112011) | 0.374226 ± 0.00489588 (W 0.00608248) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.711038 ± 0.00143852 (W 0.00317356) | 5.2024 ± 0.0908678 (W 0.176473) | - | 🔵 colmat 7.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.22573 ± 0.000169308 (W 0.00408671) | 1.91682 ± 0.0433679 (W 0.03438) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.139475 ± 0.0014284 (W 0.000756881) | 0.525284 ± 0.00214975 (W 0.00767505) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161064 ± 0.000861323 (W 0.00119574) | 0.194934 ± 0.00167002 (W 0.00541124) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.03099 ± 0.0110689 (W 0.00480155) | 15.8382 ± 0.0766427 (W 0.0408098) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.80065 ± 0.0288327 (W 0.0379768) | 4.87281 ± 0.0145344 (W 0.0163117) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.974049 ± 0.00872508 (W 0.00864749) | 22.7462 ± 1.50164 (W 4.46144) | - | 🔵 colmat 23.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.44995 ± 0.0829062 (W 0.0566901) | 7.24966 ± 0.812828 (W 0.116217) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051709 ± 0.000662184 (W 0.000593947) | 1.08064 ± 0.261207 (W 0.253999) | - | 🔵 colmat 20.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126796 ± 0.000372066 (W 0.000441248) | 0.219313 ± 0.00415717 (W 0.0111748) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00683 ± 4.04145e-05 (W 2.10286e-05) | 0.00554 ± 9.07377e-05 (W 2.99533e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0086 ± 7.84241e-05 (W 7.60671e-05) | 0.00664 ± 7.0946e-05 (W 0.000105576) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025759 ± 0.000234592 (W 4.34074e-05) | 0.02325 ± 8.50314e-05 (W 2.79875e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030729 ± 0.000415251 (W 0.000106395) | 0.0256 ± 0.000116663 (W 7.26787e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.062908 ± 0.00131363 (W 0.000173925) | 0.057518 ± 0.000222785 (W 0.000118963) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.071858 ± 0.00114582 (W 0.000195121) | 0.060968 ± 0.000459674 (W 0.000106753) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.136026 ± 0.00141552 (W 0.000722655) | 0.128716 ± 0.000511566 (W 0.000916526) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.157884 ± 0.00066573 (W 0.00122114) | 0.133776 ± 0.000609161 (W 0.00102702) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.559853 ± 0.00284577 (W 0.00236018) | 0.867949 ± 0.00373652 (W 0.00861795) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.668159 ± 0.00222824 (W 0.00193262) | 0.844803 ± 0.00300386 (W 0.00294191) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.19727 ± 0.00269245 (W 0.00701744) | 6.77947 ± 0.0122833 (W 0.0163513) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.71158 ± 0.00406146 (W 0.0109632) | 6.33747 ± 0.114231 (W 0.00999294) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.257042 ± 0.000716682 (W 0.00192065) | 0.591321 ± 0.00828239 (W 0.00649003) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.279081 ± 0.000289885 (W 0.00160229) | 0.339159 ± 0.00459551 (W 0.00290913) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.17835 ± 0.0637415 (W 0.0157667) | 18.6185 ± 0.126971 (W 0.0553466) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.98873 ± 0.0525852 (W 0.0274048) | 8.17884 ± 0.040236 (W 0.0176502) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.51065 ± 0.040327 (W 0.00593724) | 6.22707 ± 0.0954869 (W 0.00761284) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.29195 ± 0.200585 (W 0.040324) | 18.8104 ± 3.17529 (W 0.0403674) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.178104 ± 0.000892934 (W 0.00113617) | 0.30404 ± 0.000810021 (W 0.0020261) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.367168 ± 0.00156322 (W 0.00123428) | 0.677728 ± 0.00797031 (W 0.00396104) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00223 ± 0.00011547 (W 2.16795e-05) | 0.00268 ± 5.2915e-05 (W 1.24579e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00187 ± 0.0001 (W 2.64575e-05) | 0.00171 ± 1.1547e-05 (W 4.63681e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.009249 ± 0.000603636 (W 2.20295e-05) | 0.01931 ± 0.000270777 (W 1.50765e-05) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00673 ± 0.000520481 (W 4.1039e-05) | 0.00682 ± 2.28108e-05 (W 4.28626e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.016919 ± 0.000545802 (W 5.06389e-05) | 0.030459 ± 0.0377231 (W 0.0280781) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013399 ± 0.000554752 (W 5.85944e-05) | 0.016929 ± 0.000185086 (W 0.000389736) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029009 ± 0.000964642 (W 0.000133534) | 0.120516 ± 0.0625892 (W 0.0349111) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024329 ± 0.00122001 (W 0.000168354) | 0.031649 ± 0.00126308 (W 0.000656964) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.090487 ± 0.00321876 (W 0.00123156) | 0.329598 ± 0.033956 (W 0.0521129) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.104987 ± 0.00281995 (W 0.00206465) | 0.174585 ± 0.00373601 (W 0.00219375) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.374898 ± 0.00616837 (W 0.000960952) | 0.86912 ± 0.0470674 (W 0.049643) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.398718 ± 0.00675557 (W 0.00220234) | 0.737663 ± 0.0658484 (W 0.027922) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00054 ± 5.7735e-06 (W 1.67332e-05) | 0.00046 ± 0 (W 1.78885e-05) | 0.00058 ± 5.7735e-06 (W 2.34521e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.0011 ± 1.52753e-05 (W 2.12132e-05) | 0.00098 ± 5.7735e-06 (W 2.23607e-05) | 0.00108 ± 1.1547e-05 (W 2.60768e-05) | 🔴 colmat 1.12× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0018 ± 3.51188e-05 (W 1.64317e-05) | 0.00165 ± 0 (W 2.6612e-05) | 0.00161 ± 5.7735e-06 (W 1.64317e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.002499 ± 4.03361e-05 (W 3.12122e-05) | 0.00229 ± 1.52753e-05 (W 2.47225e-05) | 0.002189 ± 5.50757e-06 (W 2.07364e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00636 ± 4.04145e-05 (W 3.50742e-05) | 0.005869 ± 4.74377e-05 (W 2.86217e-05) | 0.00469 ± 1e-05 (W 1.8061e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01476 ± 0.000666431 (W 8.13099e-05) | 0.01369 ± 0.000188566 (W 0.000139303) | 0.01209 ± 9.71253e-05 (W 6.89725e-05) | · | 🔴 colmat 1.22× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00491 ± 2.64575e-05 (W 2.78783e-05) | 0.00555 ± 2.3094e-05 (W 3.90922e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00659 ± 4.20357e-05 (W 3.65814e-05) | 0.00544 ± 8.73689e-05 (W 0.000104183) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01293 ± 5.7735e-06 (W 1.62573e-05) | 0.023629 ± 0.00030697 (W 0.000144994) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018479 ± 6.89952e-05 (W 8.86301e-05) | 0.017329 ± 2.64575e-05 (W 7.29404e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.030079 ± 0.000355106 (W 0.000492666) | 0.055878 ± 0.000707413 (W 0.000848421) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037759 ± 0.000155027 (W 0.000227106) | 0.037179 ± 4.20357e-05 (W 0.000213694) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045959 ± 0.000295145 (W 0.000653349) | 0.109287 ± 0.00118908 (W 0.000865901) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.061799 ± 0.000471392 (W 0.00040991) | 0.074267 ± 0.00114638 (W 0.00131302) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.178254 ± 0.00119484 (W 0.00103937) | 0.683768 ± 0.016354 (W 0.0104645) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212612 ± 0.000779004 (W 0.00104122) | 0.359687 ± 0.0009623 (W 0.00410457) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.678808 ± 0.00182695 (W 0.00268857) | 4.18168 ± 0.0392473 (W 0.0807711) | - | 🔵 colmat 6.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.858173 ± 0.00215695 (W 0.00420917) | 1.86325 ± 0.0313533 (W 0.030256) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01291 ± 0.000145717 (W 8.86358e-05) | 0.025869 ± 0.000191398 (W 0.000292483) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.023699 ± 0.000205687 (W 0.000112469) | 0.130725 ± 0.000863153 (W 0.00105877) | - | 🔵 colmat 5.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.053228 ± 0.00027335 (W 0.00023984) | 0.266802 ± 0.00243734 (W 0.00225577) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.092887 ± 0.00139861 (W 0.000422788) | 0.429896 ± 0.00764974 (W 0.00260785) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.370379 ± 0.0011505 (W 0.0015382) | 1.53261 ± 0.0197834 (W 0.0136672) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.36116 ± 0.00431795 (W 0.00282558) | 7.53633 ± 0.0880094 (W 0.0274196) | - | 🔵 colmat 5.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.286141 ± 0.00117598 (W 0.00194367) | 1.43107 ± 0.0146115 (W 0.0258311) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.7942 ± 0.0353709 (W 0.0155808) | 33.3133 ± 0.0185665 (W 0.107505) | - | 🔵 colmat 8.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.01071 ± 0.360635 (W 0.00879967) | 4.49396 ± 0.151087 (W 0.0232677) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.376488 ± 0.00207423 (W 0.00222411) | 0.426207 ± 0.00145381 (W 0.00221677) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01981 ± 0.000152513 (W 8.21657e-05) | 0.032299 ± 0.000185023 (W 0.00024162) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01427 ± 0.000232638 (W 0.000179879) | 0.028009 ± 0.00015695 (W 0.000452237) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.045348 ± 0.000260052 (W 0.000206519) | 0.156315 ± 0.0010362 (W 0.00148093) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.046739 ± 0.000182812 (W 0.000153637) | 0.117996 ± 0.000652406 (W 0.00193198) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.096667 ± 0.000360583 (W 0.000358092) | 0.32259 ± 0.00290189 (W 0.00177185) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.099617 ± 0.000357258 (W 0.000478466) | 0.233983 ± 0.00255119 (W 0.0014406) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.166575 ± 0.000860209 (W 0.00132745) | 0.503474 ± 0.00274181 (W 0.00257613) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.185434 ± 0.000336452 (W 0.00229145) | 0.363899 ± 0.00254415 (W 0.00260659) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.498934 ± 0.00168651 (W 0.00237519) | 1.66328 ± 0.00959767 (W 0.0092801) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.669419 ± 0.00181885 (W 0.00200785) | 1.10052 ± 0.0238843 (W 0.00350553) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 2.10614 ± 0.0050183 (W 0.00426541) | 8.33706 ± 0.0271675 (W 0.043933) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.77326 ± 0.0101121 (W 0.00407627) | 4.20861 ± 0.188868 (W 0.017704) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.380698 ± 0.00610049 (W 0.0110593) | 1.51815 ± 0.0219976 (W 0.0263805) | - | 🔵 colmat 3.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.455476 ± 0.00321717 (W 0.00202701) | 0.61144 ± 0.0120352 (W 0.0135194) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 7.12071 ± 0.0212978 (W 0.0162974) | 35.4237 ± 0.352299 (W 0.117808) | - | 🔵 colmat 4.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 8.598 ± 0.0197479 (W 0.0181864) | 12.7642 ± 1.24449 (W 0.034433) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.14329 ± 0.0450273 (W 0.0122903) | 4.67764 ± 0.133903 (W 0.014315) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.63398 ± 0.113457 (W 0.04758) | 7.7575 ± 0.203051 (W 0.0101742) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.390777 ± 0.00104202 (W 0.00300391) | 0.447426 ± 0.00454182 (W 0.00459164) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.234482 ± 0.00164363 (W 0.00412941) | 0.310661 ± 0.00228461 (W 0.00209748) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032809 ± 0.000320468 (W 6.49615e-05) | 0.074468 ± 0.000365016 (W 8.15064e-05) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032209 ± 0.000378726 (W 0.000117771) | 0.073857 ± 0.000134288 (W 9.6012e-05) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.113737 ± 0.000364317 (W 0.000238567) | 0.267171 ± 0.0009912 (W 0.000884838) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.114257 ± 0.000388236 (W 0.000220007) | 0.267772 ± 0.000739308 (W 0.00109232) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.255782 ± 0.00165321 (W 0.00065843) | 0.591621 ± 0.00191113 (W 0.00113443) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.256412 ± 0.000941701 (W 0.00101754) | 0.590441 ± 0.00196381 (W 0.00122458) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.470465 ± 0.00224562 (W 0.00136232) | 0.95739 ± 0.0057707 (W 0.00365793) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.471235 ± 0.00144438 (W 0.00198244) | 0.95565 ± 0.0017166 (W 0.000836887) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.02723 ± 0.00803151 (W 0.00551028) | 4.35958 ± 0.0060582 (W 0.00918696) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.03071 ± 0.00840734 (W 0.00234746) | 4.36266 ± 0.0279464 (W 0.00605093) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.32445 ± 0.263122 (W 0.015775) | 19.1628 ± 0.43643 (W 0.0293202) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 8.29075 ± 0.0152925 (W 0.0109587) | 19.3604 ± 0.118641 (W 0.0538945) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.447575 ± 0.00148782 (W 0.00258296) | 0.823874 ± 0.00254336 (W 0.0045953) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.449006 ± 0.000728446 (W 0.00250652) | 0.824964 ± 0.0206893 (W 0.00556414) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.58324 ± 0.0355441 (W 0.00921907) | 13.4238 ± 0.0402828 (W 0.0285279) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.60408 ± 0.302355 (W 0.0242972) | 13.3948 ± 0.0772402 (W 0.0203865) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.5025 ± 0.155674 (W 0.0161255) | 11.249 ± 0.0138102 (W 0.0207639) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.50096 ± 0.112258 (W 0.00523292) | 11.2246 ± 0.0805393 (W 0.0249772) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.418467 ± 0.00232981 (W 0.00135854) | 0.803085 ± 0.0155888 (W 0.00284479) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.419007 ± 0.0133256 (W 0.00193991) | 0.802605 ± 0.0193718 (W 0.00364761) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.082777 ± 0.000625348 (W 0.000199853) | 0.091077 ± 0.000413655 (W 0.00102217) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.082498 ± 0.000208087 (W 0.000367738) | 0.091807 ± 0.000155307 (W 0.000140535) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.241182 ± 0.00035609 (W 0.000831783) | 0.362569 ± 0.00444408 (W 0.000953235) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.248622 ± 0.00797436 (W 0.00158205) | 0.361428 ± 0.000863435 (W 0.00134096) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 0.461615 ± 0.00185742 (W 0.00181198) | 1.01299 ± 0.0011185 (W 0.00134175) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.462365 ± 0.00113697 (W 0.0017201) | 1.01268 ± 0.0027975 (W 0.00158596) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.793205 ± 0.00180386 (W 0.00256817) | 1.19007 ± 0.00189928 (W 0.00416022) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.796775 ± 0.00122214 (W 0.00253416) | 1.1927 ± 0.00226142 (W 0.00393697) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.87611 ± 0.00576418 (W 0.0114432) | 5.35878 ± 0.0285164 (W 0.0275355) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.88124 ± 0.00569848 (W 0.00444169) | 5.41816 ± 0.0137419 (W 0.0230273) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.6967 ± 0.101321 (W 0.0114333) | 22.7403 ± 0.0861595 (W 0.023333) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.7171 ± 0.212027 (W 0.0158692) | 22.889 ± 0.0860156 (W 0.0632298) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.603541 ± 0.00135956 (W 0.00469378) | 0.973549 ± 0.0083416 (W 0.00289996) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.609081 ± 0.0018621 (W 0.00391511) | 0.988359 ± 0.00559045 (W 0.00267462) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 11.1219 ± 0.03739 (W 0.0491734) | 16.3623 ± 0.0549025 (W 0.0286754) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 11.2382 ± 0.0724589 (W 0.0518025) | 16.3964 ± 0.0465296 (W 0.0219457) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.07558 ± 0.0249835 (W 0.0130114) | 14.5526 ± 0.119096 (W 0.0322881) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.22148 ± 0.00532091 (W 0.00994781) | 14.593 ± 0.10485 (W 0.026411) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.572781 ± 0.00101651 (W 0.00140195) | 0.979489 ± 0.00209363 (W 0.00416163) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.577602 ± 0.00355268 (W 0.00164314) | 0.978719 ± 0.00513179 (W 0.00364989) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037679 ± 0.000104403 (W 0.000155358) | 0.057688 ± 0.000246644 (W 0.000180494) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.038259 ± 0.000630899 (W 0.000188396) | 0.058328 ± 0.000136504 (W 7.60263e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102307 ± 0.000361985 (W 0.000334809) | 0.216953 ± 0.00089838 (W 0.00140177) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103096 ± 0.000481224 (W 0.000430804) | 0.217973 ± 0.000164621 (W 0.00113856) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.216124 ± 0.000630635 (W 0.00174856) | 0.497354 ± 0.00137311 (W 0.00170007) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.223483 ± 0.00202901 (W 0.00258699) | 0.496785 ± 0.00124675 (W 0.00144496) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.351159 ± 0.00216166 (W 0.0015979) | 0.96038 ± 0.00250125 (W 0.00190393) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.352839 ± 0.00155164 (W 0.00102428) | 0.960939 ± 0.00157011 (W 0.00240679) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.16944 ± 0.00910499 (W 0.00396527) | 2.66051 ± 0.00687877 (W 0.0143488) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.16211 ± 0.0052591 (W 0.00257529) | 2.66414 ± 0.00934131 (W 0.0149583) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.48743 ± 0.0151758 (W 0.00959102) | 9.25532 ± 0.0659423 (W 0.03508) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.48954 ± 0.0241195 (W 0.00773907) | 9.2638 ± 0.0217008 (W 0.00833374) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00414 ± 0.00025697 (W 0.000129171) | 0.003999 ± 3.19427e-05 (W 4.60435e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00417 ± 6.50641e-05 (W 0.000119038) | 0.004009 ± 3.23574e-05 (W 6.1887e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.010419 ± 0.000245643 (W 0.00071691) | 0.009839 ± 0.000434799 (W 0.000340192) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01022 ± 0.00025393 (W 0.000587733) | 0.01007 ± 6.75056e-05 (W 0.000306265) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.019979 ± 0.000211975 (W 0.000358648) | 0.01912 ± 0.00033553 (W 0.000422513) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02112 ± 0.000350552 (W 0.000510554) | 0.019069 ± 1.0504e-05 (W 0.00041119) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.030669 ± 0.00025482 (W 0.000426931) | 0.028209 ± 0.000260832 (W 0.000496085) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030649 ± 2.08167e-05 (W 0.000296344) | 0.029289 ± 0.000141892 (W 0.000170382) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.135016 ± 0.000418542 (W 0.00124875) | 0.135205 ± 0.000434316 (W 0.00144941) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.136766 ± 0.000209841 (W 0.000774348) | 0.135226 ± 0.000848587 (W 0.00170398) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.855623 ± 0.0021387 (W 0.00167047) | 0.839244 ± 0.00267007 (W 0.00335857) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.853563 ± 0.00021 (W 0.00224339) | 0.839774 ± 0.001675 (W 0.00364087) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.047959 ± 0.000335012 (W 0.0010814) | 0.044108 ± 0.00016241 (W 0.000407001) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.048688 ± 0.000558495 (W 0.00171136) | 0.043689 ± 0.000171931 (W 0.000409544) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.71304 ± 0.0756047 (W 0.00544014) | 1.68738 ± 0.00703959 (W 0.00480162) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.71454 ± 0.0866378 (W 0.0036773) | 1.6973 ± 0.0048587 (W 0.00529435) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00331 ± 7.23418e-05 (W 3.937e-05) | 0.00366 ± 0.000119304 (W 2.28035e-05) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.63 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00426 ± 5.61278e-05 (W 4.31648e-05) | 0.00447 ± 3.05505e-05 (W 4.94793e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01162 ± 8.09135e-05 (W 0.000150211) | 0.013909 ± 3.05014e-05 (W 0.000194857) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01324 ± 0.000174872 (W 9.67073e-05) | 0.016049 ± 5.70117e-05 (W 0.000216546) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.023819 ± 0.000110817 (W 0.000367075) | 0.034039 ± 0.000106927 (W 0.000866335) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.02661 ± 0.000145775 (W 0.000182385) | 0.036788 ± 0.00028599 (W 0.000522107) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.039598 ± 0.000110546 (W 0.000418198) | 0.065478 ± 0.000576704 (W 0.00100004) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.044259 ± 0.000190867 (W 0.000437912) | 0.070488 ± 0.000167413 (W 0.00108781) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.129166 ± 0.00139159 (W 0.000700723) | 0.28393 ± 0.00113618 (W 0.00707858) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222822 ± 0.00110019 (W 0.00154463) | 0.305029 ± 0.00260493 (W 0.00368437) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.543281 ± 0.00278393 (W 0.00417989) | 1.19331 ± 0.00679621 (W 0.0406186) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.943251 ± 0.00487414 (W 0.00350856) | 1.24732 ± 0.0144496 (W 0.027632) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086447 ± 0.00106058 (W 0.000930247) | 0.154935 ± 0.000841971 (W 0.00151519) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.095217 ± 0.000544426 (W 0.000928062) | 0.161764 ± 0.000175519 (W 0.000867376) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.38615 ± 0.00114591 (W 0.00248258) | 2.5097 ± 0.00203 (W 0.00629809) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53733 ± 0.00345101 (W 0.00628652) | 2.6404 ± 0.0151433 (W 0.012145) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02343 ± 0.00210867 (W 0.0033602) | 1.48432 ± 0.0782964 (W 0.0916588) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13444 ± 0.0100661 (W 0.00299161) | 1.70028 ± 0.0959133 (W 0.104009) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050459 ± 0.000253246 (W 0.00026487) | 0.074988 ± 0.00861412 (W 0.00798471) | - | 🔵 colmat 1.49× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057748 ± 0.000115327 (W 0.000854346) | 0.083037 ± 0.00761607 (W 0.00691618) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00643 ± 8.56174e-05 (W 5.40944e-05) | 0.00565 ± 2.64575e-05 (W 2.94958e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00739 ± 5.31068e-05 (W 5.22991e-05) | 0.006429 ± 5.08626e-05 (W 6.02345e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.02482 ± 0.000287536 (W 4.27224e-05) | 0.02326 ± 0.000930439 (W 3.90794e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.026179 ± 0.000141599 (W 0.000169208) | 0.024689 ± 0.000358637 (W 5.78731e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.061388 ± 0.000430155 (W 0.000480989) | 0.057318 ± 0.0001205 (W 9.07425e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.062758 ± 0.00063264 (W 0.000888454) | 0.059538 ± 5.23482e-05 (W 0.000742327) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.137786 ± 0.00168532 (W 0.000626447) | 0.128066 ± 0.00023516 (W 0.000806461) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.139196 ± 0.000811392 (W 0.000551985) | 0.129326 ± 0.000955981 (W 0.0008747) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.535964 ± 0.00462722 (W 0.0018508) | 0.817704 ± 0.00377759 (W 0.00535194) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.609841 ± 0.00889816 (W 0.0019161) | 0.771026 ± 0.00550562 (W 0.00857816) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 2.21632 ± 0.00378556 (W 0.00759396) | 5.80955 ± 0.02378 (W 0.0105155) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.40785 ± 0.0912091 (W 0.0133024) | 5.67167 ± 0.0290894 (W 0.0109502) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.207963 ± 0.00118595 (W 0.00121422) | 0.3186 ± 0.0021644 (W 0.00190722) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.209504 ± 0.00253661 (W 0.00107564) | 0.30257 ± 0.00877986 (W 0.00143774) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 4.94509 ± 0.0368516 (W 0.00614909) | 6.19034 ± 0.00412339 (W 0.00718482) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 4.63702 ± 0.0227034 (W 0.00330729) | 5.928 ± 0.0891317 (W 0.00546099) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 6.78403 ± 0.748261 (W 0.00885624) | 11.9639 ± 0.0584747 (W 0.0194413) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.9158 ± 0.059353 (W 0.00806689) | 11.4998 ± 0.01836 (W 0.0761562) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.308501 ± 0.00109162 (W 0.0012752) | 0.547683 ± 0.00817137 (W 0.00324704) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30189 ± 0.00149866 (W 0.0014971) | 0.537703 ± 0.010891 (W 0.0082477) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 0.000185562 (W 1.41421e-05) | 0.00134 ± 1.1547e-05 (W 2.19135e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00181 ± 9.07377e-05 (W 2.68328e-05) | 0.00165 ± 1.1547e-05 (W 3.08221e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.005619 ± 0.000525763 (W 1.52381e-05) | 0.00573 ± 5.68624e-05 (W 1.52709e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00682 ± 0.000513362 (W 5.18093e-05) | 0.00693 ± 0.000161967 (W 5.0707e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0121 ± 0.000532666 (W 3.24238e-05) | 0.014429 ± 7.80833e-05 (W 0.00023547) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01451 ± 0.000540851 (W 5.54734e-05) | 0.016199 ± 0.0002498 (W 0.000285596) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019969 ± 0.00076482 (W 0.0001332) | 0.027449 ± 0.000329292 (W 0.000853288) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.024749 ± 0.00128508 (W 0.000149336) | 0.030929 ± 0.000325628 (W 0.00181738) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.068277 ± 0.000446449 (W 0.000903504) | 0.131035 ± 0.00483376 (W 0.00296985) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.085047 ± 0.000273191 (W 0.000853212) | 0.149124 ± 0.00341542 (W 0.0050205) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.228133 ± 0.00223828 (W 0.00138235) | 0.399058 ± 0.0188593 (W 0.0178992) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.295241 ± 0.00320515 (W 0.00139228) | 0.447634 ± 0.0138039 (W 0.0276355) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00057 ± 1.52753e-05 (W 2.38747e-05) | 0.00051 ± 5.7735e-06 (W 1.22474e-05) | 0.0005 ± 0 (W 1.747e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00125 ± 1.52753e-05 (W 2.28035e-05) | 0.00113 ± 1.1547e-05 (W 1.74986e-05) | 0.00091 ± 1.73205e-05 (W 2.24767e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00192 ± 1.09697e-05 (W 2.96648e-05) | 0.00178 ± 1.1547e-05 (W 1.78885e-05) | 0.00134 ± 5.7735e-06 (W 2.50998e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.43× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00296 ± 2.3388e-05 (W 2.70777e-05) | 0.00279 ± 1e-05 (W 2.30217e-05) | 0.00185 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.06× slower than `faer` | 🔴 colmat 1.60× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00739 ± 4.0129e-05 (W 6.205e-05) | 0.00715 ± 4e-05 (W 3.25161e-05) | 0.00395 ± 2.04206e-05 (W 2.1822e-05) | · | 🔴 colmat 1.87× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01696 ± 0.0001095 (W 8.86076e-05) | 0.017729 ± 0.000268955 (W 0.000242065) | 0.01094 ± 0.000217141 (W 8.68119e-05) | · | 🔴 colmat 1.55× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00415 ± 3.05505e-05 (W 3.33946e-05) | 0.00401 ± 3.60555e-05 (W 2.78244e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00519 ± 2.08167e-05 (W 5.8234e-05) | 0.00497 ± 6.80686e-05 (W 6.86017e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01225 ± 0.000151438 (W 5.55005e-05) | 0.01445 ± 0.000114762 (W 0.000318356) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01379 ± 3.4641e-05 (W 8.14082e-05) | 0.016509 ± 0.000190351 (W 0.000451543) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025209 ± 0.000223681 (W 0.000142653) | 0.032329 ± 0.000135277 (W 0.000265951) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027759 ± 0.000191398 (W 0.000241106) | 0.035429 ± 0.000270247 (W 0.000328438) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041208 ± 0.000180306 (W 0.000199485) | 0.062618 ± 0.000350048 (W 0.0017011) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.045538 ± 0.000584406 (W 0.000418011) | 0.068268 ± 0.00118627 (W 0.000949369) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.130206 ± 0.000561456 (W 0.00110285) | 0.266202 ± 0.00385 (W 0.00501948) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.223822 ± 0.000623458 (W 0.0014311) | 0.295311 ± 0.00515775 (W 0.00511154) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.517854 ± 0.00071457 (W 0.00276288) | 1.11823 ± 0.02004 (W 0.0467675) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.924771 ± 0.00399633 (W 0.00231166) | 1.20112 ± 0.0234953 (W 0.0408248) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00579 ± 0.00010504 (W 5.84397e-05) | 0.020119 ± 0.00019 (W 0.000167354) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01872 ± 0.000254893 (W 5.36125e-05) | 0.092257 ± 0.000358376 (W 0.00170821) | - | 🔵 colmat 4.93× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042659 ± 0.000521374 (W 0.000308897) | 0.180315 ± 0.000790108 (W 0.00168112) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.080188 ± 0.00049933 (W 0.000339593) | 0.262342 ± 0.00195582 (W 0.0017101) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.321059 ± 0.000957265 (W 0.0011452) | 0.759406 ± 0.00910454 (W 0.00168597) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.19484 ± 0.00577733 (W 0.00279644) | 2.16006 ± 0.0115863 (W 0.0024444) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.233963 ± 0.00115778 (W 0.000906166) | 0.485745 ± 0.00264327 (W 0.00249422) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.30511 ± 0.022127 (W 0.00479423) | 6.59267 ± 0.0534045 (W 0.0102646) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.02415 ± 0.00931226 (W 0.00462401) | 2.20222 ± 0.00293634 (W 0.00616158) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.103167 ± 0.000889119 (W 0.00023239) | 0.134886 ± 0.00142756 (W 0.0012111) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01111 ± 0.000145258 (W 6.79286e-05) | 0.026219 ± 0.000566068 (W 0.00023308) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.012609 ± 2.36714e-05 (W 0.000118938) | 0.027559 ± 0.000415761 (W 0.000250717) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.039339 ± 0.000271539 (W 0.000114181) | 0.111557 ± 0.00133608 (W 0.00107683) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.042578 ± 0.000409964 (W 0.000201763) | 0.115216 ± 0.00124623 (W 0.00123353) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.084438 ± 0.00033756 (W 0.00033698) | 0.222393 ± 0.00105532 (W 0.00126806) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.089887 ± 0.00024255 (W 0.000352036) | 0.227833 ± 0.00179128 (W 0.0026594) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.143055 ± 6.67108e-05 (W 0.00048651) | 0.328399 ± 0.00399204 (W 0.00135676) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.167625 ± 0.00049689 (W 0.00138189) | 0.350299 ± 0.00514003 (W 0.00335919) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.449186 ± 0.00100294 (W 0.0014892) | 0.882722 ± 0.00249264 (W 0.00375127) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.600441 ± 0.00155502 (W 0.0020895) | 1.03055 ± 0.0254613 (W 0.00509932) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.84963 ± 0.00222151 (W 0.00442456) | 2.79762 ± 0.0119188 (W 0.00586414) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.48707 ± 0.00586582 (W 0.00730472) | 3.44484 ± 0.0180906 (W 0.0087856) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.296261 ± 0.000852527 (W 0.00104764) | 0.539925 ± 0.0062316 (W 0.0022741) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.386598 ± 0.000689768 (W 0.00165294) | 0.563902 ± 0.00861366 (W 0.013635) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 5.94505 ± 0.067214 (W 0.0103114) | 8.64422 ± 0.102787 (W 0.0181912) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.44298 ± 0.00576167 (W 0.0102676) | 9.16888 ± 0.716464 (W 0.0140065) | - | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.16131 ± 0.0100195 (W 0.0134223) | 2.33471 ± 0.0535115 (W 0.00594139) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 2.30732 ± 0.039267 (W 0.00705629) | 2.53702 ± 0.00587095 (W 0.0111753) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.115247 ± 0.000643141 (W 0.0010782) | 0.151105 ± 0.000862819 (W 0.00105704) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.166434 ± 0.00235446 (W 0.00391197) | 0.163134 ± 0.00061095 (W 0.0010605) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033539 ± 9.60902e-05 (W 9.20326e-05) | 0.073908 ± 0.000275136 (W 9.65619e-05) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032919 ± 8.7178e-05 (W 0.000139893) | 0.072938 ± 0.000112694 (W 0.000116903) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.116286 ± 2.91605e-05 (W 0.000286153) | 0.267552 ± 0.000245988 (W 0.00117896) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116827 ± 0.000658741 (W 0.00078649) | 0.268452 ± 0.000947518 (W 0.000919814) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.259122 ± 0.000150997 (W 0.00139956) | 0.577602 ± 0.000977343 (W 0.00131938) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.259612 ± 0.00148514 (W 0.000664985) | 0.578342 ± 0.00191949 (W 0.0011351) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.468986 ± 0.00220969 (W 0.00173929) | 0.93611 ± 0.00274406 (W 0.0017264) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.469965 ± 0.000709389 (W 0.00117814) | 0.93508 ± 0.00181 (W 0.00361406) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 1.96098 ± 0.0037154 (W 0.00356502) | 4.25006 ± 0.00137829 (W 0.00855156) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 1.96676 ± 0.0158246 (W 0.00649786) | 4.25551 ± 0.0405553 (W 0.00724665) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 7.70883 ± 0.0169537 (W 0.011978) | 18.1735 ± 0.059937 (W 0.0195356) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 7.70696 ± 0.00218102 (W 0.0133735) | 18.3343 ± 0.0783453 (W 0.0274297) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.419137 ± 0.000499032 (W 0.00231468) | 0.796685 ± 0.00156129 (W 0.00351878) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.418917 ± 0.00109546 (W 0.00112787) | 0.795246 ± 0.00289642 (W 0.0040755) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 6.43857 ± 0.0210837 (W 0.00553155) | 11.2305 ± 0.0750729 (W 0.00841508) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.4275 ± 0.0103223 (W 0.00705979) | 11.2629 ± 0.072031 (W 0.010558) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.47192 ± 0.0193017 (W 0.0138726) | 13.5003 ± 0.0943925 (W 0.0169517) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.48171 ± 0.028963 (W 0.00637876) | 13.4909 ± 0.179611 (W 0.0260585) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.450016 ± 0.00226677 (W 0.00653487) | 0.830544 ± 0.00322189 (W 0.00340584) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.449656 ± 0.00186663 (W 0.00967107) | 0.837514 ± 0.0131438 (W 0.00348503) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085057 ± 0.000771302 (W 0.000273242) | 0.097077 ± 0.000889288 (W 0.000794814) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.085328 ± 0.000871929 (W 0.000282204) | 0.097797 ± 0.00042548 (W 0.000701542) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.239653 ± 0.00180617 (W 0.00134292) | 0.363418 ± 0.00144523 (W 0.000562442) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.246572 ± 0.0027301 (W 0.00346629) | 0.362888 ± 0.000726698 (W 0.000871612) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.465565 ± 0.00231314 (W 0.00170786) | 1.01222 ± 0.00335047 (W 0.00125879) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.468115 ± 0.00146474 (W 0.00145912) | 1.01298 ± 0.00225559 (W 0.0011236) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.792135 ± 0.00198683 (W 0.00142651) | 1.1999 ± 0.00222547 (W 0.00487293) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.791755 ± 0.00358904 (W 0.00182913) | 1.19983 ± 0.0023807 (W 0.00437125) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.8146 ± 0.00826597 (W 0.00572835) | 5.32358 ± 0.0110831 (W 0.0291467) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.82637 ± 0.00401152 (W 0.00563683) | 5.43458 ± 0.0779223 (W 0.0202772) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.0174 ± 0.0200123 (W 0.0136499) | 22.1349 ± 0.0750697 (W 0.0194243) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.044 ± 0.0118398 (W 0.0131122) | 22.2099 ± 0.0424588 (W 0.0584592) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.581122 ± 0.00323471 (W 0.00204613) | 0.983269 ± 0.0124213 (W 0.00266062) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.582442 ± 0.00650827 (W 0.00165855) | 0.986238 ± 0.00777697 (W 0.00401298) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.07838 ± 0.0848471 (W 0.0107509) | 14.6201 ± 0.128841 (W 0.0311747) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.2707 ± 0.0117586 (W 0.0181545) | 14.8092 ± 0.186735 (W 0.0347168) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 11.1183 ± 0.0461026 (W 0.0185363) | 16.3033 ± 0.428624 (W 0.0739689) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 11.3337 ± 0.0365957 (W 0.0315533) | 16.4042 ± 0.171652 (W 0.0232131) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.604281 ± 0.000325781 (W 0.00193599) | 0.97089 ± 0.000886595 (W 0.00276945) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.607451 ± 0.000786384 (W 0.00322409) | 0.980559 ± 0.00128255 (W 0.026995) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.037759 ± 0.000380044 (W 0.000141634) | 0.057968 ± 0.000275923 (W 0.000121314) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.037789 ± 0.000283784 (W 0.00115904) | 0.058309 ± 0.000146323 (W 0.000677621) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.102816 ± 0.000176381 (W 0.000335743) | 0.217593 ± 0.000422966 (W 0.00102368) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.103607 ± 0.000406744 (W 0.000621728) | 0.218153 ± 0.000725052 (W 0.0010278) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.214033 ± 0.00129863 (W 0.000914345) | 0.495024 ± 0.00103882 (W 0.00218442) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.223743 ± 0.0012438 (W 0.00262629) | 0.499424 ± 0.0039979 (W 0.00306457) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.347549 ± 0.0025243 (W 0.00162577) | 0.96236 ± 0.00285955 (W 0.00118457) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.352349 ± 0.0018447 (W 0.00155355) | 0.96287 ± 0.00312735 (W 0.00359944) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.13581 ± 0.0068787 (W 0.00192107) | 2.64831 ± 0.0112934 (W 0.01509) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.14272 ± 0.00412058 (W 0.00253019) | 2.66543 ± 0.0110041 (W 0.0132281) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.36939 ± 0.0241563 (W 0.0121639) | 9.05821 ± 0.00964391 (W 0.0143606) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.37623 ± 0.0179334 (W 0.0187552) | 9.07108 ± 0.00715661 (W 0.014857) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00406 ± 5.56776e-05 (W 6.23073e-05) | 0.00439 ± 7.81025e-05 (W 5.54184e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00417 ± 7.20208e-05 (W 9.81743e-05) | 0.00447 ± 4.2194e-05 (W 5.76559e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.008689 ± 9.07377e-05 (W 0.000106922) | 0.00824 ± 3.00056e-05 (W 0.000154652) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00911 ± 4.68722e-05 (W 0.000284041) | 0.00855 ± 3.56417e-05 (W 0.000204422) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.01813 ± 0.00017657 (W 0.000255809) | 0.017379 ± 8.0829e-05 (W 0.000193177) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.018479 ± 0.000115803 (W 0.000246031) | 0.017349 ± 0.000168573 (W 0.000128364) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.031079 ± 0.000465439 (W 0.000273002) | 0.029779 ± 0.000320364 (W 0.000221743) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.030789 ± 0.000409512 (W 0.000263154) | 0.03004 ± 0.000284887 (W 0.000506374) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.141656 ± 0.000502534 (W 0.00105308) | 0.141785 ± 0.00276749 (W 0.00123045) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.141605 ± 0.00046521 (W 0.0009211) | 0.139726 ± 0.00130026 (W 0.000794241) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.870222 ± 0.00228502 (W 0.00140507) | 0.849863 ± 0.00108744 (W 0.00283752) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.869142 ± 0.00223411 (W 0.00246804) | 0.853203 ± 0.00436204 (W 0.0024953) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.053329 ± 0.000615053 (W 0.000567484) | 0.050688 ± 0.00028332 (W 0.00139965) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.053548 ± 0.000177858 (W 0.000557442) | 0.050339 ± 0.000616036 (W 0.000806625) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.73687 ± 0.00482546 (W 0.00409817) | 2.05634 ± 0.0925593 (W 0.0068838) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.75528 ± 0.0323355 (W 0.00594413) | 1.94048 ± 0.0155923 (W 0.00994837) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007309 ± 0.000106663 (W 0.000127131) | 0.006549 ± 0.000120583 (W 3.57519e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00856 ± 9.0185e-05 (W 6.0616e-05) | 0.00634 ± 6.40859e-05 (W 7.55857e-05) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029689 ± 0.000187705 (W 0.000355538) | 0.030549 ± 0.000228108 (W 0.000364897) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029159 ± 0.000118462 (W 0.000184305) | 0.02556 ± 0.000161742 (W 0.000649772) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.060908 ± 0.00096241 (W 0.000901959) | 0.073308 ± 0.000352184 (W 0.000677527) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.068698 ± 0.000350286 (W 0.00131505) | 0.060648 ± 0.000812055 (W 0.0018641) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.103336 ± 0.00159184 (W 0.00149573) | 0.200664 ± 0.00203812 (W 0.00247243) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.101556 ± 0.000185032 (W 0.000770294) | 0.121906 ± 0.00050362 (W 0.00157881) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.359438 ± 0.00144684 (W 0.00133944) | 1.5727 ± 0.0052708 (W 0.0108809) | - | 🔵 colmat 4.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.560393 ± 0.00517 (W 0.00249347) | 0.562472 ± 0.00588492 (W 0.00862312) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.55796 ± 0.00234034 (W 0.00436783) | 10.0102 ± 0.173494 (W 0.29391) | - | 🔵 colmat 6.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.48748 ± 0.0173126 (W 0.00874134) | 3.99584 ± 0.0103408 (W 0.0425931) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.30757 ± 0.001205 (W 0.00209568) | 0.613581 ± 0.00280416 (W 0.0046392) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.32254 ± 0.00173066 (W 0.00141364) | 0.30993 ± 0.000673385 (W 0.00486909) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.20402 ± 0.00699597 (W 0.00699211) | 21.8036 ± 0.0639053 (W 0.05179) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.41758 ± 0.083043 (W 0.120915) | 8.93526 ± 0.0871968 (W 0.0278615) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.87629 ± 0.183491 (W 0.00867693) | 36.3957 ± 3.94643 (W 7.93933) | - | 🔵 colmat 12.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.60727 ± 0.0700177 (W 0.0218752) | 10.3054 ± 1.88802 (W 0.695778) | - | 🔵 colmat 1.84× faster than `faer` (marginal: spread 0.78 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.118246 ± 0.00155331 (W 0.00112525) | 1.23093 ± 0.0333176 (W 0.252531) | - | 🔵 colmat 10.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.182385 ± 0.000279887 (W 0.00040833) | 0.291061 ± 0.0201668 (W 0.0133529) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00815 ± 5.61278e-05 (W 2.71901e-05) | 0.007079 ± 6.95006e-05 (W 4.15837e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.010729 ± 7.64875e-05 (W 5.70377e-05) | 0.00828 ± 6.56531e-05 (W 4.72578e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.037349 ± 7.0946e-05 (W 9.81234e-05) | 0.035069 ± 0.0001 (W 8.5371e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045128 ± 0.000442595 (W 7.66636e-05) | 0.038079 ± 0.000117898 (W 8.10568e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.114836 ± 0.00165083 (W 0.000673158) | 0.101416 ± 0.000372138 (W 0.000714138) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.137125 ± 0.00159126 (W 0.00141496) | 0.108776 ± 0.000453909 (W 0.00157136) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.205643 ± 0.0101874 (W 0.00136063) | 0.234192 ± 0.000274913 (W 0.00136402) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.234473 ± 0.000788416 (W 0.00112201) | 0.253092 ± 0.000617981 (W 0.00241308) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.840023 ± 0.00209421 (W 0.00290579) | 2.25774 ± 0.00342866 (W 0.00679142) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.04946 ± 0.00736182 (W 0.00277632) | 2.17851 ± 0.00333001 (W 0.00375142) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.95069 ± 0.0171836 (W 0.00745413) | 12.8856 ± 0.081557 (W 0.0493125) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.89266 ± 0.0158751 (W 0.008086) | 13.0838 ± 0.0743535 (W 0.0195749) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.417087 ± 0.000302755 (W 0.00213586) | 0.886202 ± 0.00134376 (W 0.00387449) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.437496 ± 0.00275247 (W 0.0014511) | 0.669859 ± 0.000972682 (W 0.00431749) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.0687 ± 0.0289311 (W 0.00726564) | 32.7956 ± 0.0622419 (W 0.0376982) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.2378 ± 0.0364337 (W 0.0745052) | 17.8039 ± 0.106883 (W 0.0385356) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 9.29909 ± 0.0205613 (W 0.00653729) | 12.5309 ± 3.92293 (W 0.0294571) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 13.3357 ± 0.273608 (W 0.026887) | 32.5492 ± 47.4634 (W 0.208629) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.261012 ± 0.000792187 (W 0.00177797) | 0.573392 ± 0.00194284 (W 0.00111716) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.499235 ± 0.013225 (W 0.00195526) | 0.9496 ± 0.00121791 (W 0.00237512) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008519 ± 5.04017e-05 (W 3.045e-05) | 0.00599 ± 1.73205e-05 (W 2.62145e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00812 ± 1.1547e-05 (W 4.41497e-05) | 0.00807 ± 3.21455e-05 (W 3.32145e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047359 ± 0.000115023 (W 0.000100659) | 0.046258 ± 3e-05 (W 5.60027e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044658 ± 5.25389e-05 (W 0.00013832) | 0.044698 ± 0.000115182 (W 0.000867067) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070948 ± 7.59627e-05 (W 0.000134288) | 0.071998 ± 0.000240624 (W 0.0874797) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068148 ± 0.000185203 (W 0.000273215) | 0.071778 ± 0.000179258 (W 0.000333281) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121596 ± 3.60555e-05 (W 0.000136412) | 0.33285 ± 0.116379 (W 0.140723) | - | 🔵 colmat 2.74× faster than `faer` (marginal: spread 0.96 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.120756 ± 0.000157162 (W 0.0010986) | 0.132946 ± 0.000929102 (W 0.00128222) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.362388 ± 0.000776589 (W 0.00234788) | 0.810974 ± 0.100962 (W 0.172267) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.348909 ± 0.000494402 (W 0.00140998) | 0.430306 ± 0.00431713 (W 0.0103192) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11419 ± 0.00634544 (W 0.00220047) | 2.48759 ± 0.226951 (W 0.1248) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09862 ± 0.00540783 (W 0.00268958) | 2.00589 ± 0.307663 (W 0.0494302) | - | 🔵 colmat 1.83× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00076 ± 0 (W 2e-05) | 0.000639 ± 5.50757e-06 (W 1.33116e-05) | 0.00095 ± 5.7735e-06 (W 2.30217e-05) | 🔴 colmat 1.19× slower than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00171 ± 1.48436e-05 (W 2.4499e-05) | 0.00145 ± 1.52753e-05 (W 2.88097e-05) | 0.00188 ± 1.1547e-05 (W 2.07364e-05) | 🔴 colmat 1.18× slower than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 1e-05 (W 2.97691e-05) | 0.00256 ± 2e-05 (W 1.94936e-05) | 0.00289 ± 1.1547e-05 (W 1.31985e-05) | 🔴 colmat 1.16× slower than `faer` | · | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00421 ± 6.35085e-06 (W 2.07894e-05) | 0.00369 ± 0.000268514 (W 3.03183e-05) | 0.00402 ± 1.1547e-05 (W 1.58114e-05) | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.90 of the difference) | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01058 ± 4.39356e-05 (W 8.91476e-05) | 0.00988 ± 4.16333e-05 (W 2.09332e-05) | 0.009619 ± 1.95021e-05 (W 2.73898e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.025979 ± 0.000115036 (W 8.90404e-05) | 0.02532 ± 0.00045572 (W 0.000178379) | 0.02848 ± 0.000532015 (W 0.000268202) | · | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00781 ± 5.1316e-05 (W 6.28506e-05) | 0.007369 ± 6.5041e-05 (W 4.73413e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009629 ± 6.02522e-05 (W 2.67245e-05) | 0.0074 ± 6.245e-05 (W 3.19092e-05) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.027429 ± 0.000298161 (W 0.000464726) | 0.031659 ± 0.000143643 (W 0.000242012) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030649 ± 3.60555e-05 (W 0.000110136) | 0.02664 ± 5.57704e-05 (W 0.000660626) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053908 ± 0.000721478 (W 0.000716872) | 0.072638 ± 0.00038 (W 0.000485956) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.068618 ± 0.000280416 (W 0.00150889) | 0.060749 ± 0.000257896 (W 0.000304467) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.087147 ± 0.000807857 (W 0.000715556) | 0.162895 ± 0.00146825 (W 0.00228558) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.103177 ± 0.000361829 (W 0.000294517) | 0.121656 ± 0.000956405 (W 0.00123378) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.350278 ± 0.00109884 (W 0.000931392) | 1.1759 ± 0.00790173 (W 0.0213124) | - | 🔵 colmat 3.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.392937 ± 0.00383602 (W 0.00196311) | 0.525573 ± 0.00740496 (W 0.00620581) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.44592 ± 0.00756525 (W 0.00732871) | 6.99789 ± 0.0729329 (W 0.136713) | - | 🔵 colmat 4.84× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.71905 ± 0.00251583 (W 0.00469709) | 3.82437 ± 0.0146725 (W 0.0475194) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.019829 ± 0.000482017 (W 0.000911735) | 0.033159 ± 0.000285715 (W 0.000523162) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.046209 ± 0.00202262 (W 0.000600926) | 0.161155 ± 0.00161661 (W 0.00116331) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.135355 ± 0.000491223 (W 0.000363945) | 0.322609 ± 0.000892659 (W 0.00150048) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.209864 ± 0.000641428 (W 0.00108606) | 0.528104 ± 0.00476474 (W 0.00114824) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.6266 ± 0.00111636 (W 0.00181793) | 2.11154 ± 0.015844 (W 0.0128396) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.71538 ± 0.00285234 (W 0.00226312) | 11.8118 ± 0.0621058 (W 0.0459326) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.484135 ± 0.000399291 (W 0.00209319) | 2.0475 ± 0.0596808 (W 0.0484566) | - | 🔵 colmat 4.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 8.51497 ± 0.0425162 (W 0.0124104) | 47.2398 ± 0.364948 (W 0.220712) | - | 🔵 colmat 5.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 7.91606 ± 3.34611 (W 0.0231817) | 7.83299 ± 0.0178961 (W 0.0169688) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.439906 ± 0.0023617 (W 0.00417321) | 0.450756 ± 0.000584494 (W 0.0045224) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034089 ± 6.97639e-05 (W 0.000163906) | 0.046849 ± 7.13933e-05 (W 0.000345768) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024529 ± 0.000496421 (W 4.62515e-05) | 0.042119 ± 0.000372872 (W 0.000355383) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.080927 ± 0.0008144 (W 0.000189521) | 0.204653 ± 0.000455588 (W 0.00137218) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.080558 ± 0.000691889 (W 0.000994406) | 0.153355 ± 0.00105836 (W 0.0010156) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.194683 ± 0.00156718 (W 0.00157686) | 0.392187 ± 0.00219802 (W 0.0021834) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.221193 ± 0.00114199 (W 0.00198624) | 0.31282 ± 0.0014695 (W 0.00237832) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.324799 ± 0.00182571 (W 0.00166944) | 0.660959 ± 0.00186429 (W 0.00375806) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.381138 ± 0.000747462 (W 0.00152561) | 0.523403 ± 0.00373853 (W 0.00708135) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.96154 ± 0.00558329 (W 0.00132376) | 2.40814 ± 0.00759813 (W 0.0110037) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.29652 ± 0.00636228 (W 0.00455922) | 1.80863 ± 0.0174722 (W 0.00449848) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 5.07222 ± 0.011211 (W 0.00830239) | 14.1377 ± 0.0471186 (W 0.0240784) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 6.10329 ± 0.0253676 (W 0.0125357) | 8.59963 ± 0.252747 (W 0.0157556) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.6399 ± 0.00479202 (W 0.0024897) | 2.19147 ± 0.0367743 (W 0.0344394) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.847323 ± 0.000783862 (W 0.00248889) | 1.18745 ± 0.0232856 (W 0.0288918) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.1161 ± 0.431349 (W 0.0204568) | 53.7126 ± 0.104171 (W 0.153489) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 20.2218 ± 0.139889 (W 0.0712117) | 25.2984 ± 2.85993 (W 0.031366) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.82837 ± 0.033819 (W 0.0227753) | 8.23969 ± 0.10149 (W 0.0213221) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 8.77036 ± 0.0417949 (W 0.0367882) | 12.3777 ± 0.369774 (W 0.0354672) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.459346 ± 0.00203971 (W 0.00371777) | 0.479734 ± 0.00103236 (W 0.00326093) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.330929 ± 0.00217091 (W 0.0012899) | 0.454746 ± 0.0163241 (W 0.00283976) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.038798 ± 0.000291256 (W 6.86964e-05) | 0.078568 ± 0.000263572 (W 7.24452e-05) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.038979 ± 0.000222711 (W 8.21109e-05) | 0.078787 ± 0.000269222 (W 0.00011914) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.146426 ± 0.000665833 (W 0.000341031) | 0.303001 ± 0.00144526 (W 0.00109725) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.146345 ± 0.000630106 (W 0.00109971) | 0.302911 ± 0.00117577 (W 0.000794305) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.354029 ± 0.000650718 (W 0.00118475) | 0.686719 ± 0.000614676 (W 0.00106465) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.353849 ± 0.000942037 (W 0.00122297) | 0.694828 ± 0.00189959 (W 0.00159387) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.681659 ± 0.0020643 (W 0.00206807) | 1.21589 ± 0.01387 (W 0.00270582) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.684038 ± 0.00256689 (W 0.00239714) | 1.21112 ± 0.00572769 (W 0.00209571) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.85076 ± 0.135701 (W 0.0100239) | 6.40194 ± 0.0270283 (W 0.0188427) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 2.85884 ± 0.0600676 (W 0.0108718) | 6.4069 ± 0.0700285 (W 0.027754) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.32 ± 0.663977 (W 0.0283668) | 29.3239 ± 0.0822578 (W 0.0398108) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 15.3806 ± 0.742578 (W 0.0594621) | 29.3223 ± 0.189866 (W 0.0783087) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.683129 ± 0.000993553 (W 0.0025711) | 1.16397 ± 0.0104777 (W 0.00352248) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.688968 ± 0.00125416 (W 0.0058838) | 1.15048 ± 0.00731987 (W 0.00318679) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 15.7308 ± 0.0429015 (W 0.0824694) | 24.0468 ± 0.0734212 (W 0.0581067) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 15.7465 ± 0.0487992 (W 0.0323244) | 23.9627 ± 0.356908 (W 0.0671005) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.7949 ± 0.101853 (W 0.107088) | 19.9923 ± 0.0166469 (W 0.0505156) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.8053 ± 0.00912417 (W 0.0179014) | 19.9932 ± 0.102337 (W 0.0375063) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.6458 ± 0.00172981 (W 0.00195917) | 1.09544 ± 0.00595141 (W 0.00365514) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.644519 ± 0.00175612 (W 0.00200013) | 1.0956 ± 0.00180682 (W 0.00483954) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.100357 ± 0.00146443 (W 0.000111023) | 0.113896 ± 0.000644236 (W 0.000195359) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100677 ± 0.000330606 (W 0.000173118) | 0.113957 ± 0.000566157 (W 0.000200318) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.30222 ± 0.00761799 (W 0.000949922) | 0.425227 ± 0.00184115 (W 0.00105638) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.301791 ± 0.000880303 (W 0.00187231) | 0.422207 ± 0.000939805 (W 0.002019) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.62178 ± 0.00298108 (W 0.00241568) | 1.1952 ± 0.00371657 (W 0.00131965) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.623551 ± 0.00131486 (W 0.00190414) | 1.19639 ± 0.001943 (W 0.00110565) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.11199 ± 0.00205987 (W 0.002985) | 1.59323 ± 0.00298475 (W 0.00489717) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.11438 ± 0.00315883 (W 0.00307066) | 1.60267 ± 0.00768974 (W 0.00410072) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.20201 ± 0.0215105 (W 0.0132312) | 8.02426 ± 0.0116628 (W 0.0389484) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.24644 ± 0.025214 (W 0.0138391) | 8.09032 ± 0.0211654 (W 0.0406531) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 21.8585 ± 0.0919937 (W 0.0752617) | 36.729 ± 0.262041 (W 0.0465084) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 20.851 ± 0.725225 (W 0.0525966) | 36.8813 ± 0.173089 (W 0.136644) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.957279 ± 0.00264003 (W 0.00407419) | 1.40751 ± 0.00420065 (W 0.00326358) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.964999 ± 0.00444421 (W 0.00560306) | 1.41968 ± 0.00182308 (W 0.00447104) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 24.0335 ± 0.0812547 (W 0.0227968) | 32.7339 ± 0.362015 (W 0.0832199) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 24.1229 ± 0.0473994 (W 0.0380893) | 34.2504 ± 1.02082 (W 0.0995907) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 20.2137 ± 0.0628491 (W 0.0686302) | 28.8582 ± 0.027655 (W 0.0459184) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 20.3595 ± 0.0332962 (W 0.0284224) | 28.9688 ± 1.24905 (W 0.761707) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.925411 ± 0.0020321 (W 0.00175377) | 1.41274 ± 0.0024018 (W 0.00679078) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.930891 ± 0.00218849 (W 0.00248918) | 1.41147 ± 0.00215738 (W 0.00338285) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047309 ± 0.000689993 (W 0.000111267) | 0.069108 ± 0.000293655 (W 0.000123293) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048128 ± 0.000276466 (W 0.000113412) | 0.069558 ± 0.000180278 (W 0.000127186) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134515 ± 0.000379245 (W 0.000121771) | 0.256942 ± 0.000514198 (W 0.00603191) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135486 ± 0.000384361 (W 0.000782531) | 0.257792 ± 0.000739076 (W 0.0012096) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.291401 ± 0.00135334 (W 0.00104042) | 0.575232 ± 0.000198578 (W 0.00125706) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.291701 ± 6.05007e-05 (W 0.00111812) | 0.576722 ± 0.00129317 (W 0.0015153) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.500664 ± 0.00217259 (W 0.00120499) | 1.16259 ± 0.00259376 (W 0.00235749) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.504904 ± 0.000785383 (W 0.00568398) | 1.16472 ± 0.00230952 (W 0.00230971) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.78579 ± 0.00602924 (W 0.00335693) | 4.23069 ± 0.00215726 (W 0.0731602) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.79012 ± 0.0019665 (W 0.00459845) | 4.09003 ± 0.00794674 (W 0.0846488) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.40879 ± 0.0572123 (W 0.0347582) | 15.8417 ± 0.314509 (W 0.0189125) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.40432 ± 0.0475716 (W 0.0147197) | 16.5163 ± 0.489311 (W 0.017317) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.0067 ± 5.56776e-05 (W 0.000136855) | 0.009269 ± 6.7159e-05 (W 6.68521e-05) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00657 ± 0.000115902 (W 0.00019186) | 0.00933 ± 6.50641e-05 (W 7.12039e-05) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.022199 ± 0.000129988 (W 0.000284356) | 0.0213 ± 0.000145225 (W 0.000240631) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.02208 ± 0.000152502 (W 0.000227175) | 0.022109 ± 6.89952e-05 (W 0.000507596) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045738 ± 0.000494156 (W 0.000190151) | 0.046068 ± 0.000322542 (W 0.000511006) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.045969 ± 7.86787e-05 (W 0.000323868) | 0.046809 ± 0.000165227 (W 0.000367538) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.073168 ± 0.000346747 (W 0.000418784) | 0.072968 ± 0.000160521 (W 0.00108914) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.073478 ± 0.000145363 (W 0.000700467) | 0.073268 ± 9.65419e-05 (W 0.000409496) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.419436 ± 3.78594e-05 (W 0.0016428) | 0.421316 ± 0.00301954 (W 0.00177572) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.419276 ± 0.00217902 (W 0.00181261) | 0.417446 ± 0.003547 (W 0.0019425) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.80471 ± 0.00916701 (W 0.00562075) | 2.78432 ± 0.0663547 (W 0.0036931) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.80308 ± 0.06769 (W 0.00341765) | 2.77645 ± 0.00666234 (W 0.00262664) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.135676 ± 0.00178956 (W 0.000687569) | 0.127736 ± 0.00117921 (W 0.000597453) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.133196 ± 0.00118203 (W 0.001277) | 0.128736 ± 0.00042981 (W 0.000761118) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.39154 ± 0.00995429 (W 0.0123283) | 6.22159 ± 0.0376539 (W 0.0085157) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.39086 ± 0.0224455 (W 0.00713864) | 6.22164 ± 0.0335819 (W 0.00912665) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00622 ± 0.000193357 (W 9.30494e-05) | 0.00531 ± 7.17658e-05 (W 4.2145e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00729 ± 3.55012e-05 (W 7.59947e-05) | 0.00628 ± 4.3589e-05 (W 6.61453e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021909 ± 0.000190788 (W 0.000181588) | 0.02174 ± 0.00024867 (W 0.000627784) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.024339 ± 0.000169214 (W 7.30493e-05) | 0.024699 ± 0.000326956 (W 0.000706649) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.045789 ± 0.000257164 (W 0.000234263) | 0.050429 ± 0.000158219 (W 0.00094863) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.058229 ± 0.000308254 (W 0.00130653) | 0.060098 ± 0.000179536 (W 0.00162964) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.077068 ± 0.000135967 (W 0.000506799) | 0.098137 ± 0.00131215 (W 0.00198891) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.085577 ± 9.58662e-05 (W 0.000649079) | 0.107246 ± 0.00119879 (W 0.00155429) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.298331 ± 0.00171942 (W 0.00198392) | 0.423206 ± 0.00519185 (W 0.00507547) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.489174 ± 0.00178004 (W 0.00254761) | 0.464086 ± 0.00254969 (W 0.00625973) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.35248 ± 0.00388522 (W 0.00361301) | 1.93865 ± 0.00536618 (W 0.0510737) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.15975 ± 0.00919117 (W 0.00635925) | 1.99439 ± 0.0381959 (W 0.0305484) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.238202 ± 0.000312143 (W 0.00136983) | 0.242872 ± 0.000917551 (W 0.000733779) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.254872 ± 0.00140802 (W 0.00105955) | 0.260731 ± 0.000855007 (W 0.0023879) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.26847 ± 0.00768163 (W 0.00426431) | 4.62134 ± 0.0564017 (W 0.0129865) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.48499 ± 0.00820565 (W 0.00665763) | 4.82559 ± 0.00811245 (W 0.00907408) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.6437 ± 0.00668336 (W 0.00596532) | 3.39701 ± 0.114034 (W 0.259885) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.88271 ± 0.00482078 (W 0.00572252) | 3.6079 ± 0.0680236 (W 0.284204) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.096307 ± 0.000167033 (W 0.00026533) | 0.108266 ± 0.0180479 (W 0.0248975) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.109727 ± 0.00114595 (W 0.00100523) | 0.149755 ± 0.0102332 (W 0.0169186) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00828 ± 4.04145e-05 (W 1.97813e-05) | 0.00712 ± 7e-05 (W 3.76855e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00946 ± 5.2915e-05 (W 3.87337e-05) | 0.008169 ± 7.62693e-05 (W 3.19406e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038319 ± 0.000141774 (W 5.93144e-05) | 0.035079 ± 0.000114544 (W 6.76018e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040679 ± 0.000170587 (W 9.02286e-05) | 0.037309 ± 9.86577e-05 (W 5.63028e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.119167 ± 0.00219655 (W 0.000233667) | 0.101297 ± 0.000309246 (W 0.000789922) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.127756 ± 0.000449704 (W 0.00119213) | 0.107997 ± 0.000536936 (W 0.00137979) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.215173 ± 0.0022795 (W 0.00111936) | 0.232573 ± 0.000626799 (W 0.0010806) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.216853 ± 0.000835783 (W 0.0022643) | 0.236782 ± 0.000211519 (W 0.00112468) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.808264 ± 0.00124307 (W 0.00200332) | 2.07754 ± 0.00378717 (W 0.00910325) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.967199 ± 0.00953533 (W 0.00355696) | 2.0746 ± 0.0164739 (W 0.00291623) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 4.05087 ± 0.0172902 (W 0.00305343) | 11.2658 ± 0.135919 (W 0.0175368) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.55127 ± 0.00661102 (W 0.00567807) | 11.0315 ± 0.0344403 (W 0.0133901) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.345469 ± 0.000861568 (W 0.00324115) | 0.606481 ± 0.00127241 (W 0.00238477) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.365189 ± 0.00107051 (W 0.00196473) | 0.612771 ± 0.00147629 (W 0.00251011) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 10.6657 ± 0.0223867 (W 0.0118999) | 11.7163 ± 0.394376 (W 0.00813714) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 10.5815 ± 0.0101847 (W 0.0108055) | 11.6112 ± 3.0149 (W 0.0415218) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 12.2394 ± 0.0185142 (W 0.00967897) | 23.8202 ± 0.149796 (W 0.112583) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.7835 ± 0.111346 (W 0.00875863) | 22.4683 ± 0.112585 (W 0.0370176) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.436556 ± 0.0230029 (W 0.00202571) | 0.813124 ± 0.00167653 (W 0.00123657) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.422887 ± 0.00653093 (W 0.00450653) | 0.795705 ± 0.00335268 (W 0.00389821) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00768 ± 5.03322e-05 (W 4.29325e-05) | 0.00769 ± 3.09892e-05 (W 2.2764e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00809 ± 5.13842e-05 (W 5.22417e-05) | 0.00804 ± 2.52389e-05 (W 3.71914e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043619 ± 9.64365e-05 (W 0.000123843) | 0.043589 ± 6.12127e-05 (W 0.000107221) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044598 ± 0.000142945 (W 0.000137402) | 0.044609 ± 0.000122312 (W 0.000652973) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.065288 ± 0.00018037 (W 0.000123288) | 0.068408 ± 0.000182155 (W 0.000893282) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067688 ± 6.55744e-05 (W 0.000143695) | 0.071977 ± 0.000569509 (W 0.000306821) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111036 ± 3.61985e-05 (W 0.000178595) | 0.123106 ± 0.000680172 (W 0.000797277) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116987 ± 0.000358515 (W 0.000695149) | 0.130275 ± 0.00104235 (W 0.00134664) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.295741 ± 0.00137506 (W 0.00110412) | 0.360288 ± 0.00529796 (W 0.00715202) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31834 ± 0.000470779 (W 0.00103745) | 0.389148 ± 0.00208252 (W 0.00726574) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.886161 ± 0.0134671 (W 0.00141865) | 1.0514 ± 0.0341724 (W 0.0430679) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.969079 ± 0.00182927 (W 0.00155108) | 1.16555 ± 0.0324449 (W 0.0432993) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00081 ± 1.1547e-05 (W 1.78885e-05) | 0.00076 ± 5.7735e-06 (W 2.12132e-05) | 0.00071 ± 2.3094e-05 (W 2.19089e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.14× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00184 ± 1.1547e-05 (W 1.78885e-05) | 0.00177 ± 1e-05 (W 2.48998e-05) | 0.00149 ± 1.1547e-05 (W 2.48998e-05) | · | 🔴 colmat 1.23× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00312 ± 1.58219e-05 (W 2.48998e-05) | 0.00296 ± 2.51661e-05 (W 3.25761e-05) | 0.0024 ± 5.7735e-06 (W 1.87083e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.30× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00442 ± 2.3094e-05 (W 2.4294e-05) | 0.00428 ± 1.1547e-05 (W 2.55773e-05) | 0.00351 ± 5.7735e-06 (W 2.30261e-05) | · | 🔴 colmat 1.26× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.010759 ± 0.000129732 (W 0.000177756) | 0.01042 ± 0.000400712 (W 2.57546e-05) | 0.0097 ± 0.000185203 (W 3.6813e-05) | · | 🔴 colmat 1.11× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.031699 ± 0.00107156 (W 0.000538637) | 0.030259 ± 0.000384231 (W 0.000368619) | 0.032349 ± 0.000238118 (W 0.000195942) | · | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007029 ± 3.50761e-05 (W 4.15849e-05) | 0.00606 ± 6.05833e-05 (W 4.28626e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00821 ± 9.84886e-05 (W 5.62779e-05) | 0.00716 ± 4.58258e-05 (W 4.46789e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.023359 ± 0.000190998 (W 0.000145678) | 0.022839 ± 1.52753e-05 (W 0.000261945) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.02588 ± 0.00020576 (W 0.000105286) | 0.025669 ± 2.51661e-05 (W 0.000260636) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.046928 ± 0.000420369 (W 0.000168797) | 0.050428 ± 0.000179519 (W 0.000333312) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.058448 ± 0.000576628 (W 0.00178951) | 0.060058 ± 6.61085e-05 (W 0.000858272) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.076637 ± 0.000242143 (W 0.000443164) | 0.097807 ± 0.000386307 (W 0.00121123) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.085097 ± 0.000843295 (W 0.000272617) | 0.106067 ± 0.000616955 (W 0.00101935) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.290561 ± 0.00149172 (W 0.000991353) | 0.398367 ± 0.001305 (W 0.00720061) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.3194 ± 0.00109024 (W 0.00190634) | 0.426707 ± 0.00179059 (W 0.00613475) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.2507 ± 0.00557631 (W 0.00278176) | 1.61562 ± 0.0104701 (W 0.0491073) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.42622 ± 0.395529 (W 0.00502271) | 1.75636 ± 0.0424989 (W 0.0379617) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.009209 ± 9.01684e-05 (W 2.71698e-05) | 0.026159 ± 0.000231625 (W 0.000221732) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.041398 ± 0.00103494 (W 6.96577e-05) | 0.110997 ± 0.0014195 (W 0.00122831) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.123706 ± 0.00047543 (W 0.000254106) | 0.223703 ± 0.00113006 (W 0.00200335) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.194534 ± 0.000445646 (W 0.00114158) | 0.33533 ± 0.00492656 (W 0.00179334) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.567822 ± 0.00226969 (W 0.00194091) | 1.06433 ± 0.00312061 (W 0.00398309) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 2.51468 ± 0.00851973 (W 0.00545331) | 3.59449 ± 0.0182644 (W 0.00566959) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.424497 ± 0.000791436 (W 0.00268844) | 0.757996 ± 0.00160954 (W 0.00364627) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 7.81272 ± 0.00973937 (W 0.0115465) | 13.5248 ± 3.34902 (W 0.0111573) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 5.56754 ± 0.0539925 (W 0.00712912) | 5.74663 ± 0.0676422 (W 0.00851709) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.221693 ± 0.000735459 (W 0.00119801) | 0.252642 ± 0.000844452 (W 0.00124693) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021269 ± 0.0001757 (W 2.96344e-05) | 0.040219 ± 0.000175291 (W 0.000406109) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.022979 ± 0.000136847 (W 4.46677e-05) | 0.041779 ± 5.68624e-05 (W 0.00028112) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.070958 ± 0.000373547 (W 0.000195968) | 0.147665 ± 0.000696786 (W 0.000792987) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.075788 ± 0.000539482 (W 0.000205597) | 0.150795 ± 0.000316118 (W 0.00132072) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.179224 ± 0.000583293 (W 0.000293544) | 0.287701 ± 0.00334202 (W 0.00143778) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.209554 ± 0.000641038 (W 0.00158724) | 0.31356 ± 0.0176822 (W 0.00226388) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.296091 ± 0.00129004 (W 0.00140593) | 0.446526 ± 0.00399226 (W 0.00215172) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.364339 ± 0.00286514 (W 0.00193137) | 0.502745 ± 0.00583069 (W 0.00152337) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.892701 ± 0.0044338 (W 0.00173019) | 1.40757 ± 0.00267569 (W 0.00380608) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.21872 ± 0.00270642 (W 0.0040616) | 1.71979 ± 0.0490016 (W 0.00939339) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.56566 ± 0.0200154 (W 0.0105197) | 5.66014 ± 0.0271315 (W 0.0124791) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 5.76711 ± 0.0101077 (W 0.00951433) | 6.58115 ± 0.213685 (W 0.00791044) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.566462 ± 0.00448762 (W 0.00228795) | 0.904732 ± 0.00477399 (W 0.00489138) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.776196 ± 0.00386413 (W 0.00275009) | 1.13638 ± 0.0288006 (W 0.0283877) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 15.3427 ± 0.0931215 (W 0.0159418) | 20.264 ± 7.82036 (W 0.0215098) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 18.4941 ± 0.0161764 (W 0.0174645) | 23.4413 ± 1.76847 (W 0.0886711) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.82542 ± 0.00481025 (W 0.0113608) | 6.02519 ± 0.0181339 (W 0.00689056) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 6.07315 ± 0.028657 (W 0.00500326) | 6.44581 ± 0.143414 (W 0.0310179) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.241173 ± 0.000481283 (W 0.000812822) | 0.282081 ± 0.00160232 (W 0.0020612) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.257752 ± 0.000816415 (W 0.00111246) | 0.30468 ± 0.00363516 (W 0.0012772) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039489 ± 7.23418e-05 (W 7.58696e-05) | 0.078587 ± 0.00038308 (W 0.000748147) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.039519 ± 0.000189579 (W 8.24209e-05) | 0.078907 ± 0.000356417 (W 5.35938e-05) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145955 ± 0.000694231 (W 0.000139091) | 0.298691 ± 0.000790759 (W 0.00106279) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.145635 ± 0.000704621 (W 0.000238326) | 0.29931 ± 0.00122188 (W 0.000881463) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.357788 ± 0.00108035 (W 0.000703093) | 0.688819 ± 0.000895126 (W 0.00137049) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.358939 ± 0.00100185 (W 0.00157402) | 0.694648 ± 0.00086031 (W 0.00166424) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.668589 ± 0.000852098 (W 0.00201899) | 1.20264 ± 0.00413832 (W 0.00887795) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.667778 ± 0.00123829 (W 0.00301912) | 1.20055 ± 0.00353702 (W 0.00315132) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.77044 ± 0.0716303 (W 0.0109215) | 6.33005 ± 0.0270255 (W 0.0519287) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.75619 ± 0.00760602 (W 0.0104909) | 6.3448 ± 0.0199151 (W 0.0229946) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 12.2293 ± 0.0624203 (W 0.0236859) | 28.0038 ± 0.581773 (W 0.023967) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 12.2137 ± 0.109938 (W 0.0239767) | 27.366 ± 0.365389 (W 0.0395844) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.647519 ± 0.00190663 (W 0.00192434) | 1.09535 ± 0.00219804 (W 0.00441515) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.64782 ± 0.000734575 (W 0.00171302) | 1.09282 ± 0.00638064 (W 0.00393731) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.8097 ± 0.0352603 (W 0.091798) | 20.0295 ± 0.39445 (W 0.0262006) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.8112 ± 0.0302111 (W 0.0266109) | 20.3125 ± 0.311649 (W 0.0302699) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 15.7676 ± 0.0673282 (W 0.0507159) | 24.0871 ± 0.81186 (W 0.0912677) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.7075 ± 0.0373955 (W 0.0176863) | 24.052 ± 0.864914 (W 0.047803) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.690258 ± 0.00198985 (W 0.00399434) | 1.14739 ± 0.00295777 (W 0.00409352) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.689319 ± 0.00710752 (W 0.00146078) | 1.14356 ± 0.00850454 (W 0.00443783) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.099637 ± 0.00040906 (W 0.000140029) | 0.115316 ± 0.000282543 (W 0.000900092) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100397 ± 0.000769697 (W 0.000922184) | 0.115637 ± 0.000292695 (W 0.000840718) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.29846 ± 0.000843025 (W 0.000834556) | 0.428647 ± 0.00286694 (W 0.00104045) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.30162 ± 0.00157121 (W 0.000752566) | 0.429896 ± 0.0044953 (W 0.00168315) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.619531 ± 0.000607069 (W 0.00113861) | 1.20396 ± 0.00169104 (W 0.00211841) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.61998 ± 0.00277512 (W 0.00112588) | 1.20864 ± 0.00373807 (W 0.00269888) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.0983 ± 0.00165116 (W 0.0022697) | 1.57311 ± 0.00291575 (W 0.00672424) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.10106 ± 0.00448493 (W 0.00154618) | 1.58162 ± 0.00811318 (W 0.00521365) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.12062 ± 0.0034327 (W 0.0139255) | 7.95892 ± 0.0564043 (W 0.0307702) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.13916 ± 0.0063052 (W 0.00727627) | 8.01018 ± 0.0182059 (W 0.0626973) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.6981 ± 0.049163 (W 0.0190423) | 35.314 ± 0.194987 (W 0.0714628) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.7999 ± 0.0859174 (W 0.0413644) | 34.9411 ± 0.0421891 (W 0.151335) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.914391 ± 0.00289765 (W 0.00186613) | 1.4055 ± 0.0057239 (W 0.00423036) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.92549 ± 0.00239265 (W 0.00255745) | 1.40215 ± 0.00299286 (W 0.00294779) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.9573 ± 0.0265894 (W 0.115678) | 28.6232 ± 0.0357152 (W 0.0796756) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 20.1615 ± 0.0385975 (W 0.0683175) | 30.1981 ± 1.5905 (W 0.122346) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 24.264 ± 0.0949421 (W 0.0657198) | 33.1044 ± 0.665079 (W 0.0993783) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 24.358 ± 0.0489314 (W 0.0925457) | 32.9003 ± 0.0344855 (W 0.0552869) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.977809 ± 0.00331473 (W 0.00382872) | 1.42877 ± 0.00517536 (W 0.00369051) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.984949 ± 0.0101158 (W 0.0061947) | 1.43773 ± 0.00263269 (W 0.00579049) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.047449 ± 5.45008e-05 (W 0.000112238) | 0.069018 ± 0.000175214 (W 0.000163414) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.048058 ± 0.000225382 (W 0.000186771) | 0.069358 ± 0.000277417 (W 0.000657708) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.134416 ± 0.000925574 (W 0.000306397) | 0.256662 ± 0.000443959 (W 0.000526328) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.135755 ± 0.000270056 (W 0.000283045) | 0.257512 ± 0.000370405 (W 0.00108587) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.291501 ± 0.00122034 (W 0.00169921) | 0.575672 ± 0.00057709 (W 0.00163959) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.292651 ± 0.00063091 (W 0.000955352) | 0.576022 ± 0.000468722 (W 0.00149274) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.497114 ± 0.00299169 (W 0.00801307) | 1.16117 ± 0.000811891 (W 0.0020912) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.499773 ± 0.00142889 (W 0.00250155) | 1.16261 ± 0.00048293 (W 0.00330564) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.74511 ± 0.00492071 (W 0.00250905) | 4.19582 ± 0.0767033 (W 0.0754673) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.75192 ± 0.00735242 (W 0.00378128) | 4.06165 ± 0.00269612 (W 0.0649737) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.26045 ± 0.0719977 (W 0.0111286) | 15.0463 ± 0.034669 (W 0.0145054) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.30327 ± 0.0325461 (W 0.015158) | 15.1453 ± 0.0492936 (W 0.0271386) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00685 ± 8.5049e-05 (W 0.000162309) | 0.00941 ± 4.16333e-05 (W 7.52994e-05) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00659 ± 6.86319e-05 (W 0.000166878) | 0.0094 ± 1.47309e-05 (W 6.92842e-05) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.0219 ± 0.000212784 (W 0.00011683) | 0.020999 ± 0.000171582 (W 0.000163221) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.021629 ± 0.000129526 (W 0.000192791) | 0.021519 ± 0.000174041 (W 0.00028043) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.045058 ± 0.000343114 (W 0.0002094) | 0.045198 ± 0.000233017 (W 0.00027788) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.044969 ± 0.000510549 (W 0.000245881) | 0.045499 ± 7.03586e-05 (W 0.000214283) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.073057 ± 0.000506939 (W 0.000205791) | 0.073038 ± 0.000440492 (W 0.000205264) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.072528 ± 0.000389744 (W 0.000241516) | 0.073028 ± 6e-05 (W 0.000433211) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.422106 ± 0.00249147 (W 0.00105304) | 0.419207 ± 0.00126315 (W 0.00199575) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.420607 ± 0.000780884 (W 0.00128062) | 0.418017 ± 0.00140194 (W 0.00148276) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.83861 ± 0.00307287 (W 0.00567818) | 2.82208 ± 0.00951129 (W 0.00454881) | - | · | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.83818 ± 0.00667918 (W 0.00413237) | 2.82443 ± 0.0540755 (W 0.00207143) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.152595 ± 0.000693109 (W 0.00159967) | 0.149015 ± 0.0032933 (W 0.00144245) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.154335 ± 0.00467789 (W 0.00135887) | 0.146945 ± 0.00204495 (W 0.0010625) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.81382 ± 0.392921 (W 0.00909775) | 7.22297 ± 1.59488 (W 0.0289694) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 7.07171 ± 0.414162 (W 0.019527) | 9.32557 ± 1.44612 (W 0.137626) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `8b60775fa138e4ce063958647f83c8643933a761`
- toolkit commit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- measured binary SHA-256: `f9a859dae3a721f36678883e04c5c59c4d143731cea328d1382a92b33dd02229`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/colmat --upstream /home/shinaoka/projects/workers/evo-w12/p177.6/checkouts/small-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --job-arms aocl --threads 4 --label p177.6-small-aocl-t4`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261230T022918Z-p177.6-small-aocl-t4/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2950410.791 kHz, median 2968430.5 kHz; max 68.85 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 13593 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (485 sample(s) across 19 cell(s); recorded; run kept).**
</details>

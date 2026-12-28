# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-27T06:20:15.779069Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.67%, worst 29.81% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 10 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.28%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00095 ± 1.73205e-05 (W 2.77489e-05) | 0.00095 ± 1.52753e-05 (W 3.04171e-05) | 0.00085 ± 0 (W 3.96232e-05) | · | 🔴 colmat 1.12× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00629 ± 8.73689e-05 (W 4.65639e-05) | 0.00626 ± 2.08167e-05 (W 3.23605e-05) | 0.00578 ± 5.7735e-06 (W 3.73925e-05) | · | 🔴 colmat 1.09× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019809 ± 0.000187404 (W 3.52605e-05) | 0.019989 ± 0.000105057 (W 3.22056e-05) | 0.01924 ± 4.52806e-05 (W 4.27001e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047739 ± 0.00018221 (W 0.000126536) | 0.047969 ± 0.000232265 (W 7.02161e-05) | 0.049059 ± 0.000162891 (W 9.62928e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.159535 ± 0.000730776 (W 0.00113224) | 0.160125 ± 0.000743797 (W 0.000935815) | 0.166245 ± 0.00107816 (W 0.00113984) | · | · |  |
| `gemm/256x256x256/b1` | 0.378858 ± 0.000840004 (W 0.00177834) | 0.379198 ± 0.00430899 (W 0.0013077) | 0.417937 ± 0.0138361 (W 0.00168369) | · | 🔵 colmat 1.10× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 1.25364 ± 0.00542162 (W 0.00198421) | 1.25146 ± 0.00257564 (W 0.00168208) | 1.54742 ± 0.0162936 (W 0.00403932) | · | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.93905 ± 0.00524965 (W 0.00164917) | 2.93562 ± 0.0112819 (W 0.00159272) | 5.99437 ± 0.0100543 (W 0.0102379) | · | 🔵 colmat 2.04× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 10.0848 ± 0.0391068 (W 0.0032134) | 10.0663 ± 0.00915014 (W 0.0113769) | 12.127 ± 0.217842 (W 0.00949059) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.529654 ± 0.0029216 (W 0.00263935) | 0.530843 ± 0.00446917 (W 0.00180536) | 0.362929 ± 0.000735106 (W 0.0016869) | · | 🔴 colmat 1.46× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.572392 ± 0.00188506 (W 0.00747224) | 0.500105 ± 0.014429 (W 0.0140976) | 0.526673 ± 0.0129945 (W 0.0156193) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.393158 ± 0.00624068 (W 0.00193681) | 0.384678 ± 0.000703776 (W 0.00131799) | 0.399548 ± 0.00518376 (W 0.000606325) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.413127 ± 0.00125797 (W 0.00233817) | 0.413157 ± 0.000713045 (W 0.00137398) | 0.596742 ± 0.0056909 (W 0.0040455) | · | 🔵 colmat 1.44× faster than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 5.7735e-06 (W 2.44949e-05) | 0.000959 ± 2.52389e-05 (W 2.88479e-05) | 0.00086 ± 0 (W 2.88097e-05) | · | 🔴 colmat 1.13× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00625 ± 2.60832e-05 (W 3.26833e-05) | 0.00622 ± 2.47049e-05 (W 6.34208e-05) | 0.00577 ± 2.08167e-05 (W 4.54445e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.019739 ± 6.4291e-05 (W 4.30604e-05) | 0.019919 ± 0.000144362 (W 5.08449e-05) | 0.019109 ± 3.51188e-05 (W 5.7064e-05) | · | · | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047358 ± 0.000196571 (W 0.000392681) | 0.047898 ± 0.00012897 (W 7.85003e-05) | 0.045298 ± 7.15565e-05 (W 2.58708e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.160445 ± 0.000591608 (W 0.000974746) | 0.159495 ± 0.000384361 (W 0.00109847) | 0.151026 ± 0.00134829 (W 0.000870429) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/256x256x256/b1` | 0.379158 ± 0.00452434 (W 0.00135911) | 0.382078 ± 0.00311299 (W 0.00134853) | 0.373478 ± 0.0318282 (W 0.00188788) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 1.25826 ± 0.00723739 (W 0.00150337) | 1.25263 ± 0.00269463 (W 0.00136394) | 1.36006 ± 0.0214829 (W 0.00427509) | · | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 2.94517 ± 0.00176462 (W 0.00168543) | 2.93567 ± 0.00207213 (W 0.00197364) | 5.23664 ± 0.875018 (W 0.00568785) | · | 🔵 colmat 1.78× faster than `lapack-aocl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 10.1124 ± 0.025443 (W 0.00524974) | 10.0717 ± 0.0933344 (W 0.00582118) | 11.5416 ± 0.174932 (W 0.0298857) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.348069 ± 0.0003139 (W 0.00115534) | 0.350409 ± 0.00387736 (W 0.00161689) | 0.365568 ± 0.00256 (W 0.00120559) | · | · |  |
| `gemm/4096x16x240/b1` | 0.563672 ± 0.0025288 (W 0.00470152) | 0.511554 ± 0.00332281 (W 0.00318697) | 0.513774 ± 0.00463139 (W 0.00304238) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.10× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.416367 ± 0.00280226 (W 0.00122746) | 0.411787 ± 0.00128508 (W 0.00251378) | 0.513183 ± 0.0191874 (W 0.00240961) | · | 🔵 colmat 1.23× faster than `lapack-aocl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.387578 ± 0.00150324 (W 0.00144826) | 0.387867 ± 0.00405858 (W 0.00157464) | 0.389298 ± 0.000502394 (W 0.00137231) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0033 ± 2e-05 (W 2.70185e-05) | 0.00326 ± 5.7735e-06 (W 2.16795e-05) | 0.002999 ± 1.00167e-05 (W 3.50714e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023429 ± 3.21455e-05 (W 3.7112e-05) | 0.02341 ± 7.84241e-05 (W 3.05974e-05) | 0.02367 ± 0.000132478 (W 8.71504e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077267 ± 0.000195244 (W 6.66723e-05) | 0.077517 ± 3.21455e-05 (W 8.62398e-05) | 0.076157 ± 0.000160936 (W 0.000264044) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.185754 ± 0.0013502 (W 0.00103586) | 0.186354 ± 0.00152895 (W 0.00100564) | 0.180254 ± 0.000776177 (W 0.00158352) | · | · |  |
| `gemm/192x192x192/b1` | 0.614551 ± 0.00052252 (W 0.00153733) | 0.614651 ± 0.00363646 (W 0.00128973) | 0.610731 ± 0.00155372 (W 0.00112436) | · | · |  |
| `gemm/256x256x256/b1` | 1.4672 ± 0.00198675 (W 0.002004) | 1.46489 ± 0.011235 (W 0.00108145) | 1.97661 ± 0.00338618 (W 0.0040718) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.88037 ± 0.014049 (W 0.00151241) | 4.86435 ± 0.0179977 (W 0.00264792) | 5.42037 ± 0.0140753 (W 0.00629345) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5219 ± 0.0153451 (W 0.00549792) | 11.5269 ± 0.0327223 (W 0.0109691) | 15.5871 ± 0.0571702 (W 0.0322209) | · | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.7211 ± 0.100959 (W 0.0191273) | 39.708 ± 0.0100852 (W 0.033172) | 52.1724 ± 0.189855 (W 0.0341717) | · | 🔵 colmat 1.31× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.49308 ± 0.00375135 (W 0.00273765) | 1.48889 ± 0.00176762 (W 0.00353749) | 1.44279 ± 0.00261798 (W 0.00292114) | · | · |  |
| `gemm/4096x16x240/b1` | 1.60284 ± 0.0215974 (W 0.0035482) | 1.60189 ± 0.0050765 (W 0.00463869) | 1.47052 ± 0.0139925 (W 0.00518593) | · | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.48676 ± 0.00950146 (W 0.00136128) | 1.49437 ± 0.0161596 (W 0.00238555) | 1.57946 ± 0.00862868 (W 0.00209284) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51116 ± 0.0011828 (W 0.00147021) | 1.5273 ± 0.0114778 (W 0.00306392) | 1.84495 ± 0.00727298 (W 0.00407032) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00328 ± 5.7735e-06 (W 2.38747e-05) | 0.00328 ± 1e-05 (W 3.04959e-05) | 0.00298 ± 1e-05 (W 3.28634e-05) | · | 🔴 colmat 1.10× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023459 ± 0.000141234 (W 3.70297e-05) | 0.023459 ± 8.02932e-05 (W 2.61572e-05) | 0.022969 ± 0.000112947 (W 2.82896e-05) | · | · |  |
| `gemm/96x96x96/b1` | 0.077448 ± 3.21455e-05 (W 0.000116414) | 0.077537 ± 0.000443971 (W 4.79093e-05) | 0.075287 ± 3.751e-05 (W 0.000567867) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.187695 ± 0.00105851 (W 0.000981259) | 0.186664 ± 0.00141278 (W 0.000859215) | 0.177895 ± 0.000537417 (W 0.00083548) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/192x192x192/b1` | 0.61641 ± 0.00282401 (W 0.00135042) | 0.617791 ± 0.00501528 (W 0.00132865) | 0.608391 ± 0.00703691 (W 0.00154421) | · | · |  |
| `gemm/256x256x256/b1` | 1.46688 ± 0.00324767 (W 0.00136506) | 1.46758 ± 0.00421894 (W 0.00135901) | 1.74504 ± 0.00234006 (W 0.00221416) | · | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `gemm/384x384x384/b1` | 4.86425 ± 0.00993259 (W 0.00171197) | 4.86319 ± 0.00624603 (W 0.00235514) | 5.13697 ± 0.00319467 (W 0.0041927) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `gemm/512x512x512/b1` | 11.5302 ± 0.0098911 (W 0.00379025) | 11.5363 ± 0.013642 (W 0.00667922) | 13.8406 ± 0.0219068 (W 0.0204786) | · | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 39.6429 ± 0.228235 (W 0.0254122) | 39.6797 ± 0.0372798 (W 0.0219078) | 52.1765 ± 0.0106287 (W 0.0248862) | · | 🔵 colmat 1.32× faster than `lapack-aocl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35287 ± 0.00288947 (W 0.00184447) | 1.35504 ± 0.00360311 (W 0.00149742) | 1.50118 ± 0.0130258 (W 0.00165913) | · | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 1.60155 ± 0.0021405 (W 0.0034527) | 1.60006 ± 0.0014801 (W 0.00217322) | 1.51032 ± 0.00598978 (W 0.00166737) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 1.51347 ± 0.00304393 (W 0.000923958) | 1.51605 ± 0.00456103 (W 0.00898303) | 1.62696 ± 0.00576339 (W 0.00257632) | · | 🔵 colmat 1.07× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.49421 ± 0.00298474 (W 0.00170289) | 1.49699 ± 0.0103689 (W 0.00304829) | 1.50061 ± 0.00914017 (W 0.00126103) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 0 (W 2.23607e-05) | 0.00054 ± 1.52753e-05 (W 3.08221e-05) | 0.00133 ± 1.52753e-05 (W 3.63621e-05) | · | 🔵 colmat 2.38× faster than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 5.7735e-06 (W 2.0693e-05) | 0.00309 ± 5.50757e-05 (W 2.63287e-05) | 0.0038 ± 2e-05 (W 3.06301e-05) | · | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00984 ± 1.52753e-05 (W 1.75585e-05) | 0.009859 ± 7.37111e-05 (W 2.78244e-05) | 0.010479 ± 1.67432e-05 (W 3.37817e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024449 ± 5.56776e-05 (W 9.25435e-05) | 0.024509 ± 5.56776e-05 (W 0.000105812) | 0.024849 ± 6.08276e-05 (W 7.53804e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077438 ± 0.000149868 (W 8.64592e-05) | 0.077587 ± 0.000104548 (W 8.54827e-05) | 0.078187 ± 0.000160728 (W 0.000191824) | · | · |  |
| `gemm/256x256x256/b1` | 0.186355 ± 0.000652186 (W 0.000956559) | 0.186054 ± 0.000404475 (W 0.000857654) | 0.187864 ± 0.000372693 (W 0.00106346) | · | · |  |
| `gemm/384x384x384/b1` | 0.62181 ± 0.00495444 (W 0.00144722) | 0.62122 ± 0.00495867 (W 0.00176936) | 0.621 ± 0.000211235 (W 0.00109857) | · | · |  |
| `gemm/512x512x512/b1` | 1.46002 ± 0.00129624 (W 0.00156798) | 1.45889 ± 0.00114121 (W 0.00107693) | 1.4589 ± 0.00217248 (W 0.00183383) | · | · |  |
| `gemm/768x768x768/b1` | 5.01035 ± 0.0272924 (W 0.00799397) | 5.07677 ± 0.0462061 (W 0.00154136) | 5.1853 ± 0.0362468 (W 0.00384911) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234863 ± 0.000374477 (W 0.00129144) | 0.236703 ± 0.00120106 (W 0.00122403) | 0.194484 ± 0.00117347 (W 0.000990925) | · | 🔴 colmat 1.21× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.195644 ± 0.0113164 (W 0.00126587) | 0.196614 ± 0.009395 (W 0.00142978) | 0.193724 ± 0.00104409 (W 0.000737916) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.184044 ± 0.000472264 (W 0.00126974) | 0.184884 ± 0.000883704 (W 0.00109055) | 0.185234 ± 0.00056359 (W 0.000886516) | · | · |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.205583 ± 0.00051733 (W 0.00113452) | 0.207983 ± 0.000168968 (W 0.00128569) | 0.226343 ± 0.00298809 (W 0.00108298) | · | 🔵 colmat 1.10× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00055 ± 5.7735e-06 (W 1.87083e-05) | 0.00052 ± 5.7735e-06 (W 2.68328e-05) | 0.00132 ± 5.7735e-06 (W 3.54993e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.89 of the difference) | 🔵 colmat 2.40× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00305 ± 2.12211e-05 (W 2.17761e-05) | 0.00302 ± 1.1547e-05 (W 2.48998e-05) | 0.00381 ± 1e-05 (W 3.36155e-05) | · | 🔵 colmat 1.25× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009839 ± 3.27159e-05 (W 3.35753e-05) | 0.00986 ± 8.27063e-05 (W 2.24767e-05) | 0.010469 ± 3.40637e-05 (W 4.73107e-05) | · | 🔵 colmat 1.06× faster than `lapack-aocl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02427 ± 4.46132e-05 (W 8.6007e-05) | 0.024329 ± 7.2111e-05 (W 0.000108491) | 0.02386 ± 3.46458e-05 (W 5.41876e-05) | · | · |  |
| `gemm/192x192x192/b1` | 0.077507 ± 0.000366279 (W 3.94753e-05) | 0.077868 ± 0.000310624 (W 7.23899e-05) | 0.076138 ± 9.23598e-05 (W 0.000115846) | · | · |  |
| `gemm/256x256x256/b1` | 0.186044 ± 7.93725e-05 (W 0.00120976) | 0.186025 ± 0.000455774 (W 0.000921136) | 0.187724 ± 0.00104828 (W 0.000874357) | · | · |  |
| `gemm/384x384x384/b1` | 0.61905 ± 0.000535908 (W 0.00173315) | 0.62287 ± 0.00119126 (W 0.00107569) | 0.61838 ± 0.000601515 (W 0.00104395) | · | · |  |
| `gemm/512x512x512/b1` | 1.45979 ± 0.00458837 (W 0.00161811) | 1.45567 ± 0.0134517 (W 0.00171802) | 1.45447 ± 0.00122133 (W 0.0018622) | · | · |  |
| `gemm/768x768x768/b1` | 4.98003 ± 0.0682865 (W 0.00252883) | 5.04123 ± 0.0386895 (W 0.0034621) | 5.15841 ± 0.0182898 (W 0.00316289) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.335209 ± 0.00101148 (W 0.00148046) | 0.33447 ± 0.000754476 (W 0.00143814) | 0.244962 ± 0.000853483 (W 0.00138026) | · | 🔴 colmat 1.37× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.217743 ± 0.000465439 (W 0.00123552) | 0.219013 ± 0.00288211 (W 0.00149351) | 0.218193 ± 0.00252369 (W 0.00211183) | · | · |  |
| `gemm/4096x64x64/b1` | 0.206333 ± 0.000408207 (W 0.00113147) | 0.207244 ± 0.000734228 (W 0.00137738) | 0.219213 ± 0.00138168 (W 0.00149263) | · | 🔵 colmat 1.06× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.184974 ± 0.000343948 (W 0.000659449) | 0.185465 ± 0.00144943 (W 0.00113693) | 0.183934 ± 0.000168613 (W 0.00110933) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 5.7735e-06 (W 2.44949e-05) | 0.00161 ± 2e-05 (W 3.31662e-05) | 0.00166 ± 2.25167e-05 (W 2.68328e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.012199 ± 8.96289e-05 (W 2.97708e-05) | 0.01217 ± 0.000144108 (W 4.11376e-05) | 0.01132 ± 7.63763e-05 (W 3.64582e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038689 ± 3.50761e-05 (W 4.22398e-05) | 0.038779 ± 0.000131149 (W 3.1356e-05) | 0.038699 ± 1.52753e-05 (W 5.48379e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091177 ± 0.000447363 (W 6.83374e-05) | 0.090787 ± 0.000485466 (W 6.26602e-05) | 0.093517 ± 0.000307344 (W 0.000347342) | · | · |  |
| `gemm/192x192x192/b1` | 0.305301 ± 0.000836684 (W 0.00105605) | 0.304661 ± 0.000316923 (W 0.00106795) | 0.30411 ± 0.00179084 (W 0.00227364) | · | · |  |
| `gemm/256x256x256/b1` | 0.731487 ± 0.00136606 (W 0.00113331) | 0.729997 ± 0.000303563 (W 0.00103351) | 0.726347 ± 0.00903508 (W 0.0012176) | · | · |  |
| `gemm/384x384x384/b1` | 2.43236 ± 0.0133208 (W 0.00152449) | 2.4308 ± 0.00267089 (W 0.00533086) | 2.41872 ± 0.00307526 (W 0.00195129) | · | · |  |
| `gemm/512x512x512/b1` | 5.73057 ± 0.00135235 (W 0.00229986) | 5.74428 ± 0.0110882 (W 0.0024977) | 14.6338 ± 0.0517908 (W 0.0156022) | · | 🔵 colmat 2.55× faster than `lapack-aocl` |  |
| `gemm/768x768x768/b1` | 19.5646 ± 0.010063 (W 0.00738528) | 19.5442 ± 0.0215643 (W 0.0179288) | 19.7384 ± 0.115275 (W 0.0209347) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761606 ± 0.00261909 (W 0.00219938) | 0.760136 ± 0.00275412 (W 0.00124608) | 0.681429 ± 0.00163805 (W 0.00124849) | · | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.816525 ± 0.0132972 (W 0.00620178) | 0.801695 ± 0.0013606 (W 0.00258222) | 0.761376 ± 0.00358575 (W 0.00540513) | · | 🔴 colmat 1.07× slower than `lapack-aocl` |  |
| `gemm/4096x64x64/b1` | 0.770336 ± 0.00134895 (W 0.00130426) | 0.770966 ± 0.00407589 (W 0.0015717) | 0.724638 ± 0.00321086 (W 0.00133854) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.757996 ± 0.00111277 (W 0.00128106) | 0.766726 ± 0.00309659 (W 0.00129528) | 0.921531 ± 0.00255375 (W 0.00414171) | · | 🔵 colmat 1.22× faster than `lapack-aocl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00163 ± 1.73205e-05 (W 1.92354e-05) | 0.00161 ± 5.7735e-06 (W 3.03315e-05) | 0.00167 ± 1.52753e-05 (W 2.44949e-05) | · | · | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0122 ± 9.84886e-05 (W 2.18906e-05) | 0.01222 ± 8.72372e-05 (W 4.35695e-05) | 0.01127 ± 8.96289e-05 (W 4.39568e-05) | · | 🔴 colmat 1.08× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038679 ± 3.21455e-05 (W 3.02853e-05) | 0.038689 ± 7.57188e-05 (W 3.20983e-05) | 0.038679 ± 0.000221133 (W 3.52732e-05) | · | · |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091107 ± 0.000231805 (W 0.00072904) | 0.091007 ± 0.000205264 (W 0.000684666) | 0.091687 ± 5.54106e-05 (W 0.000750447) | · | · |  |
| `gemm/192x192x192/b1` | 0.30578 ± 0.000796576 (W 0.00135684) | 0.30484 ± 0.000805941 (W 0.00104502) | 0.3013 ± 0.000488764 (W 0.000888168) | · | · |  |
| `gemm/256x256x256/b1` | 0.730327 ± 0.00303506 (W 0.00111253) | 0.731487 ± 0.00271912 (W 0.00139849) | 0.719427 ± 0.00199626 (W 0.0014068) | · | · |  |
| `gemm/384x384x384/b1` | 2.42703 ± 0.00367935 (W 0.00164856) | 2.42737 ± 0.00436911 (W 0.00168472) | 2.42436 ± 0.00943968 (W 0.00188621) | · | · |  |
| `gemm/512x512x512/b1` | 5.74343 ± 0.0104896 (W 0.00185793) | 5.73209 ± 0.000716203 (W 0.00205423) | 8.34778 ± 0.257786 (W 1.39403) | · | 🔵 colmat 1.45× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 19.5716 ± 0.0196829 (W 0.0167479) | 19.5459 ± 0.0257815 (W 0.0123257) | 19.6588 ± 0.0426232 (W 0.00971292) | · | · |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.795185 ± 0.00317343 (W 0.00101724) | 0.795405 ± 0.00358219 (W 0.00194402) | 0.680838 ± 0.000391702 (W 0.00106964) | · | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `gemm/4096x16x240/b1` | 0.807865 ± 0.00314928 (W 0.00200301) | 0.799805 ± 0.00131046 (W 0.00382917) | 0.826284 ± 0.00718797 (W 0.00140214) | · | · |  |
| `gemm/4096x64x64/b1` | 0.772586 ± 0.00562157 (W 0.00112135) | 0.764756 ± 0.00783232 (W 0.00103182) | 0.840093 ± 0.00363889 (W 0.00116925) | · | 🔵 colmat 1.09× faster than `lapack-aocl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.768136 ± 0.00366052 (W 0.00109482) | 0.767586 ± 0.000638853 (W 0.00136518) | 0.722427 ± 0.00963995 (W 0.00144265) | · | 🔴 colmat 1.06× slower than `lapack-aocl` |  |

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
- measured binary SHA-256: `33edeeb91b9a3c073a5e32f71b0ab91972ce22bf2737554a0e1282abd1fab417`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor aocl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 1 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-aocl-1t --job-id 4623 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261227T061325Z-p281.5-before-colmat-kernels-aocl-1t/`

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
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 1T: min 2953967 kHz, mean 2976981.948 kHz, median 2976716.5 kHz; max 43.5 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1348 sample(s))
</details>

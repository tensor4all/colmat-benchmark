# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T21:39:41.752140Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `mkl` 2026.2, linked shared, kernel not reported by the vendor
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.60%, worst 34.14% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 46 of 1128 engine cells exceed 5% and carry `!`; median within-process relative SD 0.22%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00097 ± 1e-05 (W 2.94958e-05) | 0.00096 ± 3.05505e-05 (W 3.36155e-05) | 0.00297 ± 5.7735e-06 (W 4.15933e-05) | · | 🔵 colmat 3.06× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00631 ± 4.58258e-05 (W 4.13062e-05) | 0.006309 ± 3.56417e-05 (W 5.11781e-05) | 0.016069 ± 3.21455e-05 (W 4.82214e-05) | · | 🔵 colmat 2.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01987 ± 6.12127e-05 (W 4.81383e-05) | 0.01991 ± 6.16468e-05 (W 5.03518e-05) | 0.041889 ± 4.50925e-05 (W 4.39454e-05) | · | 🔵 colmat 2.11× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047688 ± 6.35085e-05 (W 0.000309261) | 0.048259 ± 0.000231884 (W 0.000622841) | 0.111147 ± 0.000642239 (W 0.000688061) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.160064 ± 0.000235408 (W 0.00118417) | 0.159645 ± 0.000607481 (W 0.00103645) | 0.32027 ± 0.000536302 (W 0.00115902) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.380598 ± 0.000923255 (W 0.00202708) | 0.378628 ± 0.00125109 (W 0.00147047) | 0.805725 ± 0.00193772 (W 0.000885719) | · | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.2542 ± 0.00436059 (W 0.00131122) | 1.25125 ± 0.0021182 (W 0.00103577) | 2.47728 ± 0.00806985 (W 0.00206075) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94623 ± 0.00295986 (W 0.0013093) | 2.94574 ± 0.00446357 (W 0.00165003) | 6.93774 ± 0.0355306 (W 0.0126588) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1118 ± 0.0365393 (W 0.0066839) | 10.0989 ± 0.0487596 (W 0.00581363) | 19.7485 ± 0.0871522 (W 0.178952) | · | 🔵 colmat 1.95× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.532973 ± 0.00344059 (W 0.00146303) | 0.531523 ± 0.00330256 (W 0.00156295) | 0.898251 ± 0.00378699 (W 0.00023584) | · | 🔵 colmat 1.69× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.495334 ± 0.0162313 (W 0.0122311) | 0.502624 ± 0.014928 (W 0.00326857) | 1.13894 ± 0.00498678 (W 0.00930296) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.386278 ± 0.00146936 (W 0.0010912) | 0.387047 ± 0.00290247 (W 0.00152739) | 1.00817 ± 0.00305675 (W 0.00114421) | · | 🔵 colmat 2.61× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.412537 ± 0.00225314 (W 0.00202122) | 0.414667 ± 0.00207755 (W 0.00177354) | 0.836863 ± 0.00158616 (W 0.0014618) | · | 🔵 colmat 2.03× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00098 ± 1e-05 (W 2.52626e-05) | 0.00095 ± 1.1547e-05 (W 3.34694e-05) | 0.00299 ± 5.7735e-06 (W 3.73524e-05) | · | 🔵 colmat 3.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006389 ± 4.0129e-05 (W 3.89641e-05) | 0.006349 ± 3.50761e-05 (W 4.04994e-05) | 0.016059 ± 3.80832e-05 (W 6.61536e-05) | · | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01992 ± 4.72582e-05 (W 4.47023e-05) | 0.019869 ± 0.000133167 (W 5.75604e-05) | 0.041849 ± 2.3094e-05 (W 0.000715357) | · | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047789 ± 0.000106209 (W 8.0971e-05) | 0.047969 ± 0.000107858 (W 0.000635315) | 0.111406 ± 0.000568955 (W 0.000831473) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.159975 ± 0.00042194 (W 0.001277) | 0.160065 ± 0.000908424 (W 0.000940569) | 0.32158 ± 0.00062857 (W 0.000928324) | · | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.378719 ± 0.00371008 (W 0.00168181) | 0.379218 ± 0.00286363 (W 0.00135668) | 0.800285 ± 0.00785275 (W 0.000832484) | · | 🔵 colmat 2.11× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 1.25405 ± 0.00547792 (W 0.00204651) | 1.25542 ± 0.00380331 (W 0.00161091) | 2.47934 ± 0.00156621 (W 0.00141257) | · | 🔵 colmat 1.98× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 2.94154 ± 0.00408927 (W 0.00388549) | 2.94606 ± 0.00873562 (W 0.00120311) | 6.85113 ± 0.0763483 (W 0.00545935) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 10.1165 ± 0.0127708 (W 0.00948806) | 10.1011 ± 0.035553 (W 0.0103345) | 19.9106 ± 0.0337923 (W 0.177763) | · | 🔵 colmat 1.97× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.355378 ± 0.000808874 (W 0.00157809) | 0.356288 ± 0.00185519 (W 0.00122911) | 1.59574 ± 0.00152103 (W 0.00178449) | · | 🔵 colmat 4.49× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.506524 ± 0.00654228 (W 0.0022757) | 0.501984 ± 0.00307449 (W 0.00432206) | 1.11111 ± 0.0306227 (W 0.0307863) | · | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.414707 ± 0.00383606 (W 0.00203543) | 0.416057 ± 0.00196953 (W 0.00149694) | 0.839083 ± 0.00122282 (W 0.00133113) | · | 🔵 colmat 2.02× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.385488 ± 0.00157992 (W 0.00124273) | 0.385328 ± 0.00072404 (W 0.00196724) | 1.00738 ± 0.00580373 (W 0.00114277) | · | 🔵 colmat 2.61× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00331 ± 6.08276e-06 (W 2.44949e-05) | 0.0033 ± 5.7735e-07 (W 3.65677e-05) | 0.00757 ± 4.12351e-05 (W 8.46298e-05) | · | 🔵 colmat 2.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0234 ± 4.67654e-05 (W 4.38543e-05) | 0.023579 ± 0.000141774 (W 5.72294e-05) | 0.054938 ± 0.000590238 (W 0.000911959) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077627 ± 0.000178429 (W 5.13157e-05) | 0.077578 ± 0.000345075 (W 8.78254e-05) | 0.181434 ± 0.000642573 (W 0.00285394) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186844 ± 0.000860174 (W 0.000875617) | 0.186404 ± 0.000745274 (W 0.00113977) | 0.430936 ± 0.00508012 (W 0.00548948) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.61429 ± 0.00381179 (W 0.00148507) | 0.616651 ± 0.0028955 (W 0.00139245) | 1.42908 ± 0.00128777 (W 0.010306) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47346 ± 0.00268043 (W 0.00764066) | 1.47047 ± 0.00493685 (W 0.00410037) | 3.39195 ± 0.0271351 (W 0.0122918) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.8927 ± 0.0267886 (W 0.0066102) | 4.88891 ± 0.0114361 (W 0.00482088) | 11.3333 ± 0.0253977 (W 0.0238894) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5417 ± 0.019169 (W 0.00330145) | 11.5512 ± 0.0603968 (W 0.0136203) | 26.7987 ± 0.138712 (W 0.0647285) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.7492 ± 0.0727948 (W 0.0399649) | 39.7544 ± 0.0556513 (W 0.0588562) | 91.3284 ± 0.140571 (W 0.0688396) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.49821 ± 0.0128436 (W 0.0048922) | 1.50883 ± 0.0118885 (W 0.00728332) | 3.66173 ± 0.0178142 (W 0.005623) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.5979 ± 0.00379648 (W 0.0030271) | 1.59807 ± 0.0030622 (W 0.0030487) | 3.90448 ± 0.0132342 (W 0.035944) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.48496 ± 0.00889478 (W 0.000737679) | 1.48839 ± 0.00471311 (W 0.00220113) | 3.43249 ± 0.00414496 (W 0.00892099) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.51325 ± 0.00632255 (W 0.0020381) | 1.53562 ± 0.00527638 (W 0.00150667) | 3.61532 ± 0.00332688 (W 0.00892236) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.003319 ± 5.50757e-06 (W 3.06301e-05) | 0.00331 ± 1.1547e-05 (W 4.65833e-05) | 0.00751 ± 6.51178e-05 (W 8.6794e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.023389 ± 9.53939e-05 (W 2.84464e-05) | 0.02347 ± 7.95634e-05 (W 4.27458e-05) | 0.054668 ± 0.00117313 (W 0.000665412) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/96x96x96/b1` | 0.077707 ± 0.000197181 (W 9.10676e-05) | 0.077698 ± 0.000108167 (W 0.000799587) | 0.181994 ± 0.000626304 (W 0.00356908) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.186575 ± 0.000359301 (W 0.00111718) | 0.187384 ± 0.00127594 (W 0.00035485) | 0.434576 ± 0.00477294 (W 0.00354364) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.61502 ± 0.00717665 (W 0.00137084) | 0.6163 ± 0.00292124 (W 0.00148848) | 1.43389 ± 0.00142942 (W 0.0103521) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 1.47534 ± 0.00625776 (W 0.00619309) | 1.47469 ± 0.00149304 (W 0.00161121) | 3.41939 ± 0.00496238 (W 0.00937991) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 4.87244 ± 0.0118046 (W 0.00175922) | 4.87335 ± 0.0249597 (W 0.00269503) | 11.3319 ± 0.0329786 (W 0.0279607) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 11.5323 ± 0.0128274 (W 0.0165783) | 11.5629 ± 0.0220116 (W 0.0113583) | 26.9657 ± 0.0177656 (W 0.037284) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 39.7289 ± 0.10586 (W 0.0380781) | 39.7679 ± 0.0684519 (W 0.0497194) | 91.2284 ± 0.0245343 (W 0.0725855) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 1.35312 ± 0.00127838 (W 0.00209276) | 1.35474 ± 0.00187891 (W 0.00151347) | 3.49704 ± 0.00730347 (W 0.00676202) | · | 🔵 colmat 2.58× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 1.59884 ± 0.0056795 (W 0.00309118) | 1.60085 ± 0.0178586 (W 0.00446511) | 3.88899 ± 0.00933239 (W 0.0352464) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 1.5202 ± 0.00652526 (W 0.00252325) | 1.51725 ± 0.00883998 (W 0.00183136) | 3.71639 ± 0.00171213 (W 0.0113364) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 1.48756 ± 0.00115578 (W 0.00122402) | 1.48863 ± 0.00337355 (W 0.00115845) | 3.4376 ± 0.00559113 (W 0.00711231) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00057 ± 1e-05 (W 2.16795e-05) | 0.00053 ± 1.1547e-05 (W 3.64692e-05) | 0.00116 ± 1.1547e-05 (W 4.65833e-05) | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.91 of the difference) | 🔵 colmat 2.04× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00308 ± 3.95011e-05 (W 3.22986e-05) | 0.00305 ± 5.7735e-06 (W 2.54951e-05) | 0.00752 ± 4.56107e-05 (W 0.000105826) | · | 🔵 colmat 2.44× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00985 ± 1.52753e-05 (W 2.98865e-05) | 0.00981 ± 2.28108e-05 (W 4.06731e-05) | 0.023919 ± 0.000455082 (W 0.000325099) | · | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024579 ± 7.86787e-05 (W 0.000179411) | 0.02459 ± 0.000170588 (W 0.000157826) | 0.056108 ± 0.000828903 (W 0.000729198) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077637 ± 0.000133043 (W 0.000677856) | 0.077728 ± 0.000153948 (W 9.80678e-05) | 0.180544 ± 0.00227364 (W 0.00264593) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.186634 ± 0.000406735 (W 0.00128534) | 0.186514 ± 0.000525506 (W 0.00122049) | 0.431016 ± 0.00435901 (W 0.00262217) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.618991 ± 0.00289255 (W 0.00194954) | 0.62044 ± 0.00201227 (W 0.00126631) | 1.42779 ± 0.00194131 (W 0.00329074) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.45853 ± 0.00466282 (W 0.00169051) | 1.46117 ± 0.00425385 (W 0.00160391) | 3.36646 ± 0.010797 (W 0.00675294) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.0606 ± 0.0629667 (W 0.00638894) | 5.06109 ± 0.0489203 (W 0.00582276) | 11.2904 ± 0.0356102 (W 0.0209016) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.234582 ± 0.00149512 (W 0.00127779) | 0.233013 ± 0.00622304 (W 0.000961874) | 0.484925 ± 0.000260001 (W 0.00113995) | · | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.192693 ± 0.00964616 (W 0.00143292) | 0.200543 ± 0.00726642 (W 0.00159681) | 0.443686 ± 0.00122517 (W 0.00210967) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.184204 ± 0.000697591 (W 0.00117324) | 0.184674 ± 0.000898128 (W 0.00158297) | 0.456705 ± 0.00270308 (W 0.00229102) | · | 🔵 colmat 2.48× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.209523 ± 0.0105727 (W 0.00200902) | 0.206703 ± 0.000742527 (W 0.0011268) | 0.525833 ± 0.00155005 (W 0.00208091) | · | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00056 ± 1e-05 (W 2.82843e-05) | 0.00055 ± 2.64575e-05 (W 3.28634e-05) | 0.00115 ± 1.73205e-05 (W 3.63208e-05) | · | 🔵 colmat 2.05× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00306 ± 1.52753e-05 (W 2.8464e-05) | 0.00304 ± 1.52753e-05 (W 2.56944e-05) | 0.00744 ± 6.60076e-05 (W 0.00012285) | · | 🔵 colmat 2.43× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00982 ± 1.57162e-05 (W 2.82719e-05) | 0.00985 ± 3.05505e-05 (W 3.89782e-05) | 0.023689 ± 0.000247588 (W 0.000261536) | · | 🔵 colmat 2.41× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.024509 ± 6.20511e-05 (W 9.01343e-05) | 0.024559 ± 0.000160032 (W 0.000120512) | 0.055168 ± 0.000276171 (W 0.000943728) | · | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.077737 ± 0.000181274 (W 0.000126104) | 0.077537 ± 0.000309565 (W 0.000134575) | 0.184854 ± 0.00222854 (W 0.00279884) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.185654 ± 0.000402865 (W 0.00139889) | 0.185794 ± 0.000212211 (W 0.00104562) | 0.430487 ± 0.00154045 (W 0.00328619) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.621889 ± 0.00240013 (W 0.00191795) | 0.622229 ± 0.00172567 (W 0.00183438) | 1.42599 ± 0.00284904 (W 0.00836838) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.46213 ± 0.0031097 (W 0.00103698) | 1.46108 ± 0.00117119 (W 0.00134817) | 3.38684 ± 0.0121049 (W 0.0142153) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.08312 ± 0.0279069 (W 0.0119775) | 4.98349 ± 0.0574175 (W 0.00490704) | 11.2742 ± 0.00866566 (W 0.0253712) | · | 🔵 colmat 2.22× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.335609 ± 0.000896532 (W 0.00136673) | 0.33523 ± 0.0011594 (W 0.00101063) | 0.512964 ± 0.00070812 (W 0.0021695) | · | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.216883 ± 0.000722657 (W 0.00126763) | 0.217283 ± 0.000209523 (W 0.00141364) | 0.93777 ± 0.00761059 (W 0.00919324) | · | 🔵 colmat 4.32× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.205134 ± 0.00268918 (W 0.00129354) | 0.205234 ± 0.000826892 (W 0.00131661) | 0.525383 ± 0.00195318 (W 0.00192157) | · | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.185774 ± 0.00243808 (W 0.000936312) | 0.188014 ± 0.0011898 (W 0.00138634) | 0.453176 ± 0.000459768 (W 0.00161474) | · | 🔵 colmat 2.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00164 ± 5.7735e-06 (W 2.28035e-05) | 0.00162 ± 5.7735e-06 (W 3.73791e-05) | 0.0037 ± 2.08167e-05 (W 4.70234e-05) | · | 🔵 colmat 2.26× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01228 ± 2.51661e-05 (W 2.58128e-05) | 0.01223 ± 1.70392e-05 (W 3.73269e-05) | 0.028359 ± 0.000646632 (W 0.000648766) | · | 🔵 colmat 2.31× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038779 ± 3.60555e-05 (W 3.64692e-05) | 0.038709 ± 5.2915e-05 (W 4.87873e-05) | 0.089487 ± 0.000840113 (W 0.00166815) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091157 ± 0.00043501 (W 0.000115195) | 0.091228 ± 0.000274567 (W 0.00115025) | 0.211233 ± 0.00047297 (W 0.00285145) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.305241 ± 0.000708974 (W 0.00105652) | 0.30574 ± 0.000106397 (W 0.00147102) | 0.718577 ± 0.00105373 (W 0.00781784) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.730815 ± 0.00091645 (W 0.001357) | 0.730667 ± 0.00206063 (W 0.00114367) | 1.6977 ± 0.00215542 (W 0.00465622) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.43985 ± 0.0200176 (W 0.00318383) | 2.43472 ± 0.00534803 (W 0.00921585) | 5.6323 ± 0.00804501 (W 0.0239199) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.73668 ± 0.00663943 (W 0.00351184) | 5.73929 ± 0.0101165 (W 0.00617694) | 13.477 ± 0.0241849 (W 0.011955) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.6512 ± 0.0650391 (W 0.0182136) | 19.5933 ± 0.0569286 (W 0.0100215) | 45.0893 ± 0.0562289 (W 0.0498347) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.761856 ± 0.00354968 (W 0.00151241) | 0.759666 ± 0.00389674 (W 0.00166538) | 1.74357 ± 0.0127248 (W 0.00352881) | · | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.799915 ± 0.00172005 (W 0.00272339) | 0.799725 ± 0.0180633 (W 0.00135065) | 1.95918 ± 0.00626357 (W 0.00915177) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.769935 ± 0.00168957 (W 0.00118825) | 0.770245 ± 0.00141725 (W 0.00117323) | 1.72685 ± 0.0025326 (W 0.00283944) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.767246 ± 0.00472548 (W 0.0011082) | 0.760856 ± 0.00299517 (W 0.0013471) | 1.86248 ± 0.000714507 (W 0.00635553) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001659 ± 1.12694e-05 (W 2.87785e-05) | 0.00161 ± 2.3094e-05 (W 2.88097e-05) | 0.0037 ± 1.52753e-05 (W 4.81664e-05) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01225 ± 2.08167e-05 (W 2.6857e-05) | 0.01226 ± 2.08167e-05 (W 4.98728e-05) | 0.027309 ± 7.76745e-05 (W 0.00161631) | · | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.038779 ± 7.63763e-05 (W 4.19798e-05) | 0.038729 ± 8.0829e-05 (W 6.19459e-05) | 0.091227 ± 0.00108583 (W 0.00124518) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |

### gemm, gemm-mid

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.091317 ± 0.000260064 (W 0.000102078) | 0.091047 ± 9.07377e-05 (W 0.001261) | 0.214013 ± 0.00257003 (W 0.00371005) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/192x192x192/b1` | 0.30604 ± 0.000276551 (W 0.00127439) | 0.30621 ± 0.000356978 (W 0.00127629) | 0.712417 ± 0.00190559 (W 0.00662796) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.729766 ± 0.00110615 (W 0.00117065) | 0.729577 ± 0.00282927 (W 0.00121805) | 1.69734 ± 0.0108097 (W 0.00514991) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 2.44081 ± 0.0150178 (W 0.00231896) | 2.4347 ± 0.00439677 (W 0.00173897) | 5.63576 ± 0.0140435 (W 0.0170837) | · | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 5.74313 ± 0.00358545 (W 0.0112997) | 5.73231 ± 0.0114554 (W 0.00904813) | 13.4663 ± 0.029947 (W 0.0315089) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 19.5996 ± 0.0966606 (W 0.0238237) | 19.5953 ± 0.0347283 (W 0.0222389) | 45.0519 ± 0.0940022 (W 0.0498335) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.798095 ± 0.00148823 (W 0.00147086) | 0.796935 ± 0.000360694 (W 0.00130606) | 1.76541 ± 0.0015742 (W 0.00367837) | · | 🔵 colmat 2.21× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.796245 ± 0.00844895 (W 0.00168289) | 0.797684 ± 0.00505189 (W 0.00429642) | 1.88438 ± 0.00677258 (W 0.0487986) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.765925 ± 0.00503109 (W 0.00115363) | 0.759146 ± 0.00786314 (W 0.00153887) | 1.86022 ± 0.00299272 (W 0.00555912) | · | 🔵 colmat 2.43× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.772555 ± 0.00605047 (W 0.00865473) | 0.769455 ± 0.00220837 (W 0.00124143) | 1.7247 ± 0.00287879 (W 0.00754312) | · | 🔵 colmat 2.23× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.180724 ± 0.00129809 (W 0.000932566) | 0.559162 ± 0.00955491 (W 0.00388781) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.190034 ± 0.00438375 (W 0.00116221) | 0.286221 ± 0.000140119 (W 0.00287933) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.58611 ± 0.0146274 (W 0.0160623) | 24.6071 ± 0.0969544 (W 0.0226454) | - | 🔵 colmat 4.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 5.85283 ± 0.00979025 (W 0.0434134) | 10.0794 ± 0.0133492 (W 0.0138851) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.07618 ± 0.0321286 (W 0.00362822) | 70.1088 ± 0.672964 (W 0.16815) | - | 🔵 colmat 13.81× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 8.08226 ± 0.0343038 (W 0.0688948) | 12.5218 ± 0.196653 (W 0.0167802) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.161735 ± 0.00104543 (W 0.00105663) | 2.08806 ± 0.00409239 (W 0.0119737) | - | 🔵 colmat 12.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.248742 ± 0.0014585 (W 0.00145487) | 0.31673 ± 0.0025568 (W 0.00215812) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.588061 ± 0.00769703 (W 0.00152439) | 0.796924 ± 0.000665928 (W 0.00332993) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.494504 ± 0.0010434 (W 0.00176738) | 0.545142 ± 0.000574726 (W 0.00876229) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.7577 ± 0.130089 (W 0.0884084) | 56.4517 ± 0.0146452 (W 0.0293914) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 29.0299 ± 0.17624 (W 0.443499) | 33.8929 ± 0.126699 (W 0.0351057) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 29.2887 ± 0.0247586 (W 0.0228626) | 30.9346 ± 0.0714749 (W 0.0411516) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 34.1064 ± 0.701455 (W 0.400008) | 46.7068 ± 0.427499 (W 0.0688132) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.442836 ± 0.00148689 (W 0.00156632) | 0.507324 ± 0.000702565 (W 0.00164619) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.791305 ± 0.00157662 (W 0.00197863) | 0.826215 ± 0.00813258 (W 0.00219299) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.510034 ± 0.000862786 (W 0.0022225) | 1.16588 ± 0.00198159 (W 0.00192185) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 13.3708 ± 0.0359641 (W 0.0375032) | 46.8289 ± 0.0602539 (W 0.0359511) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 12.4848 ± 0.700076 (W 0.0191841) | 12.2651 ± 0.0426151 (W 0.0183488) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.562672 ± 0.00376594 (W 0.00421561) | 0.567722 ± 0.00102377 (W 0.00388209) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.746486 ± 0.00757503 (W 0.00226172) | 1.37737 ± 0.0069688 (W 0.00330475) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.830004 ± 0.00590116 (W 0.00232743) | 0.93419 ± 0.00765707 (W 0.00297027) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 26.967 ± 0.0799054 (W 0.115287) | 60.2926 ± 0.17201 (W 1.04654) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 27.6792 ± 0.147851 (W 0.0468928) | 31.5943 ± 0.0643165 (W 0.03668) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 13.8081 ± 0.49601 (W 0.0284905) | 12.8879 ± 0.0880039 (W 0.0115321) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.1793 ± 0.157362 (W 0.22533) | 16.0169 ± 0.102338 (W 0.0190541) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.581802 ± 0.000711899 (W 0.00451097) | 0.586981 ± 0.00537368 (W 0.003223) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.372308 ± 0.00214267 (W 0.00133396) | 0.454016 ± 0.00323655 (W 0.0024481) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.60855 ± 0.00321064 (W 0.00524451) | 0.894501 ± 0.00208501 (W 0.00312152) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.60993 ± 0.0029398 (W 0.00566774) | 0.89396 ± 0.000597942 (W 0.00394208) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.9875 ± 0.0262827 (W 0.018786) | 23.6355 ± 0.0282678 (W 0.0357236) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 19.0218 ± 0.0341064 (W 0.0113553) | 23.6143 ± 0.0468312 (W 0.0182314) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.8502 ± 0.00553896 (W 0.021814) | 19.5424 ± 0.0249634 (W 0.0133449) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 14.9029 ± 0.0334883 (W 0.0223877) | 19.5124 ± 0.00966368 (W 0.0154643) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.555963 ± 0.00320997 (W 0.00522573) | 0.844394 ± 0.00117001 (W 0.000974938) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.553183 ± 0.00124134 (W 0.0020348) | 0.846154 ± 0.00151545 (W 0.00169568) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.10057 ± 0.00209475 (W 0.00430247) | 1.39841 ± 0.00453483 (W 0.00236142) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.11068 ± 0.0120859 (W 0.00593285) | 1.40374 ± 0.00406592 (W 0.00252934) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 36.242 ± 0.0288313 (W 0.0316969) | 39.662 ± 0.0434868 (W 0.0366583) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.3458 ± 0.077636 (W 0.0277448) | 39.8245 ± 0.0560563 (W 0.0520258) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 32.1316 ± 0.114634 (W 0.043242) | 35.7427 ± 0.0300625 (W 0.0452249) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 32.1512 ± 0.0143219 (W 0.0283331) | 35.8531 ± 0.121914 (W 0.0195073) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.03527 ± 0.00279957 (W 0.00210222) | 1.3617 ± 0.00313809 (W 0.00259936) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.03722 ± 0.00180216 (W 0.00280565) | 1.37032 ± 0.00395005 (W 0.00226096) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.225003 ± 0.000600694 (W 0.00237411) | 0.221183 ± 0.000799556 (W 0.00224654) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.223233 ± 0.000885381 (W 0.00329771) | 0.222753 ± 0.00190077 (W 0.00195037) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 13.4226 ± 0.0184574 (W 0.0224017) | 13.1887 ± 0.341179 (W 0.476484) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 13.3753 ± 0.043728 (W 0.0294564) | 13.136 ± 0.800074 (W 0.0728611) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.122306 ± 0.00017673 (W 0.000470797) | 0.216673 ± 0.000853366 (W 0.00186635) | 0.164395 ± 0.000513258 (W 0.000833864) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128556 ± 0.000796806 (W 0.000834614) | 0.225203 ± 0.00136963 (W 0.00190821) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.47449 ± 0.0283007 (W 0.00479873) | 5.82361 ± 0.0206381 (W 0.0126054) | 7.19418 ± 0.010829 (W 0.00475585) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 4.50948 ± 0.015983 (W 0.00409409) | 5.93375 ± 0.024788 (W 0.0137088) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.63882 ± 0.0107217 (W 0.0277143) | 7.23658 ± 0.00925766 (W 0.0120478) | 11.9338 ± 0.0175566 (W 0.0235504) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.78887 ± 0.00663484 (W 0.0231327) | 6.24972 ± 0.0176419 (W 0.00987082) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.179485 ± 0.0012729 (W 0.00134062) | 0.171875 ± 0.000817099 (W 0.00154392) | 0.283041 ± 0.00049085 (W 0.00111606) | · | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.185514 ± 0.000731118 (W 0.00100647) | 0.180144 ± 0.00200929 (W 0.00120333) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.471185 ± 0.000920887 (W 0.00111497) | 0.524803 ± 0.00456143 (W 0.00879319) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.437776 ± 0.00730348 (W 0.00278023) | 0.485474 ± 0.00228408 (W 0.00189354) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 29.6759 ± 0.10649 (W 0.0457311) | 30.8919 ± 0.0575241 (W 0.0497443) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 26.7555 ± 0.0496307 (W 0.01718) | 27.7724 ± 0.0672467 (W 0.0290682) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 36.5531 ± 0.125499 (W 0.0849771) | 47.3042 ± 1.76151 (W 0.0458976) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 31.6764 ± 0.132517 (W 0.24316) | 40.6576 ± 2.52345 (W 0.0346795) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.768046 ± 0.0605798 (W 0.00109194) | 0.734386 ± 0.00841037 (W 0.00152807) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.736827 ± 0.0029003 (W 0.00137307) | 0.689868 ± 0.000247588 (W 0.0034045) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.370848 ± 0.00137128 (W 0.00230527) | 0.434637 ± 0.00241727 (W 0.00147843) | 0.482045 ± 0.00534456 (W 0.00177288) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 10.6608 ± 0.0198355 (W 0.0090973) | 11.1298 ± 0.0229576 (W 0.0104811) | 18.3755 ± 0.034454 (W 0.00849208) | · | 🔵 colmat 1.72× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 9.9955 ± 0.0176153 (W 0.0131702) | 9.90596 ± 0.0619378 (W 0.0103956) | 34.3362 ± 0.132594 (W 0.0423587) | · | 🔵 colmat 3.44× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.285991 ± 0.00185689 (W 0.00142332) | 0.272771 ± 0.000784602 (W 0.00113746) | 0.780385 ± 0.00476583 (W 0.00205648) | · | 🔵 colmat 2.73× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.611691 ± 0.00231971 (W 0.00144244) | 0.664039 ± 0.00242792 (W 0.00191895) | 1.18642 ± 0.0051704 (W 0.00922682) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.772616 ± 0.000899995 (W 0.00276797) | 0.870392 ± 0.00197477 (W 0.00252024) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 23.5524 ± 0.0230802 (W 0.0404243) | 24.0589 ± 0.0456787 (W 0.0214969) | 48.9656 ± 0.224189 (W 0.0517717) | · | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 26.2675 ± 0.0159025 (W 0.0394382) | 27.2906 ± 0.0312925 (W 0.0328536) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 10.6128 ± 0.041001 (W 0.0157453) | 10.4211 ± 0.0701854 (W 0.0100768) | 36.6872 ± 0.0728803 (W 0.0473709) | · | 🔵 colmat 3.46× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 10.987 ± 0.0173354 (W 0.0239714) | 10.5154 ± 0.251537 (W 0.0165835) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.302261 ± 0.00023567 (W 0.00225104) | 0.292901 ± 0.00165186 (W 0.00102782) | 0.846794 ± 0.00812627 (W 0.00147229) | · | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.30985 ± 0.000708731 (W 0.00124356) | 0.300901 ± 0.00120327 (W 0.00144217) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.553981 ± 0.00308786 (W 0.0041127) | 0.833193 ± 0.00182651 (W 0.00194999) | 0.776645 ± 0.000922871 (W 0.00193711) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.552253 ± 0.00369029 (W 0.00361361) | 0.833682 ± 0.00401548 (W 0.00155413) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 14.8239 ± 0.0281606 (W 0.0133801) | 19.5606 ± 0.0376922 (W 0.0215447) | 25.8677 ± 0.0627572 (W 0.0297719) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.8273 ± 0.0243106 (W 0.0221102) | 19.5015 ± 0.0213915 (W 0.0229607) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.9053 ± 0.0259406 (W 0.0176539) | 23.6601 ± 0.0181479 (W 0.0293835) | 103.18 ± 0.259653 (W 0.0719007) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 5.46× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.9213 ± 0.0293276 (W 0.0249186) | 23.6959 ± 0.0304516 (W 0.0317645) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.603791 ± 0.00114931 (W 0.0053864) | 0.886932 ± 0.00354084 (W 0.00251074) | 1.63351 ± 0.00119935 (W 0.00389829) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.605361 ± 0.00310859 (W 0.0064306) | 0.888152 ± 0.00227496 (W 0.00319531) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.04562 ± 0.00602695 (W 0.00255862) | 1.36658 ± 0.00205352 (W 0.00172078) | 1.80816 ± 0.00209777 (W 0.00391178) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.05006 ± 0.00409621 (W 0.00232161) | 1.37541 ± 0.00322808 (W 0.00234477) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 32.1329 ± 0.0412102 (W 0.0253323) | 35.7812 ± 0.0462483 (W 0.0520269) | 72.5642 ± 0.444782 (W 0.090284) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 32.2622 ± 0.0586625 (W 0.0302827) | 35.9151 ± 0.0579475 (W 0.0435919) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 36.1373 ± 0.0174123 (W 0.0396342) | 39.6561 ± 0.0126891 (W 0.038272) | 142.975 ± 0.207931 (W 0.115045) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 3.96× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.2837 ± 0.00316997 (W 0.0328232) | 39.7848 ± 0.0537211 (W 0.0441524) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.08898 ± 0.00175543 (W 0.00240214) | 1.40924 ± 0.0013391 (W 0.00249807) | 2.59321 ± 0.0191493 (W 0.00541079) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.09432 ± 0.00305381 (W 0.00375836) | 1.41168 ± 0.00325132 (W 0.00209326) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.238172 ± 0.000460066 (W 0.00142414) | 0.237732 ± 0.00126611 (W 0.00141918) | 0.567861 ± 0.00829203 (W 0.00232625) | · | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.240313 ± 0.000838135 (W 0.00099169) | 0.241242 ± 0.000746137 (W 0.00157541) | 0.698968 ± 0.00119009 (W 0.00289419) | · | 🔵 colmat 2.91× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.8248 ± 0.00432735 (W 0.0351729) | 12.7824 ± 0.0440117 (W 0.0299974) | 27.8294 ± 0.132787 (W 0.0338825) | · | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.8313 ± 0.0294394 (W 0.0221396) | 12.7768 ± 0.0176324 (W 0.0145993) | 30.4578 ± 0.324309 (W 0.0340047) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.446417 ± 0.000819081 (W 0.00229418) | 0.9505 ± 0.0265617 (W 0.0113615) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.483505 ± 0.000898132 (W 0.00228404) | 0.563411 ± 0.00336835 (W 0.00282763) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 18.0149 ± 0.0874698 (W 0.0169789) | 50.3106 ± 0.200973 (W 0.0649224) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 19.7863 ± 0.0270212 (W 0.0505194) | 26.3799 ± 0.252331 (W 0.0234644) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.2421 ± 0.0268431 (W 0.0242289) | 82.0398 ± 0.93919 (W 0.0750952) | - | 🔵 colmat 5.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 21.0851 ± 0.401378 (W 0.0546002) | 22.8974 ± 2.28976 (W 0.0544041) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.449386 ± 0.00138839 (W 0.00137424) | 2.39997 ± 0.01682 (W 0.00926585) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.537842 ± 0.000686715 (W 0.00189132) | 0.567852 ± 0.000882175 (W 0.00182912) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.2365 ± 0.00388125 (W 0.00221507) | 1.86202 ± 0.0151847 (W 0.0126312) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.15198 ± 0.000891744 (W 0.00139161) | 1.17547 ± 0.00373758 (W 0.00196325) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 69.705 ± 0.32857 (W 0.102541) | 111.651 ± 2.3834 (W 0.200804) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 66.825 ± 0.0577941 (W 0.0301232) | 77.7535 ± 2.92653 (W 0.0720536) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 66.7426 ± 0.196805 (W 0.128255) | 67.248 ± 0.196619 (W 0.138425) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 78.88 ± 0.431353 (W 0.125854) | 96.8005 ± 1.37316 (W 0.156844) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.00894 ± 0.00518569 (W 0.00137897) | 1.07091 ± 0.00399739 (W 0.0015627) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.40107 ± 0.0151068 (W 0.00357556) | 1.57963 ± 0.048545 (W 0.00883304) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 1.18653 ± 0.00496352 (W 0.00573144) | 2.23007 ± 0.0272709 (W 0.0130439) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 40.2747 ± 0.0166655 (W 0.0875998) | 95.1691 ± 0.590444 (W 2.32643) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 37.4756 ± 0.331332 (W 0.0208746) | 38.0977 ± 0.10905 (W 0.0325905) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 1.22352 ± 0.0212395 (W 0.00288608) | 1.26202 ± 0.00506824 (W 0.00387796) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 2.01628 ± 0.00455871 (W 0.00248191) | 3.03976 ± 0.103867 (W 0.00943802) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.27284 ± 0.000957476 (W 0.00360614) | 2.43614 ± 0.0100763 (W 0.00275452) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 95.9657 ± 0.0478291 (W 0.722271) | 160.275 ± 1.24271 (W 0.523658) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 92.7952 ± 0.300299 (W 0.244375) | 101.364 ± 0.213605 (W 0.445397) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 39.5455 ± 0.182187 (W 0.0354403) | 40.4568 ± 0.247641 (W 0.0460586) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 40.3235 ± 0.10742 (W 0.115252) | 43.6055 ± 0.178244 (W 0.0416545) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.29656 ± 0.020285 (W 0.00210342) | 1.32124 ± 0.0050121 (W 0.00229977) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 1.15307 ± 0.00674578 (W 0.00196226) | 1.20252 ± 0.00448697 (W 0.00210987) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.32619 ± 0.0120778 (W 0.00248768) | 1.63281 ± 0.00291187 (W 0.0030669) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.33318 ± 0.00991318 (W 0.00320065) | 1.62694 ± 0.00285229 (W 0.00245144) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 55.1031 ± 0.0426749 (W 0.0855154) | 56.672 ± 0.162315 (W 0.0551691) | - | · | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 50.3912 ± 2.75054 (W 0.0558581) | 60.7412 ± 2.45159 (W 0.119307) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 42.0186 ± 0.0432164 (W 0.0856375) | 47.5206 ± 0.286181 (W 0.0516915) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 41.9295 ± 0.203908 (W 0.0622055) | 47.4862 ± 0.0450807 (W 0.0275894) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.25718 ± 0.00556367 (W 0.00240701) | 1.54516 ± 0.00190191 (W 0.00355318) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.24373 ± 0.0143377 (W 0.00246679) | 1.55326 ± 0.0121873 (W 0.00267345) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.50602 ± 0.0027183 (W 0.00198965) | 2.87427 ± 0.0119937 (W 0.0020873) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.51728 ± 0.0111138 (W 0.00236896) | 2.86978 ± 0.00593789 (W 0.00480332) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 107.295 ± 0.222617 (W 0.130195) | 111.998 ± 0.429341 (W 0.098264) | - | · | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 107.548 ± 2.84305 (W 0.0727766) | 112.747 ± 0.268334 (W 0.0958312) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 99.1611 ± 0.0747379 (W 0.0640647) | 103.536 ± 0.0987039 (W 0.0557651) | - | · | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 99.1534 ± 0.206853 (W 0.116901) | 103.791 ± 0.187775 (W 0.0972107) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.43988 ± 0.00583252 (W 0.00277585) | 2.80502 ± 0.00239764 (W 0.00328081) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.44942 ± 0.0116023 (W 0.00227324) | 2.81347 ± 0.00620244 (W 0.00149799) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.772366 ± 0.00220572 (W 0.00106577) | 0.803835 ± 0.0148013 (W 0.00484947) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.773186 ± 0.00154269 (W 0.000824612) | 0.808265 ± 0.00403836 (W 0.00293744) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 49.3127 ± 0.10064 (W 0.0600812) | 48.775 ± 0.0944254 (W 0.0608224) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 49.3901 ± 0.0558551 (W 0.0535642) | 48.7616 ± 0.107164 (W 0.0288655) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.387538 ± 0.00379027 (W 0.00154247) | 0.463315 ± 0.00090356 (W 0.0011289) | 0.618161 ± 0.0107068 (W 0.00120857) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.408777 ± 0.00712677 (W 0.00275662) | 0.482464 ± 0.000161298 (W 0.00104483) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 15.4564 ± 0.0205729 (W 0.0114017) | 16.6505 ± 0.0613223 (W 0.0365785) | 31.1186 ± 0.0299316 (W 0.0803885) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 15.7261 ± 0.0590736 (W 0.0474853) | 16.913 ± 0.0809642 (W 0.0339371) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 16.9623 ± 0.00424679 (W 0.0344846) | 17.9313 ± 0.066266 (W 0.0137428) | 46.5244 ± 0.022346 (W 0.0326342) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 17.2062 ± 0.0232994 (W 0.0178704) | 17.0074 ± 0.0832984 (W 0.0219605) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.446346 ± 0.00124235 (W 0.00141548) | 0.441756 ± 0.00173246 (W 0.00138415) | 1.33936 ± 0.00199311 (W 0.00221516) | · | 🔵 colmat 3.00× faster than `lapack-mkl` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.465566 ± 0.0015119 (W 0.00150342) | 0.461055 ± 0.00105276 (W 0.00114399) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.07185 ± 0.00378801 (W 0.0013559) | 1.10212 ± 0.00373864 (W 0.00200483) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.07479 ± 0.00169001 (W 0.00116726) | 1.09796 ± 0.000998937 (W 0.00243884) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 67.2648 ± 0.0974076 (W 0.105177) | 66.9474 ± 0.338214 (W 0.0583106) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 63.6743 ± 0.101758 (W 0.0555803) | 64.2286 ± 0.234179 (W 0.0536369) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 80.3604 ± 1.15714 (W 0.0522112) | 98.2013 ± 0.984421 (W 0.10054) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 75.4876 ± 0.152155 (W 0.149877) | 91.5489 ± 1.15681 (W 0.114252) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.36239 ± 0.00778189 (W 0.00162559) | 1.53867 ± 0.0252895 (W 0.00516012) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.32084 ± 0.00420849 (W 0.00296138) | 1.49294 ± 0.0132498 (W 0.00711676) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.998208 ± 0.0122289 (W 0.00150941) | 1.09526 ± 0.0112475 (W 0.00184091) | 1.46598 ± 0.000768098 (W 0.00378195) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 33.9212 ± 0.0337728 (W 0.00900188) | 34.9793 ± 0.0343271 (W 0.0279754) | 65.2708 ± 0.110375 (W 0.0587226) | · | 🔵 colmat 1.92× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 34.8671 ± 0.0370869 (W 0.0192447) | 35.4576 ± 0.187346 (W 0.0253446) | 96.476 ± 0.199152 (W 0.405733) | · | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `qr_factor/64x1024/b1` | 0.995319 ± 0.00510293 (W 0.00191139) | 1.01499 ± 0.000885622 (W 0.00249618) | 2.19955 ± 0.00314434 (W 0.00266666) | · | 🔵 colmat 2.21× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.83677 ± 0.0121228 (W 0.00185285) | 1.93709 ± 0.00536437 (W 0.00183611) | 3.74871 ± 0.0104192 (W 0.00585377) | 🔵 colmat 1.05× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 2.21046 ± 0.0187281 (W 0.00275841) | 2.3618 ± 0.00785298 (W 0.00358925) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 83.3718 ± 0.337212 (W 0.0609609) | 85.1342 ± 0.360259 (W 0.349252) | 183.493 ± 3.01447 (W 0.0730573) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 90.3256 ± 0.131753 (W 0.141355) | 92.0853 ± 0.414107 (W 0.161153) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 36.9677 ± 0.038976 (W 0.023741) | 37.5268 ± 0.123219 (W 0.0887417) | 102.734 ± 0.329535 (W 0.169599) | · | 🔵 colmat 2.78× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 37.0098 ± 0.0423282 (W 0.093721) | 37.5014 ± 0.0811696 (W 0.0307187) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 1.0609 ± 0.00258561 (W 0.00133975) | 1.07239 ± 0.00497684 (W 0.00143872) | 2.38022 ± 0.0137036 (W 0.00247079) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 1.07569 ± 0.00164229 (W 0.00162573) | 1.08861 ± 0.00220817 (W 0.00122872) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.2539 ± 0.0108558 (W 0.00191619) | 1.57738 ± 0.00845387 (W 0.00182081) | 2.4015 ± 0.0491911 (W 0.00218195) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.25085 ± 0.0168043 (W 0.00223138) | 1.56075 ± 0.00601863 (W 0.00206298) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 42.0322 ± 0.17116 (W 0.0589594) | 47.5661 ± 0.116859 (W 0.0807441) | 90.7204 ± 0.100499 (W 0.114161) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 41.9351 ± 0.0833409 (W 0.0448543) | 47.5047 ± 0.148336 (W 0.080661) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 50.2386 ± 2.76898 (W 0.0854353) | 56.608 ± 0.218564 (W 0.1119) | 136.582 ± 0.763593 (W 0.491467) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.75 of the difference) | 🔵 colmat 2.72× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 55.0787 ± 0.0279689 (W 0.0894485) | 56.7696 ± 2.50694 (W 0.0470633) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.32233 ± 0.0026194 (W 0.011049) | 1.62855 ± 0.00316974 (W 0.00792526) | 3.54577 ± 0.0261913 (W 0.00640185) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.32602 ± 0.0157794 (W 0.00373887) | 1.62765 ± 0.00312667 (W 0.00146412) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 2.4279 ± 0.0127528 (W 0.00332827) | 2.80715 ± 0.0111797 (W 0.00262207) | 5.58101 ± 0.0134863 (W 0.00608144) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.4461 ± 0.0118307 (W 0.00393416) | 2.79885 ± 0.00718976 (W 0.00204274) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 98.8498 ± 0.217861 (W 0.10247) | 103.423 ± 0.212042 (W 0.0792319) | 230.96 ± 1.96997 (W 0.619453) | · | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 98.7456 ± 0.0373696 (W 0.104179) | 103.615 ± 0.176116 (W 0.0741381) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 107.636 ± 0.264535 (W 0.0967721) | 112.431 ± 0.267295 (W 0.164643) | 366.033 ± 1.71176 (W 1.29512) | · | 🔵 colmat 3.40× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 107.481 ± 0.0823171 (W 0.0420561) | 112.687 ± 0.11289 (W 0.151582) | - | · | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.55672 ± 0.0218141 (W 0.00312353) | 2.87671 ± 0.003 (W 0.00253147) | 7.84864 ± 0.105395 (W 0.0105444) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.54092 ± 0.0341495 (W 0.00245176) | 2.88288 ± 0.0176195 (W 0.00304331) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.830534 ± 0.0179145 (W 0.00125824) | 0.814234 ± 0.00645105 (W 0.000784597) | 1.88859 ± 0.00595391 (W 0.00823419) | · | 🔵 colmat 2.27× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.832954 ± 0.0197672 (W 0.00191829) | 0.827204 ± 0.0142569 (W 0.00120102) | 2.26376 ± 0.00439118 (W 0.00380551) | · | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 48.8345 ± 0.0567182 (W 0.0488374) | 48.738 ± 0.0349469 (W 0.0674491) | 115.222 ± 2.88441 (W 0.0866001) | · | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 48.8384 ± 0.0559083 (W 0.0687918) | 48.9335 ± 0.0745099 (W 0.0281072) | 119.644 ± 0.127358 (W 0.0696386) | · | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.187324 ± 0.000654319 (W 0.00155819) | 0.508874 ± 0.00811212 (W 0.00339763) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.158015 ± 0.00267131 (W 0.001101) | 0.187594 ± 0.000695565 (W 0.0038375) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.76309 ± 0.00818585 (W 0.00370466) | 17.1246 ± 0.0745516 (W 0.0175739) | - | 🔵 colmat 4.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.94713 ± 0.0191628 (W 0.0247605) | 5.81259 ± 0.0333134 (W 0.0204102) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.96491 ± 0.00477854 (W 0.002407) | 42.4931 ± 1.77086 (W 0.0671853) | - | 🔵 colmat 14.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.98024 ± 0.0185691 (W 0.0481304) | 8.96359 ± 1.62767 (W 0.012426) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.108066 ± 0.000334709 (W 0.000208848) | 2.05838 ± 0.00254891 (W 0.0145834) | - | 🔵 colmat 19.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.231393 ± 0.000735976 (W 0.00136948) | 0.287551 ± 0.000765789 (W 0.00121166) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.397567 ± 0.000439261 (W 0.00102308) | 0.607671 ± 0.0029877 (W 0.00133366) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.32097 ± 0.00774454 (W 0.00119807) | 0.341039 ± 0.0014117 (W 0.00405501) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 16.4123 ± 0.225699 (W 0.228368) | 30.8276 ± 0.195807 (W 0.174266) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 15.0626 ± 0.043227 (W 0.195501) | 17.6378 ± 0.0279405 (W 0.0300167) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 14.4745 ± 0.00404985 (W 0.0115315) | 15.968 ± 0.0692839 (W 0.0316213) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 20.9086 ± 0.556353 (W 0.600818) | 27.971 ± 3.36478 (W 0.0559619) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.240743 ± 0.00281891 (W 0.00086211) | 0.302731 ± 0.00107696 (W 0.00184681) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.670549 ± 0.00332563 (W 0.00109434) | 0.707836 ± 0.0188659 (W 0.00490981) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.422458 ± 0.00595071 (W 0.00219628) | 0.978209 ± 0.0012151 (W 0.00119169) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 9.3449 ± 0.0598167 (W 0.0436516) | 31.3162 ± 0.0783207 (W 0.0632546) | - | 🔵 colmat 3.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 8.85986 ± 0.233916 (W 0.0106838) | 9.17082 ± 0.284414 (W 0.012973) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.508644 ± 0.00321427 (W 0.00357813) | 0.517734 ± 0.00242468 (W 0.00383293) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.552933 ± 0.00193927 (W 0.0022544) | 1.10376 ± 0.00218455 (W 0.00245716) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.550893 ± 0.00294388 (W 0.00246245) | 0.64268 ± 0.00214906 (W 0.0012508) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 16.5806 ± 0.236977 (W 0.0186397) | 38.2134 ± 0.049341 (W 0.0697208) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 16.2202 ± 0.0643264 (W 0.0297185) | 18.5269 ± 0.679114 (W 0.0120994) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 9.93156 ± 0.168879 (W 0.0214304) | 9.55073 ± 0.28509 (W 0.0177258) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 9.7038 ± 0.0496265 (W 0.469583) | 12.3456 ± 0.0590184 (W 0.0465244) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.520514 ± 0.00193984 (W 0.00289411) | 0.529263 ± 0.00277143 (W 0.00306305) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.370898 ± 0.000785774 (W 0.00169442) | 0.392268 ± 0.001945 (W 0.00138864) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.473856 ± 0.00159412 (W 0.0055299) | 0.704167 ± 0.00112579 (W 0.00256799) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.473035 ± 0.000669801 (W 0.00316518) | 0.709447 ± 0.00187673 (W 0.00216717) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 11.789 ± 0.623718 (W 0.0134585) | 15.172 ± 0.567876 (W 0.0187811) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.7991 ± 0.616457 (W 0.00784423) | 15.2198 ± 0.561261 (W 0.0171577) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.59721 ± 0.0610674 (W 0.0130163) | 12.9863 ± 0.0123157 (W 0.0210876) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.59975 ± 0.0442383 (W 0.0141163) | 13.0474 ± 0.0225494 (W 0.0122592) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.435695 ± 0.00104925 (W 0.00146671) | 0.680418 ± 0.00238848 (W 0.00182179) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.435196 ± 0.000838762 (W 0.00166453) | 0.678522 ± 0.00284091 (W 0.00129089) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.795195 ± 0.00180956 (W 0.0027285) | 0.93239 ± 0.00318538 (W 0.00125646) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.795375 ± 0.0016692 (W 0.00254777) | 1.02835 ± 0.00692428 (W 0.00129269) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 21.0937 ± 0.0664374 (W 0.0206394) | 23.6006 ± 0.615475 (W 0.0284875) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 21.2612 ± 0.0623277 (W 0.037012) | 23.6723 ± 0.584026 (W 0.0319694) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 19.1603 ± 0.0780835 (W 0.0124287) | 21.9368 ± 0.15059 (W 0.0120235) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.2712 ± 0.0570142 (W 0.0299372) | 22.0851 ± 0.0864921 (W 0.0161242) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.764996 ± 0.00176492 (W 0.00155105) | 0.920475 ± 0.00208287 (W 0.00337988) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.770116 ± 0.000596059 (W 0.00202937) | 1.01282 ± 0.000900581 (W 0.00148756) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.106506 ± 0.000442919 (W 0.00102819) | 0.104096 ± 0.00137093 (W 0.000487941) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.106657 ± 0.000597523 (W 0.000928571) | 0.104927 ± 0.000720729 (W 0.00105902) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.40914 ± 0.192758 (W 0.00616187) | 6.18054 ± 0.0418037 (W 0.00598512) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.39444 ± 0.161205 (W 0.0067644) | 6.18132 ± 0.0523352 (W 0.00650948) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.085787 ± 0.00038977 (W 0.00108232) | 0.148106 ± 0.000908493 (W 0.00203139) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.088668 ± 0.000384539 (W 0.000739671) | 0.152325 ± 0.000535771 (W 0.00196475) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.56249 ± 0.037558 (W 0.0023007) | 3.50045 ± 0.00361304 (W 0.00926828) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.62199 ± 0.0360775 (W 0.00382146) | 3.56251 ± 0.00774478 (W 0.00755012) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 3.70735 ± 0.0356665 (W 0.00512461) | 3.47773 ± 0.0133988 (W 0.00721762) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 3.72706 ± 0.00574056 (W 0.00412278) | 3.46565 ± 0.033962 (W 0.00449057) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.154985 ± 0.00150053 (W 0.001003) | 0.147535 ± 0.00122437 (W 0.000478846) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.158825 ± 0.00110645 (W 0.000877343) | 0.150925 ± 0.000798999 (W 0.00130569) | - | 🔴 colmat 1.05× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.266762 ± 0.000811228 (W 0.00072217) | 0.320499 ± 0.000988373 (W 0.00204934) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.251222 ± 0.00069316 (W 0.0011171) | 0.3164 ± 0.00859566 (W 0.00191779) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 14.9327 ± 0.00268243 (W 0.0115319) | 16.0489 ± 0.163232 (W 0.0281922) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.3122 ± 0.0133819 (W 0.0243545) | 14.4469 ± 0.0333513 (W 0.0936763) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 20.0716 ± 0.223792 (W 0.0808429) | 23.8196 ± 0.154024 (W 0.0726387) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 17.7535 ± 0.220005 (W 0.102132) | 22.1477 ± 0.188289 (W 0.0673491) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.620581 ± 0.00516792 (W 0.00137452) | 0.561541 ± 0.00158907 (W 0.00139716) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.607021 ± 0.00235198 (W 0.000932302) | 0.547113 ± 0.00416138 (W 0.00636781) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.273881 ± 0.00151486 (W 0.00153751) | 0.368898 ± 0.0013327 (W 0.00111254) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 6.73016 ± 0.0639766 (W 0.0065641) | 7.61429 ± 0.0112851 (W 0.00357057) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 6.95374 ± 0.00382174 (W 0.0179674) | 6.89169 ± 0.00558263 (W 0.0131188) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.233512 ± 0.000203495 (W 0.00124136) | 0.225512 ± 0.000474121 (W 0.00140657) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.403797 ± 0.00195087 (W 0.00205059) | 0.499784 ± 0.00190588 (W 0.00180446) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.478635 ± 0.00267624 (W 0.00208205) | 0.601071 ± 0.000467047 (W 0.00225439) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 13.7738 ± 0.0328187 (W 0.0119143) | 14.6001 ± 0.0052113 (W 0.0261954) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 15.0799 ± 0.0206696 (W 0.0160627) | 16.2497 ± 0.0388104 (W 0.0143208) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 7.3368 ± 0.022457 (W 0.00861314) | 7.28566 ± 0.0164748 (W 0.00463428) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 7.42341 ± 0.0363525 (W 0.0235185) | 7.27608 ± 0.0328976 (W 0.0335573) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.246891 ± 0.000249324 (W 0.000953882) | 0.240884 ± 0.000871277 (W 0.00135536) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.29972 ± 0.000702709 (W 0.00171803) | 0.248082 ± 0.00115715 (W 0.000978913) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.440006 ± 0.00148445 (W 0.00179411) | 0.678569 ± 0.0014374 (W 0.0011772) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.437906 ± 0.000666158 (W 0.00175205) | 0.677839 ± 0.00216457 (W 0.00196093) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.54897 ± 0.0853732 (W 0.0278205) | 13.0744 ± 0.0888577 (W 0.00826907) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.5494 ± 0.0253194 (W 0.011401) | 13.255 ± 0.0920585 (W 0.0101612) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.7691 ± 0.592582 (W 0.00967243) | 15.2353 ± 0.0568043 (W 0.0270026) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.7978 ± 0.554424 (W 0.0272083) | 15.2461 ± 0.0373702 (W 0.031343) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.469834 ± 0.00407024 (W 0.00512527) | 0.705907 ± 0.000802839 (W 0.00395335) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.470747 ± 0.00136591 (W 0.00303232) | 0.707847 ± 0.00267934 (W 0.0033135) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.764935 ± 0.00121123 (W 0.00194495) | 0.930701 ± 0.002021 (W 0.00133488) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.767186 ± 0.000361428 (W 0.00335643) | 1.02516 ± 0.00189332 (W 0.00201456) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 19.0379 ± 0.208535 (W 0.0190143) | 21.9391 ± 0.119483 (W 0.0171302) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 19.1712 ± 0.193574 (W 0.019072) | 22.0478 ± 0.162251 (W 0.0287594) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 21.234 ± 0.646287 (W 0.0138383) | 23.629 ± 0.602033 (W 0.0262456) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 21.375 ± 0.703262 (W 0.0238259) | 23.743 ± 0.635697 (W 0.0306473) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.786836 ± 0.00221376 (W 0.00524606) | 0.926294 ± 0.000358682 (W 0.00409653) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.790418 ± 0.000351975 (W 0.00379762) | 1.02136 ± 0.00161577 (W 0.00143177) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.122796 ± 0.0004 (W 0.00027419) | 0.122536 ± 0.000365923 (W 0.000328402) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.122127 ± 0.000132666 (W 0.0010401) | 0.122606 ± 0.00051264 (W 0.00157029) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 6.39711 ± 0.0234192 (W 0.00488764) | 6.38205 ± 0.140313 (W 0.00668406) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 6.39039 ± 0.0220788 (W 0.00973474) | 6.38481 ± 0.120079 (W 0.00507795) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.357739 ± 0.00256204 (W 0.00146417) | 0.612051 ± 0.00621563 (W 0.00338595) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.340319 ± 0.00118854 (W 0.00175102) | 0.344059 ± 0.00348237 (W 0.00146852) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 10.0389 ± 0.0570328 (W 0.0102434) | 26.3756 ± 0.0100757 (W 0.0435889) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.4991 ± 0.0137629 (W 0.0184492) | 12.9324 ± 0.0443853 (W 0.0143418) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.27361 ± 0.0237958 (W 0.00741878) | 76.6982 ± 0.723176 (W 0.118992) | - | 🔵 colmat 8.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 12.7938 ± 0.0299697 (W 0.0131453) | 15.2653 ± 0.3244 (W 0.0142215) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.288952 ± 0.000281798 (W 0.00165839) | 2.34643 ± 0.00583205 (W 0.0118732) | - | 🔵 colmat 8.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.383739 ± 0.00144272 (W 0.00166716) | 0.442816 ± 0.00504577 (W 0.00219463) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.725207 ± 0.00398233 (W 0.00113516) | 0.881612 ± 0.00599984 (W 0.00441231) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.649109 ± 0.000731551 (W 0.00126916) | 0.668019 ± 0.00306217 (W 0.0027246) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 35.6884 ± 0.0996284 (W 0.0428944) | 61.2772 ± 0.238354 (W 0.0681735) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 35.1106 ± 0.198482 (W 0.450962) | 39.849 ± 0.0191883 (W 0.0481108) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 33.0884 ± 0.0370673 (W 0.0266588) | 34.6583 ± 0.0553676 (W 0.0266894) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 41.4543 ± 0.338502 (W 0.511444) | 53.8317 ± 0.417347 (W 0.0610969) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.508326 ± 0.00799852 (W 0.00139308) | 0.570753 ± 0.00139573 (W 0.00113306) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.941154 ± 0.0039081 (W 0.00105196) | 0.942914 ± 0.00658081 (W 0.00321764) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.789964 ± 0.00266051 (W 0.002189) | 1.93828 ± 0.00211416 (W 0.00275659) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 22.6664 ± 0.0159749 (W 0.0350975) | 51.7063 ± 0.150247 (W 0.0890204) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 21.4415 ± 0.0115574 (W 0.0258042) | 21.7685 ± 0.0193972 (W 0.0146492) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.826394 ± 0.00220045 (W 0.00363791) | 0.812034 ± 0.000951198 (W 0.00317761) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.19834 ± 0.00402102 (W 0.00189984) | 2.37967 ± 0.00835877 (W 0.001438) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.29304 ± 0.00312395 (W 0.00297721) | 1.45111 ± 0.00261289 (W 0.0051743) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 49.4247 ± 1.23863 (W 0.268805) | 76.5709 ± 2.04098 (W 1.7779) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 48.2526 ± 0.08498 (W 0.083704) | 53.0041 ± 0.163133 (W 0.051132) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 22.661 ± 0.485602 (W 0.0197953) | 23.0953 ± 0.0854023 (W 0.0685518) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 23.7257 ± 0.0378582 (W 0.0167218) | 29.0651 ± 2.72102 (W 0.577781) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.861094 ± 0.00275016 (W 0.00499253) | 0.851954 ± 0.00301501 (W 0.00304855) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.722208 ± 0.0010161 (W 0.00197854) | 0.818534 ± 0.00163432 (W 0.00201269) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.870002 ± 0.000883403 (W 0.00368165) | 1.14488 ± 0.00342097 (W 0.00390194) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.871202 ± 0.00315596 (W 0.00425603) | 1.14316 ± 0.00165039 (W 0.00372055) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 27.9193 ± 0.0389685 (W 0.0242246) | 32.065 ± 0.0302935 (W 0.0735151) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 27.9821 ± 0.0489968 (W 0.0375901) | 32.0946 ± 0.066568 (W 0.0588072) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 23.9606 ± 0.0334899 (W 0.0260268) | 28.0148 ± 0.0279063 (W 0.0113539) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 23.9848 ± 0.0158284 (W 0.0171587) | 28.0354 ± 0.139646 (W 0.02553) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.829063 ± 0.00184545 (W 0.00168486) | 1.08032 ± 0.00168162 (W 0.0021523) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.828504 ± 0.0122786 (W 0.0018499) | 1.07897 ± 0.000539984 (W 0.00155198) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.53295 ± 0.000834578 (W 0.00404468) | 1.69999 ± 0.0121097 (W 0.00181265) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.53545 ± 0.00202536 (W 0.003252) | 1.70363 ± 0.0030908 (W 0.00335492) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 56.8725 ± 0.0899621 (W 0.0571836) | 60.0991 ± 0.0978165 (W 0.0616126) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 57.0326 ± 0.071984 (W 0.0493574) | 60.3143 ± 0.0839107 (W 0.0417894) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 53.0768 ± 0.0857484 (W 0.0619422) | 56.537 ± 0.0399802 (W 0.0509932) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 53.2368 ± 0.0744459 (W 0.0400596) | 56.6296 ± 0.0502752 (W 0.0579676) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.50208 ± 0.00162384 (W 0.00276049) | 1.68544 ± 0.00482685 (W 0.00209662) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.50427 ± 0.00238155 (W 0.00169642) | 1.6925 ± 0.00134822 (W 0.00216032) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.408617 ± 0.0026837 (W 0.00209251) | 0.407807 ± 0.00159594 (W 0.00109786) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.405697 ± 0.000355012 (W 0.000999215) | 0.405667 ± 0.000372201 (W 0.00117855) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 23.8163 ± 0.0637519 (W 0.0243383) | 23.5447 ± 0.0330013 (W 0.0143852) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 23.8367 ± 0.0427768 (W 0.030837) | 23.5448 ± 0.00686165 (W 0.025996) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.258111 ± 0.000451365 (W 0.000939632) | 0.271221 ± 0.00205443 (W 0.00135992) | - | · | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.268561 ± 0.000323306 (W 0.00128018) | 0.280921 ± 0.000594755 (W 0.00122755) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.51355 ± 0.00625339 (W 0.00955661) | 8.67209 ± 0.00856826 (W 0.00971967) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.62499 ± 0.0188692 (W 0.00669979) | 8.7531 ± 0.00172374 (W 0.0117258) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 9.9245 ± 0.0203845 (W 0.00352437) | 9.26328 ± 0.021349 (W 0.00915394) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 10.1424 ± 0.0420515 (W 0.00560395) | 9.25819 ± 0.00895215 (W 0.014069) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.304231 ± 0.00144378 (W 0.00137514) | 0.29323 ± 0.000985617 (W 0.00139452) | - | · | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.313802 ± 0.000466906 (W 0.00152267) | 0.303012 ± 0.000880945 (W 0.00119552) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.572922 ± 0.00477196 (W 0.00195542) | 0.60594 ± 0.00918023 (W 0.00188777) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.576812 ± 0.000598699 (W 0.00130825) | 0.61182 ± 0.000599361 (W 0.00136837) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 34.0268 ± 0.00814339 (W 0.0155257) | 34.8714 ± 0.0399018 (W 0.0579333) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 32.6163 ± 0.0177605 (W 0.0250734) | 33.4709 ± 0.0246418 (W 0.0552301) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 41.9054 ± 0.163499 (W 0.0462709) | 52.1432 ± 0.0809361 (W 0.0873986) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 38.3149 ± 0.0790614 (W 0.149303) | 47.8527 ± 0.15696 (W 0.0640222) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.879004 ± 0.0360919 (W 0.00185109) | 0.805718 ± 0.00938356 (W 0.00184728) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.89 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.866773 ± 0.00336032 (W 0.000821998) | 0.797555 ± 0.00472722 (W 0.00196444) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.625521 ± 0.00142888 (W 0.00130635) | 0.753215 ± 0.0019169 (W 0.00105873) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 19.6067 ± 0.0174403 (W 0.0094446) | 20.7177 ± 0.0140192 (W 0.0115334) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 19.8559 ± 0.0860932 (W 0.0454312) | 19.9552 ± 0.0399465 (W 0.0206432) | - | · | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.606231 ± 0.00181544 (W 0.00136226) | 0.611342 ± 0.000658021 (W 0.00159636) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.04716 ± 0.00211628 (W 0.00189106) | 1.17523 ± 0.000244336 (W 0.00127734) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 1.23069 ± 0.00701074 (W 0.00243098) | 1.39402 ± 0.0018009 (W 0.00261023) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 44.2192 ± 0.0727905 (W 0.0359443) | 45.2265 ± 0.0119292 (W 0.0347001) | - | · | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 46.7079 ± 0.0377849 (W 0.0372789) | 48.6699 ± 0.0830064 (W 0.0344011) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 20.9292 ± 0.14876 (W 0.0172486) | 21.1328 ± 0.0455904 (W 0.0337985) | - | · | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 20.9945 ± 0.0716919 (W 0.0156437) | 21.6042 ± 0.214273 (W 0.020417) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.64484 ± 0.00211916 (W 0.00147519) | 0.65347 ± 0.00220789 (W 0.00150806) | - | · | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.651139 ± 0.00287431 (W 0.00138353) | 0.666099 ± 0.0182832 (W 0.00197317) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.828854 ± 0.00118655 (W 0.00145445) | 1.07812 ± 0.000200575 (W 0.00109953) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.828193 ± 0.00138069 (W 0.00227773) | 1.07904 ± 0.0015601 (W 0.00142151) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 23.9538 ± 0.0200416 (W 0.0227857) | 28.0339 ± 0.061736 (W 0.0615726) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 23.9836 ± 0.0111093 (W 0.0144281) | 28.0256 ± 0.0760676 (W 0.0335184) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 27.9008 ± 0.00649455 (W 0.0178377) | 32.0542 ± 0.0590007 (W 0.0432989) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.9757 ± 0.0389809 (W 0.0361665) | 32.0966 ± 0.0644267 (W 0.044386) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.871534 ± 0.00316367 (W 0.00369492) | 1.13727 ± 0.00338567 (W 0.00315959) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.870004 ± 0.00179945 (W 0.00300254) | 1.13601 ± 0.000408218 (W 0.00328346) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.49238 ± 0.00168134 (W 0.00271442) | 1.67115 ± 0.00531722 (W 0.00424962) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.49659 ± 0.00289506 (W 0.00238951) | 1.67481 ± 0.00204092 (W 0.00187128) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 52.7332 ± 0.0312243 (W 0.0349349) | 56.2496 ± 0.263844 (W 0.0753611) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 53.0005 ± 0.115491 (W 0.0459389) | 56.5137 ± 0.106838 (W 0.0576951) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 57.0957 ± 0.0550554 (W 0.0453846) | 60.2538 ± 0.0417471 (W 0.0811819) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 57.2713 ± 0.0681424 (W 0.0812388) | 60.4367 ± 0.0665645 (W 0.0759529) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.55869 ± 0.000904506 (W 0.0041196) | 1.71457 ± 0.00195302 (W 0.00191426) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.56525 ± 0.00378396 (W 0.00290643) | 1.72166 ± 0.0125152 (W 0.00305632) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-tall

Threads: `1T` (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.427546 ± 0.000729288 (W 0.00236559) | 0.430057 ± 0.00134179 (W 0.00133265) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.427936 ± 0.00188036 (W 0.00142697) | 0.431276 ± 0.000880114 (W 0.00145401) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 24.0382 ± 0.0253578 (W 0.0667128) | 24.0207 ± 0.0657102 (W 0.0206366) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 24.0365 ± 0.0605167 (W 0.0482947) | 24.1217 ± 0.0722526 (W 0.025513) | - | · | - | `*` one row has no measurement here |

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
- measured binary SHA-256: `41a404dc419a8332a7adbce11c347efa7b348b0f7ab05300ca04e3c2a16a5007`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 1 --label p276.2-small-mkl-t1-a --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide,linalg-tall,linalg-wide`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T210942Z-p276.2-small-mkl-t1-a/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-mkl` as built in this run: linked shared; mkl 2026.2; kernel not reported by the vendor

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
  - 1T: min 2955485 kHz, mean 2976335.034 kHz, median 2976386.0 kHz; max 41 °C; observer `8-15`; min_freq_khz 2850000 (18 cell(s), 6738 sample(s))
</details>

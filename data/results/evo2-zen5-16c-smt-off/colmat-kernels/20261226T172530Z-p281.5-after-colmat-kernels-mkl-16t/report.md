# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:31:40.279902Z`
- colmat (fork, measured) commit: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 2.08%, worst 1558.59% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 78 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.65%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 2.51661e-05 (W 2.19818e-05) | 0.005 ± 0.000394361 (W 0.000572024) | 0.00551 ± 0.000459533 (W 0.000384857) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 3.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00321 ± 7e-05 (W 0.00011649) | 0.006569 ± 0.000627957 (W 0.000458012) | 0.007649 ± 0.000257896 (W 0.000183786) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00601 ± 0.000234066 (W 0.000161865) | 0.010729 ± 0.000184148 (W 0.000771477) | 0.009359 ± 0.000155618 (W 0.000308266) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.008389 ± 0.000584685 (W 0.000426708) | 0.015029 ± 0.000319547 (W 0.000514563) | 0.017689 ± 0.000222711 (W 0.000306815) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01553 ± 0.000357823 (W 0.000231981) | 0.021629 ± 0.00020265 (W 0.000347885) | 0.032339 ± 0.000303535 (W 0.000264764) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030519 ± 0.000306159 (W 0.000286409) | 0.343689 ± 0.00155605 (W 0.00712837) | 0.071048 ± 0.000510507 (W 0.000410092) | 🔵 colmat 11.26× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.089407 ± 7.17658e-05 (W 0.000144465) | 0.489035 ± 0.0022139 (W 0.00653401) | 0.189464 ± 0.00106613 (W 0.000978504) | 🔵 colmat 5.47× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.488014 ± 0.000470808 (W 0.00613435) | 0.792675 ± 0.0091606 (W 0.0319894) | 0.534663 ± 0.00405223 (W 0.0063207) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.3656 ± 0.0275219 (W 0.0159841) | 1.91558 ± 0.102633 (W 0.0655247) | 1.35459 ± 0.0013415 (W 0.0041097) | 🔵 colmat 1.40× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036919 ± 0.000709845 (W 0.000656961) | 0.206794 ± 0.00346176 (W 0.00384132) | 0.126966 ± 0.00107612 (W 0.0016861) | 🔵 colmat 5.60× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.070948 ± 0.00089952 (W 0.00109192) | 0.149056 ± 0.000192147 (W 0.00328285) | 0.118456 ± 0.00620691 (W 0.00115473) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.038289 ± 0.000559515 (W 0.000523148) | 0.160735 ± 0.00129516 (W 0.01708) | 0.093757 ± 0.000238607 (W 0.000232766) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038399 ± 0.00135681 (W 0.00169408) | 0.047888 ± 0.000507888 (W 0.00106356) | 0.086747 ± 0.00022942 (W 0.00101912) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 2.64575e-05 (W 2.04499e-05) | 0.00526 ± 0.000445084 (W 0.000329752) | 0.00551 ± 0.000268068 (W 0.000275009) | 🔵 colmat 3.73× faster than `faer` | 🔵 colmat 3.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00315 ± 6.08276e-06 (W 2.37529e-05) | 0.006689 ± 0.000399074 (W 0.00050557) | 0.00756 ± 0.000179751 (W 0.000416847) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.005749 ± 3.59212e-05 (W 0.000121853) | 0.0116 ± 0.000344079 (W 0.000508493) | 0.00936 ± 0.000445508 (W 0.000289693) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00801 ± 0.000190788 (W 0.00010269) | 0.01527 ± 6.10765e-05 (W 0.000877965) | 0.017929 ± 0.000144222 (W 0.000415121) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01513 ± 0.000180093 (W 0.000265835) | 0.02128 ± 0.000430155 (W 0.00026622) | 0.032769 ± 0.294685 (W 0.000225011) | 🔵 colmat 1.41× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030599 ± 0.000241109 (W 0.000175414) | 0.346329 ± 0.00262493 (W 0.00732146) | 0.071628 ± 0.000181751 (W 0.000947189) | 🔵 colmat 11.32× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.086778 ± 0.00038553 (W 0.000311161) | 0.489324 ± 0.0269248 (W 0.00316433) | 0.190694 ± 0.000521568 (W 0.00179422) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.487424 ± 0.00263629 (W 0.00291946) | 0.793004 ± 0.00536509 (W 0.0330157) | 0.531383 ± 0.00369653 (W 0.00154316) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.33773 ± 0.0671507 (W 0.0625236) | 1.92648 ± 0.136322 (W 0.120117) | 1.35965 ± 0.00294311 (W 0.00624765) | 🔵 colmat 1.44× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02801 ± 0.000376218 (W 0.000294024) | 0.079508 ± 0.00409568 (W 0.00413008) | 0.128206 ± 0.00108025 (W 0.00134553) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 4.58× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.076218 ± 0.000271681 (W 0.00136744) | 0.192033 ± 0.00453133 (W 0.0108772) | 0.126196 ± 0.00404517 (W 0.00173648) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.035649 ± 0.00207849 (W 0.00199249) | 0.049088 ± 8.62168e-05 (W 0.00159894) | 0.086988 ± 0.000300733 (W 0.0014414) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.038309 ± 0.0544426 (W 0.00039797) | 0.160125 ± 0.00496163 (W 0.00426606) | 0.093837 ± 0.000380942 (W 0.000293343) | 🔵 colmat 4.18× faster than `faer` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00213 ± 6.1101e-05 (W 4.13787e-05) | 0.003279 ± 1.12694e-05 (W 3.15151e-05) | 0.011799 ± 0.000247972 (W 0.000500765) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 5.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00569 ± 8.95005e-05 (W 0.000218765) | 0.01228 ± 0.000136137 (W 0.000831752) | 0.01235 ± 0.00071461 (W 0.000477646) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00934 ± 0.000220303 (W 0.000169471) | 0.01783 ± 0.000546974 (W 0.000640514) | 0.02213 ± 0.000126242 (W 0.00022616) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016739 ± 0.000153948 (W 0.000246676) | 0.02176 ± 0.000112398 (W 0.000328418) | 0.044629 ± 0.000463537 (W 0.000345215) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045288 ± 0.000245126 (W 0.000115474) | 0.057748 ± 0.000257527 (W 0.000946956) | 0.119386 ± 0.000799354 (W 0.00156707) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.101277 ± 0.00101528 (W 0.00037069) | 0.402887 ± 0.00260262 (W 0.00465154) | 0.284021 ± 0.000739076 (W 0.00137282) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.657039 ± 0.00310317 (W 0.00636784) | 0.93565 ± 0.00235663 (W 0.0987555) | 0.869903 ± 0.00231339 (W 0.00381812) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16562 ± 0.00481721 (W 0.0102643) | 1.27922 ± 0.0753184 (W 0.10763) | 1.98035 ± 0.0115212 (W 0.00985524) | · | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.09264 ± 0.0231971 (W 0.0472946) | 3.15745 ± 0.0227065 (W 0.0493477) | 6.61809 ± 0.0441015 (W 0.00967454) | · | 🔵 colmat 2.14× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.111817 ± 0.000722002 (W 0.000259084) | 0.31378 ± 0.00322005 (W 0.00529602) | 0.474015 ± 0.0112706 (W 0.00206938) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 4.24× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.137655 ± 0.000852467 (W 0.00225183) | 0.271281 ± 0.000386566 (W 0.00239391) | 0.428356 ± 0.00203723 (W 0.00395733) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099266 ± 0.000255344 (W 0.00132835) | 0.251332 ± 0.0102027 (W 0.0139756) | 0.368098 ± 0.00110866 (W 0.00185199) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 3.71× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100156 ± 0.000497052 (W 0.00125989) | 0.117116 ± 0.00106885 (W 0.00168653) | 0.456746 ± 0.0290712 (W 0.0145595) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.56× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00221 ± 5.19615e-05 (W 5.71157e-05) | 0.003299 ± 2.09841e-05 (W 2.07894e-05) | 0.01077 ± 0.0004389 (W 0.000938852) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 4.87× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00605 ± 0.000170392 (W 0.000140869) | 0.0123 ± 0.000372814 (W 0.000565819) | 0.0128 ± 0.000404516 (W 0.000304144) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0092 ± 0.000240624 (W 0.000168598) | 0.017929 ± 0.000998516 (W 0.000977167) | 0.022209 ± 0.000303837 (W 0.000447984) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016109 ± 0.000114936 (W 0.000234317) | 0.02175 ± 0.000254245 (W 0.000332963) | 0.044529 ± 8.0829e-05 (W 0.000697319) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044049 ± 0.000285459 (W 0.000267747) | 0.057978 ± 0.000529182 (W 0.000417433) | 0.119666 ± 0.000844452 (W 0.00103838) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.099707 ± 0.000250267 (W 0.000258844) | 0.403517 ± 0.00197228 (W 0.019273) | 0.29312 ± 0.000911691 (W 0.00168432) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.659099 ± 0.00112787 (W 0.00394902) | 0.93366 ± 0.00437741 (W 0.00633415) | 0.873182 ± 0.00220922 (W 0.00272723) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16493 ± 0.00609062 (W 0.0355811) | 1.11926 ± 0.0297179 (W 0.121508) | 2.05891 ± 0.00488105 (W 0.00743373) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.16138 ± 0.0446159 (W 0.0428007) | 3.14986 ± 0.0233776 (W 0.0670694) | 6.62775 ± 0.0548501 (W 0.0713243) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.103307 ± 0.000972888 (W 0.000679324) | 1.88745 ± 0.0925564 (W 0.0823626) | 1.64828 ± 0.304336 (W 0.139212) | 🔵 colmat 18.27× faster than `faer` | 🔵 colmat 15.96× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.155205 ± 0.00263485 (W 0.00352039) | 0.341299 ± 0.00929579 (W 0.00973957) | 0.512794 ± 0.031319 (W 0.00226283) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 3.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100046 ± 0.000283161 (W 0.000631933) | 0.116917 ± 0.00135192 (W 0.00171677) | 0.464116 ± 0.00652609 (W 0.0148922) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.64× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099246 ± 5.55908e-05 (W 0.000907486) | 0.252842 ± 0.00403084 (W 0.0146123) | 0.367068 ± 0.000291805 (W 0.00118179) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.70× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 4.15933e-05) | 0.00488 ± 0.00017088 (W 0.000481236) | 0.00517 ± 0.000196554 (W 0.000111893) | 🔵 colmat 7.62× faster than `faer` | 🔵 colmat 8.08× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00247 ± 9.84886e-05 (W 0.000135647) | 0.005309 ± 0.000189315 (W 0.000351718) | 0.00654 ± 0.000492714 (W 0.000385763) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00451 ± 7.0946e-05 (W 3.40176e-05) | 0.006539 ± 0.000261382 (W 0.000851474) | 0.00843 ± 0.000287536 (W 0.000362936) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006999 ± 0.000180334 (W 0.000313002) | 0.009909 ± 0.000216195 (W 0.000478977) | 0.011949 ± 0.000309387 (W 0.000548722) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00901 ± 9.2376e-05 (W 0.000161348) | 0.019979 ± 0.000595427 (W 0.000668573) | 0.02597 ± 0.000303096 (W 0.000624324) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018379 ± 0.000341955 (W 0.000271373) | 0.399298 ± 0.00402607 (W 0.00552898) | 0.050228 ± 0.000320625 (W 0.000655227) | 🔵 colmat 21.73× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.046028 ± 0.000247857 (W 0.000218028) | 0.64294 ± 0.00307092 (W 0.00476861) | 0.130926 ± 0.00215614 (W 0.00182597) | 🔵 colmat 13.97× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105106 ± 0.000105406 (W 0.000666964) | 0.890662 ± 0.0708512 (W 0.168963) | 0.298291 ± 0.00244328 (W 0.00154298) | 🔵 colmat 8.47× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.680228 ± 0.00175565 (W 0.00556602) | 1.15536 ± 0.00402519 (W 0.00852592) | 0.901351 ± 0.00753606 (W 0.0148095) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031889 ± 0.000155349 (W 0.000313337) | 0.197904 ± 0.00127542 (W 0.0022382) | 0.080777 ± 0.00116666 (W 0.00110401) | 🔵 colmat 6.21× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.053568 ± 0.000231726 (W 0.000144049) | 0.085398 ± 0.000802563 (W 0.00378044) | 0.093997 ± 0.00930365 (W 0.00703108) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.020139 ± 0.000335127 (W 0.000564429) | 0.082918 ± 0.000947829 (W 0.00222657) | 0.074817 ± 0.00133502 (W 0.00252264) | 🔵 colmat 4.12× faster than `faer` | 🔵 colmat 3.72× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023509 ± 0.00018284 (W 0.000346101) | 0.02702 ± 0.000738038 (W 0.00137442) | 0.095107 ± 0.00451506 (W 0.00200165) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 4.05× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 3.937e-05) | 0.00482 ± 0.000240069 (W 0.00027492) | 0.00459 ± 0.000300389 (W 0.000147371) | 🔵 colmat 7.53× faster than `faer` | 🔵 colmat 7.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00237 ± 6.86319e-05 (W 9.96353e-05) | 0.00506 ± 0.000267644 (W 0.000512476) | 0.006469 ± 0.000489817 (W 0.000186449) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0032 ± 4.64794e-05 (W 2.29608e-05) | 0.00709 ± 0.000169726 (W 0.000574751) | 0.008469 ± 0.0003504 (W 0.000465991) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0061 ± 6.76782e-05 (W 0.000153396) | 0.010489 ± 0.000226628 (W 0.000381824) | 0.011749 ± 0.000185032 (W 0.000329025) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00872 ± 4.59384e-05 (W 0.000160541) | 0.020449 ± 0.000111355 (W 0.000492211) | 0.025659 ± 0.000670025 (W 0.00054503) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017189 ± 0.000125831 (W 0.000102036) | 0.394707 ± 0.00336831 (W 0.00440475) | 0.050648 ± 0.000131607 (W 0.000991236) | 🔵 colmat 22.96× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045588 ± 9.96009e-05 (W 0.000256755) | 0.64178 ± 0.039986 (W 0.00626702) | 0.131526 ± 0.00216619 (W 0.0035492) | 🔵 colmat 14.08× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.104687 ± 0.000142163 (W 0.000401367) | 0.923391 ± 0.0923186 (W 0.160213) | 0.30008 ± 0.000964379 (W 0.00237116) | 🔵 colmat 8.82× faster than `faer` | 🔵 colmat 2.87× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.679939 ± 0.00390289 (W 0.00522537) | 1.15681 ± 0.0034209 (W 0.00550507) | 0.906011 ± 0.00483959 (W 0.00824477) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027829 ± 0.000267825 (W 0.00012091) | 0.491994 ± 0.0353447 (W 0.0262879) | 0.176064 ± 0.00107519 (W 0.00116495) | 🔵 colmat 17.68× faster than `faer` | 🔵 colmat 6.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.057869 ± 5.70117e-05 (W 0.000601882) | 0.070647 ± 0.000753689 (W 0.00476088) | 0.158105 ± 0.00677252 (W 0.00675197) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.023279 ± 0.000324146 (W 0.000273392) | 0.027739 ± 0.00101059 (W 0.000981514) | 0.097547 ± 0.00194198 (W 0.00166407) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 4.19× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.019479 ± 0.000285179 (W 0.000324674) | 0.081827 ± 0.000910439 (W 0.00214656) | 0.074207 ± 0.00478743 (W 0.00186338) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 3.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00203 ± 4.93288e-05 (W 2.91548e-05) | 0.005419 ± 0.000410342 (W 0.000398808) | 0.00572 ± 0.000198578 (W 0.000144901) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00488 ± 0.000135031 (W 6.39859e-05) | 0.0093 ± 0.000139429 (W 0.00062703) | 0.00826 ± 7.29178e-05 (W 0.000257003) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00944 ± 0.000190238 (W 0.000190838) | 0.01728 ± 0.000681264 (W 0.000657523) | 0.015129 ± 0.000103684 (W 0.000162168) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.0108 ± 2.12211e-05 (W 0.000112553) | 0.02128 ± 0.000237003 (W 0.000515159) | 0.026859 ± 0.000280535 (W 0.000402592) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02448 ± 0.000241137 (W 0.000128461) | 0.031019 ± 0.000485878 (W 0.000588753) | 0.062578 ± 0.000142945 (W 0.000487206) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052729 ± 0.00015009 (W 0.00029817) | 0.352159 ± 0.00522217 (W 0.00530535) | 0.147545 ± 0.00035738 (W 0.00139779) | 🔵 colmat 6.68× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.161545 ± 0.000190788 (W 0.0008356) | 0.554733 ± 0.00109667 (W 0.00399512) | 0.432976 ± 0.00179205 (W 0.00248631) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.667879 ± 0.00236087 (W 0.0060841) | 0.967749 ± 0.0335491 (W 0.0521809) | 1.00581 ± 0.000956091 (W 0.0029296) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.94254 ± 0.0192195 (W 0.0136134) | 2.50437 ± 0.0451616 (W 0.124138) | 3.33141 ± 0.00238339 (W 0.0186269) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064558 ± 0.000940443 (W 0.000302126) | 0.30339 ± 0.000326241 (W 0.00274949) | 0.227373 ± 0.00396871 (W 0.00174425) | 🔵 colmat 4.70× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.071928 ± 0.0009439 (W 0.00134009) | 0.156075 ± 0.00180653 (W 0.00260821) | 0.201703 ± 0.00750725 (W 0.00355578) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053158 ± 0.000766312 (W 0.000117266) | 0.175624 ± 0.00676335 (W 0.0146794) | 0.186934 ± 0.00107348 (W 0.00151434) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 3.52× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052738 ± 0.000507057 (W 0.000175021) | 0.063878 ± 0.000338575 (W 0.00201211) | 0.229963 ± 0.00475403 (W 0.00256985) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.36× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00177 ± 1.52753e-05 (W 5.4037e-05) | 0.00512 ± 0.000376431 (W 0.000417192) | 0.0057 ± 0.000115326 (W 0.000133339) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 3.22× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00369 ± 4.16333e-05 (W 1.83902e-05) | 0.00917 ± 0.000313369 (W 0.000562245) | 0.00788 ± 0.000208407 (W 0.000168814) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006859 ± 0.000117189 (W 0.000114735) | 0.01722 ± 0.000272091 (W 0.00185538) | 0.015129 ± 6.89952e-05 (W 0.00041296) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010339 ± 0.000111894 (W 0.000200368) | 0.021479 ± 0.000308058 (W 0.000671281) | 0.02675 ± 0.000220303 (W 0.000592095) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023779 ± 0.000132591 (W 0.000172303) | 0.030769 ± 0.00031225 (W 0.000379887) | 0.062718 ± 0.000403774 (W 0.000578126) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052468 ± 0.000410545 (W 0.000215414) | 0.349779 ± 0.00211935 (W 0.0998147) | 0.147645 ± 0.000290907 (W 0.00111158) | 🔵 colmat 6.67× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.158305 ± 0.000229129 (W 0.00110702) | 0.552413 ± 0.00189866 (W 0.0059094) | 0.435266 ± 0.000652074 (W 0.00320348) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.667008 ± 0.00415913 (W 0.00395435) | 0.970069 ± 0.00497831 (W 0.00699726) | 1.03081 ± 0.0020672 (W 0.00198496) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94899 ± 0.00218177 (W 0.00673762) | 2.51186 ± 0.00532041 (W 0.0937117) | 3.33525 ± 0.0021429 (W 0.00733709) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.060358 ± 0.000503422 (W 0.000674292) | 0.916461 ± 0.0407496 (W 0.0689563) | 0.344039 ± 0.00165281 (W 0.00164556) | 🔵 colmat 15.18× faster than `faer` | 🔵 colmat 5.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074598 ± 0.000897905 (W 0.00172465) | 0.186554 ± 0.00437713 (W 0.00824613) | 0.265212 ± 0.0174147 (W 0.00444767) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 3.56× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053008 ± 8.3865e-05 (W 0.000170233) | 0.065258 ± 0.0015351 (W 0.0017836) | 0.230702 ± 0.00405747 (W 0.00725581) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 4.35× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053029 ± 0.000638193 (W 0.000401361) | 0.177885 ± 0.0020217 (W 0.0056461) | 0.186164 ± 0.000795424 (W 0.00110003) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `c63250478af66254768098ed1f59e7db8d89e7876a9c7165d5c71c902d72def7`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/after --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.5-after-colmat-kernels-mkl-16t --job-id 4613 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T172530Z-p281.5-after-colmat-kernels-mkl-16t/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2933999.711 kHz, median 2971313.0 kHz; max 55.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1161 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (88 sample(s) across 7 cell(s); recorded; run kept).**
</details>

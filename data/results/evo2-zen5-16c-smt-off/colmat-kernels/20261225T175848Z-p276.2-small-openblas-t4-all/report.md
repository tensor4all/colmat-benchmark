# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-25T18:17:48.221072Z`
- colmat (fork, measured) commit: `7b9ad9af145a9ee61eff22def10fdc9453562398`, colmat version `0.35.0`, features `std, rayon`
- vendor arm: `openblas` 0.3.32, linked static, kernel `Cooperlake`, pthread threading, config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.04%, worst 98.82% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 103 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.70%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00083 ± 2.51661e-05 (W 8.94427e-06) | 0.00212 ± 9.53939e-05 (W 0.00012054) | 0.00079 ± 0 (W 2.44949e-05) | 🔵 colmat 2.55× faster than `faer` | · | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00234 ± 3.21455e-05 (W 5.31037e-05) | 0.011259 ± 0.000561311 (W 0.000871326) | 0.00577 ± 1.73205e-05 (W 2.28035e-05) | 🔵 colmat 4.81× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0058 ± 1.52753e-05 (W 4.9942e-05) | 0.037089 ± 0.00898224 (W 0.00828228) | 0.019269 ± 5.0797e-05 (W 4.63174e-05) | 🔵 colmat 6.39× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013709 ± 6.80686e-05 (W 7.85131e-05) | 0.052689 ± 0.000280155 (W 0.00686027) | 0.01999 ± 0.000103523 (W 0.000192684) | 🔵 colmat 3.84× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041658 ± 7.63763e-05 (W 0.0001511) | 0.076518 ± 0.00075162 (W 0.00326163) | 0.056698 ± 0.000235867 (W 0.00037367) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.097257 ± 0.000223383 (W 0.000274682) | 0.113786 ± 0.010245 (W 0.0100224) | 0.130036 ± 0.000410406 (W 0.00124542) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.32015 ± 0.00117185 (W 0.00104213) | 0.32898 ± 0.00197532 (W 0.00531912) | 0.404538 ± 0.00151773 (W 0.00278841) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.783436 ± 0.00143685 (W 0.00193961) | 0.783027 ± 0.00200254 (W 0.00275902) | 0.924981 ± 0.00286427 (W 0.00201901) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60409 ± 0.00347833 (W 0.0072514) | 2.61067 ± 0.00365737 (W 0.00732876) | 3.05957 ± 0.0101434 (W 0.00299051) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.132965 ± 0.000433936 (W 0.000447851) | 0.187004 ± 0.000531131 (W 0.00101976) | 0.202693 ± 0.000620065 (W 0.00116912) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.146325 ± 0.00952231 (W 0.0081046) | 0.210224 ± 0.000660424 (W 0.00170516) | 0.211294 ± 0.00176283 (W 0.00163221) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097377 ± 0.00132832 (W 0.00019578) | 0.120466 ± 0.000635085 (W 0.000732927) | 0.140695 ± 0.00097336 (W 0.000398676) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.107156 ± 0.00186566 (W 0.00036786) | 0.119166 ± 0.000686319 (W 0.00080497) | 0.146566 ± 0.000345601 (W 0.00157584) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00085 ± 3.78594e-05 (W 8.01249e-05) | 0.00201 ± 8.73689e-05 (W 0.000107955) | 0.00078 ± 1.52753e-05 (W 3.08221e-05) | 🔵 colmat 2.36× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00231 ± 0 (W 2.28035e-05) | 0.01064 ± 0.000308923 (W 0.000838129) | 0.00576 ± 1e-05 (W 3.38851e-05) | 🔵 colmat 4.61× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00578 ± 3.56417e-05 (W 2.38579e-05) | 0.022649 ± 0.00921925 (W 0.00762319) | 0.019249 ± 7.38941e-05 (W 3.27765e-05) | 🔵 colmat 3.92× faster than `faer` (marginal: spread 0.96 of the difference) | 🔵 colmat 3.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.013719 ± 4.7085e-05 (W 5.53191e-05) | 0.043059 ± 0.00591811 (W 0.00900562) | 0.020019 ± 7.02377e-05 (W 7.85067e-05) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.041779 ± 8.02081e-05 (W 0.000105301) | 0.075488 ± 0.00252134 (W 0.00238176) | 0.056288 ± 0.000525443 (W 0.000293195) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097487 ± 0.000251064 (W 0.000184526) | 0.123857 ± 0.0133921 (W 0.014999) | 0.130476 ± 0.000526909 (W 0.000713463) | · | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.330139 ± 0.00534786 (W 0.00103221) | 0.32705 ± 0.000671789 (W 0.00510061) | 0.401987 ± 0.00324229 (W 0.00182164) | · | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.786985 ± 0.000995043 (W 0.0033306) | 0.784885 ± 0.00149225 (W 0.00306973) | 0.925792 ± 0.0014241 (W 0.00105501) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60338 ± 0.006391 (W 0.00804824) | 2.61646 ± 0.00427952 (W 0.00876026) | 3.05166 ± 0.0115795 (W 0.00860061) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096177 ± 0.000406325 (W 0.000263306) | 0.404477 ± 0.00159163 (W 0.00446095) | 0.170614 ± 0.000161658 (W 0.000397017) | 🔵 colmat 4.21× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.146145 ± 0.0113322 (W 0.0121646) | 0.187574 ± 0.00225696 (W 0.00193635) | 0.251502 ± 0.00137195 (W 0.00185138) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.106377 ± 0.00105032 (W 0.000333662) | 0.119137 ± 0.000389166 (W 0.00101584) | 0.146826 ± 0.000264071 (W 0.000830066) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097417 ± 0.000388887 (W 0.000379631) | 0.120936 ± 0.000935111 (W 0.000816574) | 0.140366 ± 0.000647328 (W 0.000836296) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00145 ± 2e-05 (W 0.000594491) | 0.00324 ± 1e-05 (W 2.6612e-05) | 0.00452 ± 5.50757e-06 (W 2.86566e-05) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 3.12× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00694 ± 6.08276e-06 (W 3.8291e-05) | 0.019529 ± 7e-05 (W 0.00165704) | 0.01041 ± 5.50757e-05 (W 0.000125791) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02039 ± 3.50761e-05 (W 4.31764e-05) | 0.041318 ± 0.00214453 (W 0.00440522) | 0.030669 ± 2.64575e-05 (W 0.000201866) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.046978 ± 8.00021e-05 (W 6.67106e-05) | 0.065898 ± 0.00197285 (W 0.0028831) | 0.068118 ± 0.00016563 (W 0.000349414) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.155435 ± 0.000646942 (W 0.000242549) | 0.159465 ± 0.000865871 (W 0.000547175) | 0.207774 ± 0.000875157 (W 0.0010302) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.370009 ± 0.000438216 (W 0.00134196) | 0.382458 ± 0.000578956 (W 0.00178791) | 0.490445 ± 0.000739347 (W 0.00104141) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23486 ± 0.0030583 (W 0.00520962) | 1.23459 ± 0.000582833 (W 0.00343184) | 1.59554 ± 0.00474277 (W 0.00382335) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.91896 ± 0.00737923 (W 0.00443854) | 2.92249 ± 0.00566201 (W 0.0058536) | 3.75094 ± 0.00484154 (W 0.00506733) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.93219 ± 0.0120802 (W 0.0092034) | 9.92074 ± 0.0339197 (W 0.00621001) | 12.6404 ± 0.0527193 (W 0.0273128) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.391738 ± 0.0102935 (W 0.00132596) | 0.560563 ± 0.000875654 (W 0.00143556) | 0.660389 ± 0.00330214 (W 0.00269411) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.409158 ± 0.00198701 (W 0.00238204) | 0.492615 ± 0.00103552 (W 0.00568815) | 0.714227 ± 0.0457405 (W 0.00214022) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.375998 ± 0.000636802 (W 0.00123517) | 0.405058 ± 0.0079449 (W 0.00624455) | 0.495994 ± 0.000693424 (W 0.00132559) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.382629 ± 0.000410163 (W 0.00142139) | 0.399338 ± 0.00187338 (W 0.00125594) | 0.563163 ± 0.00138921 (W 0.00156623) | · | 🔵 colmat 1.47× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00148 ± 4.72582e-05 (W 1.92354e-05) | 0.00326 ± 1.52753e-05 (W 2.96648e-05) | 0.00452 ± 5.7735e-06 (W 1.87083e-05) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00687 ± 2.51661e-05 (W 0.000752753) | 0.02014 ± 0.00202724 (W 0.00264622) | 0.01039 ± 5.7735e-06 (W 9.30871e-05) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020499 ± 3.51188e-05 (W 5.18286e-05) | 0.040739 ± 0.000977667 (W 0.00195646) | 0.030619 ± 0.000242323 (W 0.00010895) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.49× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047018 ± 0.000265029 (W 7.60086e-05) | 0.061708 ± 0.00432056 (W 0.00484375) | 0.067768 ± 0.000150444 (W 0.00034739) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.157166 ± 0.000237228 (W 0.000393789) | 0.160625 ± 0.000752152 (W 0.000681542) | 0.207594 ± 2.88675e-05 (W 0.000999029) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.371489 ± 0.000661242 (W 0.00115166) | 0.382678 ± 0.000340906 (W 0.00108538) | 0.488805 ± 0.000531256 (W 0.00151318) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23292 ± 0.000472844 (W 0.00304599) | 1.23516 ± 0.00141089 (W 0.00398302) | 1.59303 ± 0.00808422 (W 0.00386129) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.9148 ± 0.0104732 (W 0.00316863) | 2.92419 ± 0.00352562 (W 0.00316319) | 3.75351 ± 0.0213991 (W 0.0211694) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.97917 ± 0.0596867 (W 0.0107469) | 9.97298 ± 0.0405958 (W 0.00610937) | 12.6309 ± 0.0137037 (W 0.017584) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.345519 ± 0.000394631 (W 0.00115245) | 0.98394 ± 0.00521742 (W 0.00481554) | 0.549294 ± 0.00674061 (W 0.00208454) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.409297 ± 0.00171978 (W 0.00252838) | 0.467665 ± 0.000561151 (W 0.00429178) | 0.824834 ± 0.00367062 (W 0.0029235) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.383598 ± 0.000682373 (W 0.00178762) | 0.399627 ± 0.000234521 (W 0.00144996) | 0.565862 ± 0.000804135 (W 0.00103111) | · | 🔵 colmat 1.48× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.376679 ± 0.00108849 (W 0.0010396) | 0.411368 ± 0.00228637 (W 0.00534891) | 0.495035 ± 0.000817029 (W 0.00175591) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 2.51661e-05 (W 3.38556e-05) | 0.00181 ± 5.19615e-05 (W 0.000278604) | 0.00045 ± 5.7735e-06 (W 1.51658e-05) | 🔵 colmat 2.87× faster than `faer` | 🔴 colmat 1.40× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00163 ± 2.5632e-05 (W 4.02492e-05) | 0.00582 ± 0.000193132 (W 0.000718852) | 0.00288 ± 5.7735e-06 (W 2.46617e-05) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00326 ± 2.3094e-05 (W 6.01664e-05) | 0.01936 ± 0.000445009 (W 0.000413784) | 0.00954 ± 1.52753e-05 (W 3.22211e-05) | 🔵 colmat 5.94× faster than `faer` | 🔵 colmat 2.93× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00659 ± 8.18535e-05 (W 7.84219e-05) | 0.044889 ± 0.00097507 (W 0.0045888) | 0.00941 ± 8.14453e-05 (W 0.000114465) | 🔵 colmat 6.81× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020909 ± 4.48442e-05 (W 7.29335e-05) | 0.116093 ± 0.026144 (W 0.0199932) | 0.027249 ± 0.000343264 (W 0.000209967) | 🔵 colmat 5.55× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050359 ± 0.000211851 (W 0.000225868) | 0.117027 ± 0.00241145 (W 0.0137389) | 0.060398 ± 0.000523604 (W 0.000635862) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.157711 ± 0.000277039 (W 0.000397631) | 0.225336 ± 0.002736 (W 0.00404513) | 0.182305 ± 0.00049988 (W 0.00145815) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.372209 ± 0.0019158 (W 0.00167278) | 0.442747 ± 0.00689595 (W 0.0156667) | 0.415347 ± 0.00591971 (W 0.00279059) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.28708 ± 0.00420941 (W 0.00672987) | 1.29292 ± 0.00121315 (W 0.0069777) | 1.31317 ± 0.00263188 (W 0.00441072) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063778 ± 0.00032187 (W 0.000184472) | 0.178085 ± 0.00038553 (W 0.000766826) | 0.108976 ± 0.0004295 (W 0.000693313) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049119 ± 0.000179536 (W 0.000114788) | 0.082527 ± 0.00131702 (W 0.000739094) | 0.073938 ± 0.000780658 (W 0.000468712) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.048629 ± 0.000422205 (W 0.000117606) | 0.061158 ± 0.00123507 (W 0.00107379) | 0.062888 ± 0.000847604 (W 0.000134768) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052459 ± 0.000150699 (W 7.55798e-05) | 0.065698 ± 0.000175024 (W 0.00127227) | 0.089878 ± 0.000537225 (W 0.00115977) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0006 ± 1.1547e-05 (W 3.34664e-05) | 0.0018 ± 5.50757e-05 (W 0.000452913) | 0.000449 ± 1.00167e-05 (W 1.81659e-05) | 🔵 colmat 3.00× faster than `faer` | 🔴 colmat 1.34× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00154 ± 2.64575e-05 (W 0.000120026) | 0.005409 ± 8.00021e-05 (W 0.000627331) | 0.00289 ± 1.52753e-05 (W 3.14197e-05) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00325 ± 9.45163e-05 (W 8.5557e-05) | 0.01928 ± 0.000143377 (W 0.000657936) | 0.00955 ± 1.52753e-05 (W 3.15785e-05) | 🔵 colmat 5.93× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006489 ± 2.66521e-05 (W 5.92562e-05) | 0.044637 ± 0.00418533 (W 0.00390026) | 0.00945 ± 2.58908e-05 (W 9.13252e-05) | 🔵 colmat 6.88× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.020879 ± 3.98372e-05 (W 6.3704e-05) | 0.071868 ± 0.0253899 (W 0.0247374) | 0.027049 ± 0.00024531 (W 0.000262277) | 🔵 colmat 3.44× faster than `faer` (marginal: spread 0.87 of the difference) | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050618 ± 8.64349e-05 (W 0.000188826) | 0.131622 ± 0.0121013 (W 0.0120675) | 0.060378 ± 0.000420038 (W 0.000557826) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.158355 ± 0.000708349 (W 0.000277399) | 0.228213 ± 0.00374271 (W 0.00543262) | 0.181294 ± 0.000210587 (W 0.00214753) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.370408 ± 0.00381441 (W 0.00134347) | 0.436766 ± 0.00701314 (W 0.0167826) | 0.422257 ± 0.0077786 (W 0.00229086) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.28743 ± 0.00330146 (W 0.00681607) | 1.28905 ± 0.00148136 (W 0.00681417) | 1.30524 ± 0.00415805 (W 0.00375155) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.084587 ± 0.000556666 (W 0.000167339) | 0.239662 ± 0.00206149 (W 0.00278604) | 0.087858 ± 0.00100211 (W 0.000222862) | 🔵 colmat 2.83× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.057408 ± 0.00102002 (W 0.000168018) | 0.067358 ± 0.000731601 (W 0.000553378) | 0.117437 ± 0.000536582 (W 0.00154684) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.052318 ± 0.00205993 (W 0.000114282) | 0.067028 ± 0.00127868 (W 0.00163449) | 0.091167 ± 0.00239831 (W 0.00123765) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.047068 ± 0.00091117 (W 5.26308e-05) | 0.061358 ± 0.000268576 (W 0.000650237) | 0.063338 ± 0.000404475 (W 0.000157385) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00111 ± 2.51661e-05 (W 2.23607e-05) | 0.00284 ± 7.62911e-05 (W 8.32839e-05) | 0.00224 ± 1.52753e-05 (W 2.60768e-05) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00369 ± 3.66106e-05 (W 4.21806e-05) | 0.013489 ± 0.000440534 (W 0.000609487) | 0.00524 ± 4.58258e-05 (W 0.000178208) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010519 ± 3.17857e-05 (W 4.52349e-05) | 0.042479 ± 0.00109971 (W 0.00772069) | 0.0143 ± 0.00012141 (W 9.50174e-05) | 🔵 colmat 4.04× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02471 ± 9.53432e-05 (W 5.72826e-05) | 0.050279 ± 0.00440465 (W 0.00824564) | 0.030679 ± 0.000170098 (W 0.000360597) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077617 ± 0.000135316 (W 8.01767e-05) | 0.110967 ± 0.000889965 (W 0.00202894) | 0.089257 ± 0.000189033 (W 0.00118046) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.183234 ± 0.00074081 (W 0.000803823) | 0.208694 ± 0.00585511 (W 0.00561581) | 0.206854 ± 0.00068942 (W 0.00194854) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.618771 ± 0.0047436 (W 0.00149306) | 0.616521 ± 0.00269456 (W 0.00273421) | 0.65751 ± 0.00204912 (W 0.0017858) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47982 ± 0.0024245 (W 0.00355332) | 1.47915 ± 0.00250169 (W 0.0035557) | 1.57103 ± 0.00322344 (W 0.00282679) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.952 ± 0.00658952 (W 0.00694455) | 4.94797 ± 0.00656998 (W 0.00492435) | 5.20304 ± 0.029571 (W 0.00638679) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.208894 ± 0.000838409 (W 0.00100583) | 0.283762 ± 0.000941572 (W 0.000827129) | 0.275252 ± 0.000727177 (W 0.00187551) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.206704 ± 0.00219744 (W 0.00146527) | 0.262102 ± 0.000207445 (W 0.00838018) | 0.34935 ± 0.00945595 (W 0.01001) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.194974 ± 0.000456545 (W 0.000907844) | 0.216843 ± 0.000500633 (W 0.00150741) | 0.227293 ± 0.000354965 (W 0.0014374) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195804 ± 0.00164178 (W 0.00125661) | 0.203924 ± 0.000300721 (W 0.000966882) | 0.258212 ± 0.00101129 (W 0.00138866) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00114 ± 3e-05 (W 4.3589e-05) | 0.002789 ± 2.94449e-05 (W 8.9617e-05) | 0.00222 ± 5.19615e-06 (W 3.20936e-05) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00369 ± 4.32474e-05 (W 0.000130269) | 0.01328 ± 0.000350999 (W 0.000697631) | 0.0051 ± 0.000257164 (W 9.68514e-05) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01051 ± 3.98372e-05 (W 2.86566e-05) | 0.043458 ± 0.000316212 (W 0.000930867) | 0.014299 ± 3.99625e-05 (W 9.55416e-05) | 🔵 colmat 4.13× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02476 ± 1.76163e-05 (W 7.66042e-05) | 0.052709 ± 0.00157508 (W 0.00502275) | 0.030789 ± 0.000219317 (W 0.000219021) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078128 ± 0.000335012 (W 0.000122071) | 0.108236 ± 0.000928337 (W 0.00194894) | 0.088667 ± 0.000755381 (W 0.00117127) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.183385 ± 0.000703733 (W 0.000766614) | 0.211374 ± 0.000895561 (W 0.00665183) | 0.208394 ± 0.00201202 (W 0.00114472) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.619272 ± 0.00370002 (W 0.00137431) | 0.619201 ± 0.00153547 (W 0.00241105) | 0.65458 ± 0.00180326 (W 0.00246047) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47823 ± 0.00193579 (W 0.00249459) | 1.48087 ± 0.000940202 (W 0.00221861) | 1.60176 ± 0.00308562 (W 0.00377144) | · | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95891 ± 0.00448458 (W 0.00596407) | 4.94645 ± 0.000528474 (W 0.00404244) | 5.16171 ± 0.0374959 (W 0.00951321) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.201634 ± 0.000343856 (W 0.00113358) | 0.516584 ± 0.00403366 (W 0.00477244) | 0.247573 ± 0.000521575 (W 0.00110433) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.203993 ± 0.00131014 (W 0.00220123) | 0.233293 ± 0.00118227 (W 0.00183886) | 0.402648 ± 0.00060691 (W 0.001942) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.195854 ± 0.00221001 (W 0.00109559) | 0.203814 ± 0.00102187 (W 0.00135054) | 0.256412 ± 0.000828674 (W 0.000967384) | · | 🔵 colmat 1.31× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.193694 ± 0.000348884 (W 0.00101756) | 0.217163 ± 0.000603849 (W 0.00177634) | 0.226833 ± 0.000340441 (W 0.00119027) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00437 ± 4.98029e-05 (W 3.56258e-05) | 0.00527 ± 3e-05 (W 3.31994e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00582 ± 4.6188e-05 (W 6.88709e-05) | 0.0051 ± 5.7735e-06 (W 6.84996e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.020099 ± 0.000179834 (W 0.000309946) | 0.023709 ± 0.000288271 (W 0.000419263) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.020319 ± 6.7159e-05 (W 0.000131603) | 0.019739 ± 0.00025658 (W 0.00076561) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.041849 ± 0.000196723 (W 0.000523411) | 0.057338 ± 0.000645608 (W 0.000458049) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.046879 ± 0.000204712 (W 0.00128958) | 0.047579 ± 0.000404018 (W 0.00124521) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.075998 ± 0.00120041 (W 0.000866239) | 0.179844 ± 0.000980459 (W 0.00231814) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.070658 ± 0.000436157 (W 0.000389503) | 0.096067 ± 0.000873098 (W 0.00140055) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.236743 ± 0.0013238 (W 0.00122376) | 1.52243 ± 0.0340213 (W 0.0331885) | - | 🔵 colmat 6.43× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.441976 ± 0.00103037 (W 0.0030747) | 0.510854 ± 0.00895937 (W 0.00831791) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.97584 ± 0.00342256 (W 0.0033886) | 9.94484 ± 0.277218 (W 0.515573) | - | 🔵 colmat 10.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.86013 ± 0.00772435 (W 0.0195215) | 3.93247 ± 0.0226264 (W 0.0657956) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.173714 ± 0.00241047 (W 0.00148157) | 0.604171 ± 0.00308297 (W 0.0116773) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.194794 ± 0.00142095 (W 0.00119753) | 0.277161 ± 0.00533967 (W 0.00123981) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.73825 ± 0.0191473 (W 0.00399928) | 22.3045 ± 0.0908591 (W 0.0807772) | - | 🔵 colmat 8.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.58549 ± 0.0461616 (W 0.0537534) | 7.97581 ± 0.0203134 (W 0.0175998) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.66013 ± 0.0131755 (W 0.00623377) | 36.0628 ± 8.28582 (W 8.08001) | - | 🔵 colmat 21.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.93554 ± 0.00230098 (W 0.0196985) | 9.03436 ± 0.379707 (W 0.436817) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.076947 ± 0.00117902 (W 0.00127405) | 0.66174 ± 0.254036 (W 0.249122) | - | 🔵 colmat 8.60× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.145615 ± 0.000880619 (W 0.000775456) | 0.255002 ± 0.0220966 (W 0.0126233) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00256 ± 1e-05 (W 2.34521e-05) | 0.00262 ± 5.7735e-06 (W 2.07364e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00215 ± 2.88675e-05 (W 4.39318e-05) | 0.00224 ± 5.7735e-06 (W 4.61433e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.008489 ± 3.59212e-05 (W 4.20381e-05) | 0.019079 ± 2.95014e-05 (W 1.63799e-05) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00766 ± 6.18897e-05 (W 4.54885e-05) | 0.0111 ± 4.93288e-05 (W 4.5938e-05) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.018799 ± 0.000140119 (W 8.07731e-05) | 0.032089 ± 0.00447496 (W 0.0338924) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018 ± 3.10966e-05 (W 0.000103717) | 0.024379 ± 0.00139098 (W 0.000256763) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029479 ± 0.000115902 (W 0.000232916) | 0.126406 ± 0.0624587 (W 0.00118438) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034239 ± 5.2915e-05 (W 0.000301032) | 0.051209 ± 0.00119654 (W 0.0022036) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.107337 ± 0.000283549 (W 0.000675729) | 0.35267 ± 0.0218537 (W 0.0323929) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.133926 ± 0.000592003 (W 0.000579931) | 0.248542 ± 0.00531229 (W 0.010714) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.602012 ± 0.00526769 (W 0.00232092) | 1.31298 ± 0.0844247 (W 0.0831905) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.559023 ± 0.00926178 (W 0.0020915) | 1.47328 ± 0.0318563 (W 0.0195159) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004749 ± 2.3388e-05 (W 3.57771e-05) | 0.00566 ± 2.5632e-05 (W 2.74809e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006639 ± 4.04145e-05 (W 5.79327e-05) | 0.00573 ± 0.000185831 (W 3.80684e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.017899 ± 9.96845e-05 (W 0.00024751) | 0.02495 ± 0.000183222 (W 0.000451022) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.022009 ± 0.000280678 (W 0.000163081) | 0.02013 ± 0.000721774 (W 0.000635473) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.033069 ± 0.000211975 (W 0.000596096) | 0.055808 ± 0.000229566 (W 0.000237059) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.049438 ± 0.000295635 (W 0.00162202) | 0.045488 ± 0.000281621 (W 0.00172284) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051148 ± 0.00026096 (W 0.00025503) | 0.142716 ± 0.00175693 (W 0.0015737) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.071988 ± 0.000135574 (W 0.00021379) | 0.091508 ± 0.0021639 (W 0.00303792) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.221754 ± 0.00144933 (W 0.000903881) | 1.11057 ± 0.00469461 (W 0.022529) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.276882 ± 0.00286318 (W 0.00155239) | 0.460096 ± 0.00500406 (W 0.00957402) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.884822 ± 0.000708684 (W 0.00216557) | 7.03482 ± 0.0513012 (W 0.161418) | - | 🔵 colmat 7.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.18164 ± 0.0302455 (W 0.00330582) | 3.71254 ± 0.048044 (W 0.0625626) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00352 ± 8.3865e-05 (W 5.19538e-05) | 0.00398 ± 0 (W 2.30217e-05) | 0.00476 ± 7.81025e-05 (W 4.09292e-05) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00451 ± 3.15753e-05 (W 6.79706e-05) | 0.00485 ± 3.82143e-05 (W 5.97495e-05) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.014009 ± 0.000180777 (W 6.46784e-05) | 0.01659 ± 0.000126176 (W 0.000575218) | 0.018329 ± 0.000120001 (W 0.0001132) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01625 ± 1.48436e-05 (W 0.000151883) | 0.019129 ± 0.000119654 (W 0.000218738) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.026029 ± 4.16333e-05 (W 0.000162265) | 0.036459 ± 0.000283608 (W 0.000331134) | 0.040589 ± 0.000192959 (W 0.000132274) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.036879 ± 3e-05 (W 0.000213705) | 0.045718 ± 0.000530792 (W 0.00213987) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.046948 ± 0.000621423 (W 0.000413869) | 0.072998 ± 0.0018832 (W 0.00271256) | 0.077708 ± 0.000161967 (W 0.000141951) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.054338 ± 0.000547896 (W 0.000344029) | 0.080987 ± 0.000638931 (W 0.00195724) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.183945 ± 0.000528325 (W 0.00118307) | 0.388488 ± 0.00354844 (W 0.00908762) | 0.234943 ± 0.000677171 (W 0.00147535) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.373908 ± 0.00684393 (W 0.00234679) | 0.407498 ± 0.00206781 (W 0.00994424) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.794075 ± 0.00407119 (W 0.00223765) | 1.77768 ± 0.0515456 (W 0.0445689) | 1.15187 ± 0.00199786 (W 0.00204664) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.58053 ± 0.00867404 (W 0.00670228) | 1.89587 ± 0.00932782 (W 0.0378585) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.109606 ± 0.000365883 (W 0.000590892) | 0.211484 ± 0.00108891 (W 0.00201636) | 0.108517 ± 0.00051571 (W 0.00141957) | 🔵 colmat 1.93× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.128436 ± 0.00049813 (W 0.000398271) | 0.229893 ± 0.00069515 (W 0.0014279) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.05095 ± 0.0408785 (W 0.00517148) | 3.65366 ± 0.00333444 (W 0.011586) | 2.75434 ± 0.0328947 (W 0.00411798) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `lu/4096x256/b1 [api-inclusive]` | 2.21243 ± 0.00762531 (W 0.007348) | 3.90195 ± 0.00518505 (W 0.0107489) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.5456 ± 0.0100098 (W 0.00790863) | 2.86877 ± 0.0227713 (W 0.264995) | 5.62214 ± 0.00758124 (W 0.0132467) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 3.64× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.77131 ± 0.00357222 (W 0.00869108) | 2.77462 ± 0.00537564 (W 0.113171) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.057738 ± 0.00025697 (W 0.000228018) | 0.085388 ± 0.00299488 (W 0.0126825) | 0.272732 ± 0.00136053 (W 0.00124606) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 4.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.071528 ± 0.000299043 (W 0.000214103) | 0.102376 ± 0.000550018 (W 0.00829018) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00167 ± 5.7735e-06 (W 1.51658e-05) | 0.00184 ± 1e-05 (W 2.60768e-05) | 0.00189 ± 1.73205e-05 (W 2.35627e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00212 ± 5.7735e-06 (W 3.43511e-05) | 0.0022 ± 3.60555e-05 (W 3.12282e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00606 ± 0.000236432 (W 2.89517e-05) | 0.00988 ± 8.77515e-05 (W 2.19818e-05) | 0.00782 ± 6.05558e-05 (W 6.21546e-05) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007559 ± 4.0501e-05 (W 5.634e-05) | 0.010879 ± 0.000157386 (W 4.4523e-05) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.014509 ± 7.20902e-05 (W 5.33976e-05) | 0.020209 ± 0.000172143 (W 0.000371182) | 0.01777 ± 5.68624e-05 (W 0.000104309) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01753 ± 8.27063e-05 (W 7.99081e-05) | 0.023639 ± 0.00021997 (W 0.000173333) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.024739 ± 0.000438634 (W 0.000168933) | 0.040559 ± 0.00200734 (W 0.00183101) | 0.039088 ± 0.000221217 (W 0.000491584) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.029699 ± 0.000651312 (W 0.000149432) | 0.045179 ± 0.00225235 (W 0.0019384) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.085247 ± 0.000319891 (W 0.000482589) | 0.169285 ± 0.00131112 (W 0.0147778) | 0.134836 ± 0.000438076 (W 0.0018961) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.103787 ± 0.00146715 (W 0.000345821) | 0.192974 ± 0.00348311 (W 0.00858287) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.372908 ± 0.00350998 (W 0.00164159) | 0.575372 ± 0.00963482 (W 0.0305015) | 0.65813 ± 0.00753863 (W 0.00270978) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.430937 ± 0.00117961 (W 0.00243073) | 0.65134 ± 0.00446883 (W 0.0319505) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0042 ± 2.51661e-05 (W 3.96888e-05) | 0.00448 ± 5.7735e-06 (W 4.52769e-05) | 0.00486 ± 1e-05 (W 3.27109e-05) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00522 ± 2.46374e-05 (W 2.77489e-05) | 0.005289 ± 6.22923e-05 (W 5.82168e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01488 ± 0.000129693 (W 6.00608e-05) | 0.016479 ± 0.000144523 (W 0.000369278) | 0.018069 ± 9.53939e-05 (W 7.31594e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01736 ± 0.000151461 (W 0.000151513) | 0.01943 ± 7.01926e-05 (W 0.000751116) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02779 ± 8.31084e-05 (W 0.00017931) | 0.035598 ± 0.000219204 (W 0.000233067) | 0.040588 ± 1.12694e-05 (W 9.41817e-05) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.039639 ± 0.000170608 (W 0.00155927) | 0.044489 ± 0.000301054 (W 0.00160313) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045008 ± 0.000326951 (W 0.000226003) | 0.070698 ± 0.000809673 (W 0.00293995) | 0.062008 ± 0.000320052 (W 0.00023403) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.054749 ± 0.000224678 (W 0.000306472) | 0.078457 ± 0.00100626 (W 0.00173822) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.160995 ± 0.000791707 (W 0.000685587) | 0.33654 ± 0.00341837 (W 0.00768044) | 0.227963 ± 0.000851959 (W 0.00109317) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.203763 ± 0.001552 (W 0.00154225) | 0.365038 ± 0.00180705 (W 0.00645325) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.684339 ± 0.00218923 (W 0.00286201) | 1.57308 ± 0.0349545 (W 0.0509395) | 1.13376 ± 0.00141911 (W 0.00353863) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.55977 ± 0.0104126 (W 0.00302985) | 1.65429 ± 0.0307111 (W 0.0517926) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00867 ± 0.000135537 (W 6.95859e-05) | 0.00683 ± 2.08167e-05 (W 3.18151e-05) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010249 ± 4.20357e-05 (W 5.86276e-05) | 0.00745 ± 6e-05 (W 7.82445e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.036448 ± 0.000284676 (W 0.000727736) | 0.031319 ± 0.000104403 (W 0.000231257) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.036989 ± 0.000297041 (W 0.000207786) | 0.030889 ± 0.000151438 (W 0.000230369) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.076467 ± 0.000744869 (W 0.000909524) | 0.079298 ± 0.000315083 (W 0.000921377) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.113797 ± 0.000609617 (W 0.00110179) | 0.078208 ± 0.00165657 (W 0.0016603) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.128066 ± 0.00106829 (W 0.00131761) | 0.366509 ± 0.00174649 (W 0.00228258) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.211043 ± 0.00159768 (W 0.00155665) | 0.181455 ± 0.00265136 (W 0.00179649) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.488214 ± 0.000838628 (W 0.00193271) | 2.74427 ± 0.00952962 (W 0.0854574) | - | 🔵 colmat 5.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.887962 ± 0.00230407 (W 0.00300457) | 1.03755 ± 0.126568 (W 0.00631338) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.16629 ± 0.00297985 (W 0.00328435) | 10.8189 ± 0.375864 (W 0.490042) | - | 🔵 colmat 4.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 3.71637 ± 0.0253625 (W 0.0116763) | 5.02185 ± 0.0195644 (W 0.054951) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.343899 ± 0.000595343 (W 0.00123137) | 0.818535 ± 0.0886048 (W 0.0090434) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.374279 ± 0.00524221 (W 0.0014766) | 0.459546 ± 0.00572669 (W 0.00182896) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.47594 ± 0.127945 (W 0.021913) | 41.683 ± 0.407949 (W 0.141108) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.9066 ± 0.0474895 (W 0.0509081) | 17.2795 ± 0.192632 (W 0.0273437) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.65511 ± 0.182251 (W 0.0425878) | 31.853 ± 15.4676 (W 0.756038) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 7.8794 ± 0.00827291 (W 0.0258324) | 13.679 ± 4.88999 (W 1.16192) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.161825 ± 0.00108171 (W 0.00105556) | 1.15828 ± 0.239928 (W 0.180002) | - | 🔵 colmat 7.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.232333 ± 0.000552479 (W 0.00133034) | 0.33865 ± 0.00425619 (W 0.0308819) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00415 ± 0.000158745 (W 2.33923e-05) | 0.00853 ± 1.58219e-05 (W 2.24767e-05) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00374 ± 0.000119304 (W 5.78792e-05) | 0.00348 ± 2.64575e-05 (W 4.3589e-05) | - | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.018299 ± 0.000130128 (W 4.28287e-05) | 0.067438 ± 0.000106927 (W 0.000272779) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01851 ± 5.04017e-05 (W 0.000104102) | 0.020169 ± 4.59384e-05 (W 6.02769e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043428 ± 0.000540469 (W 0.000186358) | 0.103907 ± 0.0100015 (W 0.0655905) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.044408 ± 0.000242962 (W 0.0002011) | 0.049789 ± 0.000395235 (W 0.000377397) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.072568 ± 0.000436292 (W 0.00025912) | 0.491915 ± 0.000608167 (W 0.001281) | - | 🔵 colmat 6.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.083847 ± 0.000310559 (W 0.000200505) | 0.105957 ± 0.000514808 (W 0.00242251) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.265851 ± 0.00232744 (W 0.00117458) | 1.18279 ± 0.00640992 (W 0.0613605) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.299731 ± 0.000652253 (W 0.00132589) | 0.495335 ± 0.00802945 (W 0.0045799) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.03135 ± 0.00307831 (W 0.00215637) | 2.86377 ± 0.012735 (W 0.0738204) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.42443 ± 0.0122254 (W 0.0093366) | 2.15491 ± 0.0445817 (W 0.0341626) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00875 ± 4.17971e-05 (W 7.15905e-05) | 0.007539 ± 5.55608e-05 (W 3.63483e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01131 ± 7.2111e-05 (W 6.90666e-05) | 0.008559 ± 3.09892e-05 (W 5.25852e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031369 ± 0.000266333 (W 0.000218975) | 0.032699 ± 0.000351188 (W 0.000176409) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.038268 ± 5.55908e-05 (W 0.00012997) | 0.032439 ± 0.000162583 (W 0.000143283) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.064498 ± 0.000323471 (W 0.000421746) | 0.079718 ± 0.000265174 (W 0.000830461) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.075668 ± 0.000679883 (W 0.000262664) | 0.080127 ± 0.000561991 (W 0.00122776) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.105817 ± 0.000549618 (W 0.000593747) | 0.253892 ± 0.00112418 (W 0.00374946) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.133776 ± 0.000349615 (W 0.000570991) | 0.174424 ± 0.00214584 (W 0.00236497) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.471806 ± 0.00421208 (W 0.00180906) | 2.14276 ± 0.0292516 (W 0.0397327) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.538713 ± 0.00437858 (W 0.00222816) | 0.915388 ± 0.0147932 (W 0.0119461) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.10224 ± 0.00592431 (W 0.00431684) | 8.60887 ± 0.366772 (W 0.179163) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.78433 ± 0.0141958 (W 0.0856548) | 4.86981 ± 0.0264298 (W 0.0451833) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.007759 ± 4.10731e-05 (W 4.6339e-05) | 0.00643 ± 2.08167e-05 (W 2.85167e-05) | 0.00684 ± 5.45619e-05 (W 7.38932e-05) | 🔴 colmat 1.21× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00894 ± 0.00010116 (W 7.03861e-05) | 0.0075 ± 9.11062e-05 (W 6.77215e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02912 ± 0.000118196 (W 0.000322831) | 0.026319 ± 0.000185518 (W 7.27482e-05) | 0.029799 ± 5.7735e-06 (W 0.000127867) | 🔴 colmat 1.11× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.032809 ± 0.000417892 (W 0.000230285) | 0.029799 ± 0.00019 (W 0.000120623) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.058208 ± 0.000341541 (W 0.00037526) | 0.068408 ± 0.00016773 (W 0.000687304) | 0.076658 ± 8.31084e-05 (W 0.000150028) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.103786 ± 0.000132503 (W 0.000855249) | 0.075968 ± 0.000186807 (W 0.0014921) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.104917 ± 0.000439477 (W 0.000439295) | 0.145076 ± 0.00088635 (W 0.00199407) | 0.114066 ± 0.00021166 (W 0.000672106) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.196564 ± 0.0020923 (W 0.00170238) | 0.156445 ± 0.00171305 (W 0.00319304) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.421467 ± 0.00231157 (W 0.00289658) | 0.717917 ± 0.00715933 (W 0.0058703) | 0.556103 ± 0.00329863 (W 0.00250698) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.815685 ± 0.00260845 (W 0.00275382) | 0.763917 ± 0.0145809 (W 0.0116255) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.95377 ± 0.00392016 (W 0.00486266) | 2.97206 ± 0.0232718 (W 0.0625936) | 2.22289 ± 0.0106098 (W 0.00500573) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.41834 ± 0.00499919 (W 0.00762621) | 3.16199 ± 0.0295326 (W 0.0582056) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.275171 ± 0.00185193 (W 0.00226975) | 0.360329 ± 0.00118682 (W 0.00176063) | 0.290201 ± 0.001221 (W 0.00136551) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.05× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31631 ± 0.000899185 (W 0.00171218) | 0.391257 ± 0.00397351 (W 0.00176002) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.27018 ± 0.214232 (W 0.0163892) | 7.79749 ± 0.0143524 (W 0.0134895) | 9.8168 ± 0.201005 (W 0.0088209) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 6.85004 ± 0.178883 (W 0.0163128) | 8.41945 ± 0.274842 (W 0.0287657) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.5383 ± 0.0074976 (W 0.00996679) | 7.77734 ± 0.0226976 (W 0.404883) | 13.4545 ± 0.00904308 (W 0.0166959) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-openblas` |  |
| `lu/256x4096/b1 [api-inclusive]` | 5.18787 ± 0.00867357 (W 0.0178058) | 7.90839 ± 0.609145 (W 0.786916) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.135156 ± 0.000775951 (W 0.000348353) | 0.188084 ± 0.000157162 (W 0.03074) | 0.394009 ± 0.000554181 (W 0.00104444) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.92× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.164145 ± 0.000753193 (W 0.000783186) | 0.212664 ± 0.0166955 (W 0.0198629) | - | 🔵 colmat 1.30× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00294 ± 3.15753e-05 (W 1.91364e-05) | 0.00298 ± 2.08167e-05 (W 1.94936e-05) | 0.00328 ± 9.16515e-05 (W 3.32596e-05) | · | 🔵 colmat 1.12× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00371 ± 2.3388e-05 (W 4.67033e-05) | 0.00349 ± 1.1547e-05 (W 4.15933e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.0151 ± 8.38272e-05 (W 6.00358e-05) | 0.01825 ± 7.45453e-05 (W 2.73002e-05) | 0.018319 ± 0.000164418 (W 0.000355724) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01833 ± 9.84886e-05 (W 0.000135068) | 0.019979 ± 4.95681e-05 (W 5.2281e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.038199 ± 0.0001295 (W 0.000211727) | 0.045339 ± 0.000147986 (W 0.00093168) | 0.042989 ± 0.000536424 (W 0.000428977) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.044098 ± 0.000194449 (W 0.000129249) | 0.049209 ± 0.000706201 (W 0.000569528) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066237 ± 0.000244562 (W 0.000200248) | 0.090887 ± 0.000556507 (W 0.00209164) | 0.063478 ± 0.000687241 (W 0.00056899) | 🔵 colmat 1.37× faster than `faer` | · |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.076257 ± 0.000175244 (W 0.00024334) | 0.099387 ± 0.00244733 (W 0.00189584) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.241602 ± 0.00250593 (W 0.00126112) | 0.358399 ± 0.00183115 (W 0.00460844) | 0.286982 ± 0.00777224 (W 0.00203512) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.271482 ± 0.00050778 (W 0.000825786) | 0.408956 ± 0.00224961 (W 0.00435488) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.968857 ± 0.0452327 (W 0.00168282) | 1.29483 ± 0.0447132 (W 0.0419572) | 1.47973 ± 0.0117502 (W 0.00421071) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.26435 ± 0.015961 (W 0.00548838) | 1.40538 ± 0.00625029 (W 0.0470066) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.008259 ± 5.34821e-05 (W 3.24068e-05) | 0.006979 ± 5.00033e-05 (W 5.4582e-05) | 0.00765 ± 5.7735e-06 (W 5.30773e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.08× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00985 ± 7.2111e-05 (W 3.91829e-05) | 0.00852 ± 9.48701e-05 (W 7.71447e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.029899 ± 0.000237557 (W 0.000174986) | 0.028019 ± 3.05505e-05 (W 6.42651e-05) | 0.032579 ± 2.36714e-05 (W 5.48562e-05) | 🔴 colmat 1.07× slower than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n64/b1 [api-inclusive]` | 0.033409 ± 0.000145029 (W 0.000395664) | 0.03133 ± 0.000217716 (W 6.97854e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.058558 ± 0.000395517 (W 0.000311047) | 0.069698 ± 0.000365285 (W 0.00101872) | 0.082218 ± 9.58662e-05 (W 8.71568e-05) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.103897 ± 0.00139638 (W 0.0018732) | 0.076698 ± 0.00112853 (W 0.00128805) | - | 🔴 colmat 1.35× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.104656 ± 0.000574375 (W 0.000507809) | 0.136516 ± 0.000776209 (W 0.00278564) | 0.114276 ± 0.00037072 (W 0.0010137) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.197163 ± 0.00205462 (W 0.00212765) | 0.152815 ± 0.00059925 (W 0.00139175) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.407366 ± 0.00187641 (W 0.00167296) | 0.603461 ± 0.0108529 (W 0.0111795) | 0.565122 ± 0.00177302 (W 0.00230946) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.469045 ± 0.000972178 (W 0.00167563) | 0.689376 ± 0.00621198 (W 0.00862015) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.89653 ± 0.00602394 (W 0.00447384) | 2.74866 ± 0.0144553 (W 0.0416049) | 2.24512 ± 0.00162538 (W 0.00452495) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.3681 ± 0.00967614 (W 0.00597323) | 3.02801 ± 0.0328421 (W 0.0372443) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.0042 ± 2.08167e-05 (W 2.88097e-05) | 0.00509 ± 5.7735e-06 (W 2.65556e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00546 ± 1.73205e-05 (W 4.03733e-05) | 0.00466 ± 0.000120968 (W 7.61656e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01334 ± 5.55908e-05 (W 4.80552e-05) | 0.022919 ± 4.09919e-05 (W 0.000303949) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01735 ± 5.19615e-06 (W 6.78403e-05) | 0.01693 ± 0.000306649 (W 0.000617976) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.034928 ± 0.000794708 (W 0.000813186) | 0.057998 ± 0.000254231 (W 0.000626883) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036518 ± 0.000222614 (W 0.000264627) | 0.039149 ± 0.000310215 (W 0.000271417) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.062148 ± 0.000908625 (W 0.00134775) | 0.115367 ± 0.000392378 (W 0.00154189) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.063188 ± 0.00023029 (W 0.000315622) | 0.076498 ± 0.0015626 (W 0.000602529) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.175005 ± 0.00120628 (W 0.00353317) | 0.968076 ± 0.0231079 (W 0.0213507) | - | 🔵 colmat 5.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.289031 ± 0.000641514 (W 0.00250836) | 0.376148 ± 0.0031555 (W 0.00597687) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.688659 ± 0.0017549 (W 0.00252078) | 5.05897 ± 0.0769556 (W 0.192853) | - | 🔵 colmat 7.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.21343 ± 0.0112961 (W 0.00757149) | 2.19586 ± 0.172863 (W 0.0360888) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.135506 ± 0.00158863 (W 0.00147303) | 0.520973 ± 0.00159811 (W 0.00484715) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.159575 ± 0.000536128 (W 0.000940548) | 0.197133 ± 0.00213504 (W 0.0034339) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.03765 ± 0.00648697 (W 0.0147238) | 15.7699 ± 0.110217 (W 0.0339414) | - | 🔵 colmat 7.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.84632 ± 0.0455138 (W 0.0383752) | 4.87746 ± 0.0137378 (W 0.00934589) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.97614 ± 0.0034048 (W 0.00349376) | 22.4024 ± 5.26707 (W 3.98683) | - | 🔵 colmat 22.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.31808 ± 0.0536998 (W 0.051459) | 9.35624 ± 1.63735 (W 0.221296) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.051049 ± 0.000228014 (W 0.000439017) | 1.09083 ± 0.260916 (W 0.209221) | - | 🔵 colmat 21.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126806 ± 0.000865748 (W 0.000332976) | 0.226923 ± 0.00545815 (W 0.00977032) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.002339 ± 3.80832e-05 (W 2.48998e-05) | 0.0026 ± 3.21455e-05 (W 1.64317e-05) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00193 ± 1.52753e-05 (W 2.44949e-05) | 0.0017 ± 1.52753e-05 (W 2.15221e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01009 ± 6.02771e-05 (W 3.59889e-05) | 0.01886 ± 2.12211e-05 (W 1.22597e-05) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00765 ± 9.50438e-06 (W 4.21806e-05) | 0.0067 ± 2.02567e-05 (W 3.2836e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.017809 ± 4.08697e-05 (W 3.19108e-05) | 0.029939 ± 0.000128582 (W 0.0279763) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014469 ± 7.68136e-05 (W 5.98189e-05) | 0.017149 ± 0.000188566 (W 0.000315902) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030209 ± 9.53939e-05 (W 5.50454e-05) | 0.120086 ± 0.0372842 (W 0.0282275) | - | 🔵 colmat 3.98× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.026849 ± 0.000307523 (W 0.000202867) | 0.031419 ± 0.000422532 (W 0.000710706) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.093347 ± 0.0010714 (W 0.000444038) | 0.32954 ± 0.0602838 (W 0.0535877) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.108137 ± 0.00142493 (W 0.00138029) | 0.174335 ± 0.000731353 (W 0.00389469) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.380398 ± 0.00330061 (W 0.00367867) | 0.943321 ± 0.0491483 (W 0.0642175) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.401168 ± 0.0015549 (W 0.0027115) | 0.696829 ± 0.00638241 (W 0.0150074) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0048 ± 2.51661e-05 (W 3.68673e-05) | 0.00554 ± 2.00083e-05 (W 2.70592e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00638 ± 4.50925e-05 (W 1.9084e-05) | 0.005279 ± 4.0501e-05 (W 2.58844e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.013199 ± 3.40637e-05 (W 8.42573e-05) | 0.023839 ± 0.0006274 (W 0.000335369) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018549 ± 0.000133418 (W 8.08721e-05) | 0.017369 ± 0.00012741 (W 0.000462817) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029549 ± 0.000579396 (W 0.0005545) | 0.056498 ± 0.00101264 (W 0.000262511) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038559 ± 0.000230153 (W 0.000220209) | 0.038229 ± 0.000353034 (W 0.000251575) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045829 ± 0.000365923 (W 0.000718459) | 0.109446 ± 0.00368066 (W 0.00172596) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.061638 ± 0.000453909 (W 0.000290314) | 0.076917 ± 0.000198948 (W 0.00132583) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.167915 ± 0.00107764 (W 0.000845931) | 0.676009 ± 0.00378017 (W 0.00873429) | - | 🔵 colmat 4.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.209643 ± 0.000664254 (W 0.00109029) | 0.362119 ± 0.00152004 (W 0.00929659) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.653139 ± 0.00100492 (W 0.00255778) | 3.9281 ± 0.10846 (W 0.134537) | - | 🔵 colmat 6.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 0.858024 ± 0.0207348 (W 0.0270528) | 1.78828 ± 0.0532575 (W 0.0201062) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00322 ± 2.51661e-05 (W 3.71376e-05) | 0.00365 ± 1.52753e-05 (W 1.64317e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00413 ± 3.21455e-05 (W 3.15785e-05) | 0.0044 ± 1.1547e-05 (W 5.09902e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01142 ± 0.000141846 (W 0.000123326) | 0.014239 ± 0.000525678 (W 0.000348626) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013219 ± 0.000137369 (W 0.000213767) | 0.0162 ± 6.02522e-05 (W 0.000476581) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02419 ± 9.61787e-05 (W 0.00021842) | 0.033729 ± 8.73689e-05 (W 0.00039436) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026719 ± 4.04145e-05 (W 0.0002254) | 0.036818 ± 0.000667868 (W 0.000432894) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038509 ± 0.000525871 (W 0.000315115) | 0.064378 ± 0.000434089 (W 0.000708576) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.047419 ± 0.00034 (W 0.000555737) | 0.072158 ± 0.000126623 (W 0.00109455) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.126976 ± 0.000837397 (W 0.000800481) | 0.28093 ± 0.0027795 (W 0.00671006) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.220553 ± 0.00112799 (W 0.00215197) | 0.30852 ± 0.00304308 (W 0.00951939) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.531072 ± 0.000547532 (W 0.00308737) | 1.18623 ± 0.0283745 (W 0.0460676) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 0.924291 ± 0.00261189 (W 0.00383132) | 1.27774 ± 0.0243978 (W 0.0453647) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.084938 ± 0.000559294 (W 0.000738706) | 0.155065 ± 0.00142242 (W 0.00155143) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.093997 ± 0.000621396 (W 0.00104565) | 0.162905 ± 0.000511234 (W 0.00186661) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.39297 ± 0.00364401 (W 0.00446928) | 2.51056 ± 0.00587098 (W 0.0107613) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.53529 ± 0.00740458 (W 0.00221755) | 2.66269 ± 0.00982958 (W 0.0129231) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.02184 ± 0.00933707 (W 0.00131425) | 1.46827 ± 0.114018 (W 0.136499) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.13405 ± 0.00453058 (W 0.00463061) | 1.63596 ± 0.0893968 (W 0.111396) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.050209 ± 0.000309349 (W 0.000332611) | 0.076407 ± 0.000621547 (W 0.00969434) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.057488 ± 0.000327063 (W 0.000241943) | 0.085498 ± 0.00731772 (W 0.00886352) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00145 ± 1.1547e-05 (W 1.97028e-05) | 0.00128 ± 5.7735e-06 (W 1.94936e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0019 ± 5.7735e-06 (W 2.38747e-05) | 0.00164 ± 0 (W 2.94958e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00649 ± 2.88675e-05 (W 1.66193e-05) | 0.005629 ± 1.47309e-05 (W 3.27292e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00755 ± 8.14453e-05 (W 6.59712e-05) | 0.00653 ± 1.52753e-05 (W 4.61433e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.012019 ± 3.5171e-05 (W 4.05993e-05) | 0.01386 ± 0.000126623 (W 0.000392255) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.014229 ± 3.61985e-05 (W 6.37126e-05) | 0.0162 ± 0.000342136 (W 0.000445203) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.021679 ± 0.000353238 (W 0.000374587) | 0.024679 ± 0.00183222 (W 0.0011635) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.026129 ± 0.000198948 (W 0.000196896) | 0.029179 ± 0.00105044 (W 0.000851417) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.071018 ± 0.000407799 (W 0.000423344) | 0.134026 ± 0.00150705 (W 0.00618993) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.084438 ± 0.000554106 (W 0.000308036) | 0.146635 ± 0.00202347 (W 0.00473273) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.235063 ± 0.0014648 (W 0.00119472) | 0.408887 ± 0.0192947 (W 0.0281523) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.291961 ± 0.00204686 (W 0.0010913) | 0.456546 ± 0.00942711 (W 0.0218212) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00408 ± 3.05014e-05 (W 2.99199e-05) | 0.00398 ± 5.7735e-06 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00508 ± 2.3094e-05 (W 5.98348e-05) | 0.00494 ± 2.51661e-05 (W 3.87582e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.012099 ± 0.000488501 (W 6.18086e-05) | 0.01472 ± 5.04017e-05 (W 7.39074e-05) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0141 ± 0.000100683 (W 0.000100897) | 0.016399 ± 7.01926e-05 (W 0.000135482) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025009 ± 0.000121533 (W 0.000193355) | 0.032499 ± 0.000186815 (W 0.000194474) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028689 ± 4.53909e-05 (W 0.000175046) | 0.036429 ± 9.29157e-05 (W 0.000427647) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.038989 ± 0.000251462 (W 0.000190037) | 0.061998 ± 0.00057376 (W 0.00108119) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044329 ± 0.000186815 (W 0.000263143) | 0.069968 ± 0.000992321 (W 0.000942909) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.121236 ± 0.000895721 (W 0.000342826) | 0.272162 ± 0.0034951 (W 0.00641172) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.142145 ± 0.0003753 (W 0.000771286) | 0.291561 ± 0.00268286 (W 0.00636351) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.475305 ± 0.00196984 (W 0.00193981) | 1.09872 ± 0.0040572 (W 0.0444367) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.90804 ± 0.00503649 (W 0.00457799) | 1.21302 ± 0.00895771 (W 0.0372922) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00673 ± 3.99625e-05 (W 5.80965e-05) | 0.00658 ± 1e-05 (W 4.02765e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00823 ± 3.84318e-05 (W 6.10516e-05) | 0.00643 ± 2.3094e-05 (W 8.82508e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.026579 ± 0.00023516 (W 0.000377983) | 0.029559 ± 0.000106927 (W 0.000227046) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.027469 ± 0.000180093 (W 0.000190253) | 0.025099 ± 0.000151767 (W 0.000693449) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.059708 ± 0.00122748 (W 0.00112201) | 0.072628 ± 0.000327465 (W 0.000890232) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.063348 ± 0.000338083 (W 0.00140837) | 0.060328 ± 0.000213378 (W 0.00146475) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.098557 ± 0.000973242 (W 0.000957147) | 0.199113 ± 0.000332085 (W 0.00199494) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.094497 ± 0.000512868 (W 0.000342608) | 0.121686 ± 0.00129263 (W 0.00179681) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.337339 ± 0.00201803 (W 0.00165439) | 1.56592 ± 0.0327127 (W 0.0319639) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.542503 ± 0.00168161 (W 0.00319733) | 0.564073 ± 0.00803034 (W 0.00405002) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.50418 ± 0.00243401 (W 0.00494712) | 9.53852 ± 0.226806 (W 0.29722) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.42117 ± 0.0100064 (W 0.00485892) | 4.03943 ± 0.0269942 (W 0.0513108) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.285821 ± 0.000633822 (W 0.00170147) | 0.601241 ± 0.000501099 (W 0.00243736) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30774 ± 0.000855044 (W 0.00165488) | 0.3154 ± 0.00436689 (W 0.00173032) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.99655 ± 0.0106488 (W 0.0144822) | 21.9693 ± 0.208695 (W 0.0516256) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.07707 ± 0.0701093 (W 0.0718988) | 8.99139 ± 0.0172026 (W 0.0177858) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.68463 ± 0.0182828 (W 0.00423717) | 35.5721 ± 8.04158 (W 7.18341) | - | 🔵 colmat 13.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.54506 ± 0.0156679 (W 0.0268004) | 9.32278 ± 0.728053 (W 0.559302) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.115577 ± 0.000410163 (W 0.00151921) | 1.18923 ± 0.264149 (W 0.269979) | - | 🔵 colmat 10.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.180514 ± 0.000753525 (W 0.000935416) | 0.32031 ± 0.0131429 (W 0.0174273) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.008519 ± 2.02567e-05 (W 4.26169e-05) | 0.00745 ± 1e-05 (W 1.80056e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008109 ± 5.7735e-07 (W 5.68261e-05) | 0.008039 ± 2.52389e-05 (W 4.85211e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046929 ± 0.000182483 (W 0.000137834) | 0.058888 ± 8.14453e-05 (W 2.79857e-05) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044629 ± 0.00011537 (W 0.000137278) | 0.044608 ± 0.000115659 (W 0.000146807) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070078 ± 2e-05 (W 0.000129086) | 0.085787 ± 0.0134404 (W 0.0839617) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.067438 ± 0.000138564 (W 0.000221041) | 0.071827 ± 0.000243599 (W 0.000427195) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.120436 ± 0.000290741 (W 0.000215245) | 0.343979 ± 0.00156027 (W 0.102632) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.120546 ± 0.000345775 (W 0.000371712) | 0.131946 ± 0.00103286 (W 0.00178349) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.351099 ± 0.00226725 (W 0.00271667) | 0.837712 ± 0.0953811 (W 0.161653) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.344929 ± 0.00109185 (W 0.00121296) | 0.432016 ± 0.00302066 (W 0.00540652) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11599 ± 0.00746263 (W 0.00281764) | 2.32387 ± 0.141386 (W 0.191618) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09661 ± 0.00525554 (W 0.00318496) | 1.98145 ± 0.0133474 (W 0.047785) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00726 ± 5.45008e-05 (W 5.90271e-05) | 0.00727 ± 3.21455e-05 (W 4.33843e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00908 ± 6.80686e-05 (W 6.85215e-05) | 0.00741 ± 1.48436e-05 (W 4.13667e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.024319 ± 0.000141539 (W 0.00030299) | 0.030889 ± 0.000110151 (W 0.000362395) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.028959 ± 0.000215019 (W 0.000159593) | 0.026369 ± 0.000138684 (W 0.00040711) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.050598 ± 0.000196044 (W 0.000609623) | 0.071168 ± 3.05505e-05 (W 0.00036044) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.064768 ± 9.50438e-05 (W 0.00144084) | 0.060048 ± 0.000136273 (W 0.000432921) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.072617 ± 0.0001505 (W 0.000476443) | 0.162495 ± 0.00184153 (W 0.00212942) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.094797 ± 0.000410159 (W 0.00027218) | 0.120506 ± 0.000505193 (W 0.00135946) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.31812 ± 0.000297377 (W 0.00107512) | 1.16984 ± 0.0169547 (W 0.0246433) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.364138 ± 0.00116029 (W 0.00154597) | 0.520933 ± 0.0040474 (W 0.00717947) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38047 ± 0.0004775 (W 0.0042527) | 7.12141 ± 0.112906 (W 0.218157) | - | 🔵 colmat 5.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.65204 ± 0.00325724 (W 0.00447831) | 3.7914 ± 0.0474728 (W 0.0375192) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00579 ± 3.05505e-05 (W 6.94924e-05) | 0.00521 ± 6.02522e-05 (W 2.23652e-05) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00694 ± 7.63763e-05 (W 7.27544e-05) | 0.006149 ± 5.50757e-06 (W 7.01014e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.02012 ± 9.53432e-05 (W 0.000126536) | 0.021449 ± 0.000147986 (W 0.000416556) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.022619 ± 0.000176154 (W 0.000140351) | 0.024299 ± 0.000169873 (W 0.000628817) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.042679 ± 0.000366329 (W 0.000201368) | 0.048398 ± 0.000445743 (W 0.000778919) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.052968 ± 0.00038 (W 0.00137536) | 0.058378 ± 0.000557165 (W 0.00199267) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.068978 ± 0.000679456 (W 0.000479024) | 0.095977 ± 0.000669104 (W 0.00157638) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.076888 ± 0.000406735 (W 0.000512777) | 0.106826 ± 0.000956786 (W 0.000620265) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.275682 ± 0.00109023 (W 0.00127258) | 0.422237 ± 0.00152967 (W 0.00848064) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.464936 ± 0.00166355 (W 0.00165546) | 0.465416 ± 0.00206868 (W 0.00382095) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.30201 ± 0.0012135 (W 0.00385278) | 1.87931 ± 0.034366 (W 0.0493487) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.10003 ± 0.0128771 (W 0.00374408) | 2.00356 ± 0.0293195 (W 0.0279227) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.220373 ± 0.000978146 (W 0.00111885) | 0.241932 ± 0.00135462 (W 0.00127734) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.239133 ± 0.000475857 (W 0.00140064) | 0.259391 ± 0.00065088 (W 0.00167162) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.10513 ± 0.0164493 (W 0.00896224) | 4.65184 ± 0.00542023 (W 0.00426387) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.32913 ± 0.00871706 (W 0.00990703) | 4.86386 ± 0.00499753 (W 0.00683775) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.69292 ± 0.00320848 (W 0.00484962) | 3.21097 ± 0.186478 (W 0.212986) | - | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.72 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.94359 ± 0.00390578 (W 0.00728673) | 3.43284 ± 0.0971958 (W 0.154133) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.094247 ± 0.000635531 (W 0.000226877) | 0.136736 ± 0.0108243 (W 0.0186137) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.108957 ± 0.000373484 (W 0.000387106) | 0.134226 ± 0.0179116 (W 0.0230462) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00762 ± 1.1547e-05 (W 3.37979e-05) | 0.00761 ± 2.0502e-05 (W 2.77705e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00811 ± 1e-05 (W 4.85407e-05) | 0.00803 ± 3.21455e-05 (W 4.84593e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043289 ± 7.76745e-05 (W 0.000150347) | 0.043299 ± 0.000115326 (W 0.000114967) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044569 ± 0.000153731 (W 0.000131283) | 0.044449 ± 9.29157e-05 (W 0.000150161) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.063808 ± 8.73689e-05 (W 0.000149766) | 0.067548 ± 0.000365923 (W 0.000236312) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.066958 ± 0.0002 (W 0.000182346) | 0.071258 ± 0.000231805 (W 0.000309678) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111116 ± 0.000291433 (W 0.000152129) | 0.123746 ± 0.00220494 (W 0.00254338) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116477 ± 0.000137394 (W 0.000128434) | 0.129096 ± 0.000135795 (W 0.000763745) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.29612 ± 0.000466512 (W 0.00115226) | 0.364937 ± 0.00343503 (W 0.0068224) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31729 ± 0.00137488 (W 0.000696173) | 0.391848 ± 0.00173306 (W 0.0101698) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.890683 ± 0.00129927 (W 0.00117025) | 1.0739 ± 0.0416932 (W 0.0457491) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.981267 ± 0.00932859 (W 0.00336165) | 1.14961 ± 0.0279263 (W 0.0336276) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00639 ± 1.52753e-05 (W 2.795e-05) | 0.00605 ± 2.88675e-05 (W 2.91239e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00759 ± 6.1101e-05 (W 4.83963e-05) | 0.00688 ± 3.05505e-05 (W 3.99412e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.021279 ± 9.56399e-05 (W 0.000137507) | 0.02237 ± 7.95005e-05 (W 0.000365447) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.024069 ± 0.000200749 (W 0.000133257) | 0.025419 ± 6.4291e-05 (W 9.04223e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.042688 ± 9.34897e-05 (W 9.30177e-05) | 0.049178 ± 0.000266721 (W 0.000266716) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.054249 ± 0.000563205 (W 0.000343819) | 0.058558 ± 0.000173926 (W 0.00140815) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.067608 ± 0.000630661 (W 0.000261163) | 0.095837 ± 0.00100732 (W 0.00238516) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.078197 ± 0.000922052 (W 0.000285018) | 0.106116 ± 0.000876377 (W 0.00182218) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.251302 ± 0.001295 (W 0.00134525) | 0.396576 ± 0.000765241 (W 0.00796332) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.296261 ± 0.000298027 (W 0.000795448) | 0.429096 ± 0.00204461 (W 0.00683268) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.16086 ± 0.00318428 (W 0.00673401) | 1.65269 ± 0.0107997 (W 0.0410288) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.03173 ± 0.0164662 (W 0.00467261) | 1.78851 ± 0.025153 (W 0.0364815) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

linalg-tall: Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `solve/1024x64`, `solve/4096x256`.

linalg-wide: Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `solve/256x4096`, `solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `b21e217ba50db8272ba0fc9c7cb542c4bbf1168f`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `63b8564dde98e45821255bca529342826e61660f1893123723c555246d15fe4b`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/small-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-small-openblas-t4-all`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261225T175848Z-p276.2-small-openblas-t4-all/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
- `colmat` as built in this run: `colmat` (the provider in the measured revision; see library and upstream above)
- `faer` as built in this run: `faer` (the provider in the measured revision; see library and upstream above)
- `lapack-openblas` as built in this run: linked static; openblas 0.3.32; kernel dispatched to `Cooperlake`; pthread threading; config `OpenBLAS 0.3.32 DYNAMIC_ARCH NO_AFFINITY Cooperlake MAX_THREADS=16`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 4T: min 2000000 kHz, mean 2883788.257 kHz, median 2968312.0 kHz; max 44.5 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4111 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (530 sample(s) across 18 cell(s); recorded; run kept).**
</details>

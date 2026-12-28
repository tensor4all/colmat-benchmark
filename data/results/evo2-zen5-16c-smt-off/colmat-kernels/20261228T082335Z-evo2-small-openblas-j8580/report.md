# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T08:42:37.760326Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.11%, worst 934.93% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 115 of 1060 engine cells exceed 5% and carry `!`; median within-process relative SD 0.67%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0012 ± 1e-05 (W 0.000122147) | 0.002139 ± 2.85832e-05 (W 0.000105977) | 0.00077 ± 1.1547e-05 (W 2.23607e-05) | 🔵 colmat 1.78× faster than `faer` | 🔴 colmat 1.56× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0025 ± 2.0502e-05 (W 2.78604e-05) | 0.010979 ± 8.06866e-05 (W 0.000811164) | 0.00573 ± 1.0504e-05 (W 2.90551e-05) | 🔵 colmat 4.39× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006019 ± 5.50757e-06 (W 2.50639e-05) | 0.037389 ± 0.00136275 (W 0.00810065) | 0.0193 ± 1.52753e-05 (W 4.33047e-05) | 🔵 colmat 6.21× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01418 ± 8.92767e-05 (W 8.33565e-05) | 0.046488 ± 0.00951622 (W 0.0113121) | 0.021309 ± 0.000331044 (W 0.000185535) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042239 ± 8.12219e-05 (W 0.000109322) | 0.078308 ± 0.00202338 (W 0.0031217) | 0.058689 ± 0.000555941 (W 0.0011759) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098447 ± 0.000482113 (W 0.000202104) | 0.113106 ± 0.00692312 (W 0.0140214) | 0.133606 ± 0.00169885 (W 0.00218511) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.96 of the difference) | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.32326 ± 0.000345302 (W 0.00130399) | 0.32791 ± 0.000878465 (W 0.00312827) | 0.407967 ± 0.00323654 (W 0.00430138) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.786175 ± 0.00191923 (W 0.00186134) | 0.785576 ± 0.00227615 (W 0.00380346) | 0.93692 ± 0.000504507 (W 0.00288257) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.61051 ± 0.00258895 (W 0.00746882) | 2.61015 ± 0.00514753 (W 0.00628741) | 3.0552 ± 0.0030636 (W 0.00774552) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.133306 ± 0.00038932 (W 0.000333059) | 0.187594 ± 0.00096241 (W 0.000590193) | 0.202524 ± 0.000411987 (W 0.000705521) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.148525 ± 0.00958429 (W 0.00961318) | 0.210583 ± 0.000239952 (W 0.00219849) | 0.209453 ± 0.000622857 (W 0.00191265) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100587 ± 0.000233082 (W 0.000282082) | 0.121796 ± 0.000445586 (W 0.000524948) | 0.139746 ± 0.000396586 (W 0.000692169) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.106927 ± 0.00138326 (W 0.000731382) | 0.119836 ± 0.000505332 (W 0.00125764) | 0.146615 ± 0.000326696 (W 0.000820122) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00124 ± 1.52753e-05 (W 2.77489e-05) | 0.002 ± 5.50757e-05 (W 0.000135898) | 0.00079 ± 1.1547e-05 (W 2.23607e-05) | 🔵 colmat 1.61× faster than `faer` | 🔴 colmat 1.57× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00256 ± 2.88675e-05 (W 3.79763e-05) | 0.011009 ± 0.000470234 (W 0.000718108) | 0.00575 ± 2.08167e-05 (W 2.61381e-05) | 🔵 colmat 4.30× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00601 ± 1.73205e-05 (W 3.39441e-05) | 0.037819 ± 0.000404269 (W 0.00708167) | 0.019069 ± 4.04145e-05 (W 2.92797e-05) | 🔵 colmat 6.29× faster than `faer` | 🔵 colmat 3.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.014209 ± 8.41249e-05 (W 5.63321e-05) | 0.044139 ± 0.00230771 (W 0.00963115) | 0.020709 ± 0.000370392 (W 0.000253961) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.042098 ± 8.16721e-05 (W 7.73065e-05) | 0.079078 ± 0.00134005 (W 0.00129373) | 0.057908 ± 0.00107593 (W 0.000913975) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.098486 ± 0.000262374 (W 0.000147986) | 0.113107 ± 0.00796025 (W 0.0122474) | 0.132736 ± 0.00167472 (W 0.00147733) | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.98 of the difference) | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.321589 ± 0.00538184 (W 0.00120232) | 0.327939 ± 0.00224349 (W 0.00564934) | 0.404737 ± 0.00447902 (W 0.00408659) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.784115 ± 0.000395769 (W 0.00333295) | 0.783225 ± 0.00202798 (W 0.00359705) | 0.93447 ± 0.00225366 (W 0.00158595) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 2.60963 ± 0.00843104 (W 0.00841522) | 2.60647 ± 0.00264394 (W 0.00843495) | 3.05081 ± 0.00800591 (W 0.0141076) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.096587 ± 0.000253574 (W 0.000339146) | 0.402427 ± 0.00294511 (W 0.00506352) | 0.170225 ± 0.00114972 (W 0.000506408) | 🔵 colmat 4.17× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.152455 ± 0.00931259 (W 0.00259213) | 0.184524 ± 0.000886397 (W 0.00138111) | 0.251352 ± 0.0174478 (W 0.00153008) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.108006 ± 0.000487361 (W 0.000516911) | 0.119156 ± 0.000685371 (W 0.000933084) | 0.146675 ± 0.000435431 (W 0.00107101) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100217 ± 0.000756611 (W 0.000334245) | 0.122136 ± 0.000810185 (W 0.000821918) | 0.140736 ± 0.000698665 (W 0.000395765) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0017 ± 3.21455e-05 (W 3.64692e-05) | 0.00326 ± 1.52753e-05 (W 2.73861e-05) | 0.00452 ± 1e-05 (W 1.79221e-05) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0071 ± 4.72582e-05 (W 5.18768e-05) | 0.01999 ± 0.00045193 (W 0.0015362) | 0.01104 ± 0.000159478 (W 0.000265822) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.020839 ± 3.51188e-05 (W 3.08917e-05) | 0.040399 ± 0.00465288 (W 0.00286871) | 0.031369 ± 0.0003747 (W 0.000572433) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047559 ± 0.00012822 (W 0.000150174) | 0.066418 ± 0.00151004 (W 0.00183583) | 0.068848 ± 0.000520801 (W 0.00047811) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.156535 ± 0.000590218 (W 0.000245418) | 0.160095 ± 0.000164044 (W 0.000753875) | 0.209244 ± 0.000991479 (W 0.00109571) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.372898 ± 0.00141143 (W 0.00189257) | 0.382838 ± 0.00069339 (W 0.00190858) | 0.493754 ± 0.00336543 (W 0.00163186) | · | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23672 ± 0.00210885 (W 0.00265289) | 1.23543 ± 0.000804105 (W 0.00356044) | 1.5996 ± 0.00506327 (W 0.00376804) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92495 ± 0.00541296 (W 0.00238921) | 2.92128 ± 0.00375751 (W 0.00191163) | 3.79373 ± 0.00604322 (W 0.0105048) | · | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.98703 ± 0.0122512 (W 0.010861) | 9.94429 ± 0.0140725 (W 0.00671494) | 12.6117 ± 0.00796276 (W 0.017363) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.390938 ± 0.0080421 (W 0.000876548) | 0.558022 ± 0.00228747 (W 0.00167199) | 0.656309 ± 0.00335988 (W 0.00111535) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.409447 ± 0.00189523 (W 0.00296021) | 0.490284 ± 0.00110259 (W 0.00596761) | 0.713277 ± 0.0388963 (W 0.00181282) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.375328 ± 0.00120012 (W 0.0017334) | 0.409167 ± 0.00573191 (W 0.00532407) | 0.499944 ± 0.000839522 (W 0.00111415) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.384208 ± 0.00218484 (W 0.00159749) | 0.396598 ± 0.00173168 (W 0.000905853) | 0.562653 ± 0.0020961 (W 0.00232142) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00165 ± 2.88675e-05 (W 3.70135e-05) | 0.003269 ± 5.50757e-06 (W 3.11448e-05) | 0.00452 ± 5.7735e-06 (W 1.67093e-05) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00706 ± 2.58908e-05 (W 3.24068e-05) | 0.019239 ± 0.000704074 (W 0.0030094) | 0.010889 ± 0.000314659 (W 0.000207917) | 🔵 colmat 2.73× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.02079 ± 0.000126083 (W 5.36871e-05) | 0.042039 ± 0.00045246 (W 0.0061111) | 0.031559 ± 0.000233024 (W 0.000418366) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.047509 ± 7.03586e-05 (W 4.48921e-05) | 0.064278 ± 0.00137791 (W 0.00172259) | 0.068747 ± 0.000103523 (W 0.000870337) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/192x192x192/b1` | 0.155785 ± 0.00069585 (W 0.000281425) | 0.159595 ± 0.000341223 (W 0.000749261) | 0.208293 ± 0.000441928 (W 0.00102866) | · | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.372798 ± 0.00486669 (W 0.00114119) | 0.383707 ± 0.000988555 (W 0.00165546) | 0.495115 ± 0.00145247 (W 0.0021307) | · | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 1.23925 ± 0.00372766 (W 0.00258364) | 1.23283 ± 0.00112508 (W 0.00123551) | 1.60175 ± 0.0125192 (W 0.00346433) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 2.92611 ± 0.00532085 (W 0.00624899) | 2.92207 ± 0.00436281 (W 0.00427087) | 3.78197 ± 0.00743309 (W 0.00906379) | · | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 9.96174 ± 0.0160247 (W 0.00677076) | 9.97499 ± 0.0296479 (W 0.0122438) | 12.6198 ± 0.0204542 (W 0.0125879) | · | 🔵 colmat 1.27× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.34746 ± 0.000847131 (W 0.00119786) | 0.98158 ± 0.00407002 (W 0.00357501) | 0.547193 ± 0.00520827 (W 0.00174095) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.410637 ± 0.000663802 (W 0.0025811) | 0.467985 ± 0.00335989 (W 0.00501746) | 0.825074 ± 0.00324732 (W 0.0088804) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.383378 ± 0.000564004 (W 0.00122742) | 0.396267 ± 0.0004753 (W 0.00124583) | 0.559112 ± 0.00320286 (W 0.00294731) | · | 🔵 colmat 1.46× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.377069 ± 0.0010629 (W 0.00124484) | 0.406237 ± 0.0032788 (W 0.0055145) | 0.498265 ± 0.00103642 (W 0.00159789) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 2.70185e-05) | 0.00174 ± 1.73205e-05 (W 0.000140233) | 0.00043 ± 5.7735e-06 (W 2.23607e-05) | 🔵 colmat 2.81× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00174 ± 3.05505e-05 (W 2.44949e-05) | 0.0058 ± 0.000410041 (W 0.000920894) | 0.00288 ± 1.1547e-05 (W 2.60768e-05) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00338 ± 2.64575e-05 (W 0.000649222) | 0.01884 ± 0.000363649 (W 0.000515077) | 0.00959 ± 5.7735e-07 (W 3.20203e-05) | 🔵 colmat 5.57× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00679 ± 1.52753e-05 (W 2.36897e-05) | 0.044989 ± 0.000809578 (W 0.000975222) | 0.01065 ± 0.000128582 (W 0.000380667) | 🔵 colmat 6.63× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021419 ± 7.15565e-05 (W 3.36942e-05) | 0.115757 ± 0.0258747 (W 0.0202238) | 0.028719 ± 1.48436e-05 (W 0.000388395) | 🔵 colmat 5.40× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.050898 ± 8.93141e-05 (W 0.000219359) | 0.118656 ± 0.00477507 (W 0.00895775) | 0.062268 ± 0.000925365 (W 0.00110841) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158335 ± 0.000402161 (W 0.000382779) | 0.230383 ± 0.00313033 (W 0.00515513) | 0.188174 ± 0.00169238 (W 0.00159713) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.374258 ± 0.000825671 (W 0.00159548) | 0.441246 ± 0.00445131 (W 0.0146225) | 0.420657 ± 0.00263561 (W 0.00664824) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29744 ± 0.00653992 (W 0.00736517) | 1.2916 ± 0.00362482 (W 0.00596485) | 1.32465 ± 0.00294213 (W 0.00766605) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064428 ± 0.000500833 (W 0.000131605) | 0.178274 ± 0.000457581 (W 0.000600666) | 0.107856 ± 0.000511899 (W 0.000469983) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.049959 ± 0.000375868 (W 0.000158494) | 0.087167 ± 0.000831705 (W 0.000899194) | 0.072868 ± 0.00012766 (W 0.000235683) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.048329 ± 4.33628e-05 (W 4.22398e-05) | 0.060648 ± 0.000509941 (W 0.000726879) | 0.062968 ± 0.000182483 (W 0.000136858) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053018 ± 0.00165143 (W 0.000214758) | 0.065227 ± 0.00122324 (W 0.00150876) | 0.079927 ± 0.0160902 (W 0.00140046) | 🔵 colmat 1.23× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 5.7735e-06 (W 2.8376e-05) | 0.00171 ± 0.000115326 (W 8.34865e-05) | 0.00044 ± 5.7735e-06 (W 1.81659e-05) | 🔵 colmat 2.76× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00171 ± 7.37111e-05 (W 4.20714e-05) | 0.00611 ± 5.7735e-06 (W 0.000557157) | 0.0029 ± 3.25115e-05 (W 2.07364e-05) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0035 ± 0.000109697 (W 0.000644725) | 0.01898 ± 0.000320952 (W 0.000666057) | 0.00955 ± 2.52389e-05 (W 2.47245e-05) | 🔵 colmat 5.42× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.006769 ± 5.31068e-05 (W 3.96762e-05) | 0.045058 ± 0.00517654 (W 0.00417204) | 0.01036 ± 0.000425547 (W 0.00060629) | 🔵 colmat 6.66× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.021359 ± 8.08723e-05 (W 5.73951e-05) | 0.113776 ± 0.0249782 (W 0.0196231) | 0.027909 ± 0.000259294 (W 0.00036832) | 🔵 colmat 5.33× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.051169 ± 0.000273545 (W 0.000142039) | 0.126186 ± 0.00537082 (W 0.0102995) | 0.061368 ± 0.000438216 (W 0.000527257) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.158675 ± 0.000164621 (W 0.000225721) | 0.230183 ± 0.00285574 (W 0.0041805) | 0.183215 ± 0.000504133 (W 0.00269976) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.372468 ± 0.000809341 (W 0.00134435) | 0.443196 ± 0.00504264 (W 0.0148228) | 0.420987 ± 0.00251849 (W 0.00598176) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.29541 ± 0.00394439 (W 0.00692998) | 1.29757 ± 0.0026411 (W 0.00634392) | 1.30655 ± 0.0107942 (W 0.00957651) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.085417 ± 0.000379868 (W 0.000129322) | 0.242623 ± 0.0008502 (W 0.00457983) | 0.087417 ± 0.000819585 (W 0.000264795) | 🔵 colmat 2.84× faster than `faer` | · |  |
| `gemm/4096x16x240/b1` | 0.057748 ± 0.000404018 (W 0.000156141) | 0.066918 ± 0.00020306 (W 0.000704607) | 0.117256 ± 0.0003245 (W 0.00106755) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.055788 ± 0.00230755 (W 0.000192977) | 0.065948 ± 0.00047606 (W 0.00107697) | 0.079388 ± 0.000793673 (W 0.00102693) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.048349 ± 5.9808e-05 (W 8.09154e-05) | 0.061118 ± 0.000234009 (W 0.000717962) | 0.062258 ± 0.000548483 (W 0.000155338) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00176 ± 1.1547e-05 (W 1.58114e-05) | 0.00274 ± 8.5049e-05 (W 0.00019321) | 0.00223 ± 5.7735e-06 (W 1.92354e-05) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00382 ± 4.3589e-05 (W 3.36155e-05) | 0.0136 ± 0.000359301 (W 0.00093302) | 0.00513 ± 0.000225456 (W 0.000204334) | 🔵 colmat 3.56× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010709 ± 4.55741e-05 (W 2.91599e-05) | 0.042589 ± 0.00948459 (W 0.00179801) | 0.0148 ± 9.97848e-05 (W 0.000123565) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025279 ± 1.52753e-05 (W 4.64349e-05) | 0.050138 ± 0.00232362 (W 0.00812076) | 0.031919 ± 0.000788057 (W 0.000800831) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078158 ± 0.000210231 (W 0.000155577) | 0.106896 ± 0.00188816 (W 0.00293072) | 0.089917 ± 0.000776938 (W 0.00117525) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.184545 ± 0.000686404 (W 0.000827569) | 0.210323 ± 0.00671199 (W 0.00726616) | 0.209174 ± 0.000589509 (W 0.0013766) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.62601 ± 0.00825896 (W 0.00116191) | 0.618561 ± 0.000268962 (W 0.00152723) | 0.661069 ± 0.00310457 (W 0.0014597) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.48099 ± 0.00114169 (W 0.00257962) | 1.47742 ± 0.00156276 (W 0.00303676) | 1.60948 ± 0.00514801 (W 0.0032549) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95324 ± 0.00595322 (W 0.00580559) | 4.94736 ± 0.00965334 (W 0.00390087) | 5.17509 ± 0.0389167 (W 0.00940685) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.209703 ± 0.00075932 (W 0.00122359) | 0.283421 ± 0.000815128 (W 0.00121896) | 0.271662 ± 0.00102772 (W 0.00209449) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.208223 ± 0.00209835 (W 0.00156897) | 0.264972 ± 0.000385046 (W 0.00183759) | 0.349909 ± 0.000788501 (W 0.00949756) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.197604 ± 0.000570129 (W 0.000827781) | 0.216004 ± 0.00111567 (W 0.00337458) | 0.226753 ± 0.000516843 (W 0.00112846) | 🔵 colmat 1.09× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.196464 ± 0.00485058 (W 0.000822508) | 0.203953 ± 0.00034668 (W 0.000962305) | 0.243322 ± 0.00195436 (W 0.00176353) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 2.08167e-05 (W 0.000158272) | 0.00277 ± 4.16333e-05 (W 0.000138275) | 0.00225 ± 5.7735e-06 (W 1.94936e-05) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00384 ± 1.52753e-05 (W 6.68147e-05) | 0.01352 ± 0.00021166 (W 0.000545845) | 0.00509 ± 0.000205322 (W 0.000136555) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01073 ± 4.95008e-05 (W 3.35589e-05) | 0.043398 ± 0.000400712 (W 0.000662366) | 0.014799 ± 0.000206253 (W 0.000160226) | 🔵 colmat 4.04× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025369 ± 9.64365e-05 (W 5.63028e-05) | 0.052629 ± 0.00228493 (W 0.00835439) | 0.030849 ± 0.000347898 (W 0.000496357) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.078047 ± 0.000173494 (W 0.000131032) | 0.110747 ± 0.000307978 (W 0.00095736) | 0.087848 ± 0.00368304 (W 0.0014346) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` (marginal: spread 0.65 of the difference) | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.185254 ± 0.000487514 (W 0.00119175) | 0.211093 ± 0.00137534 (W 0.00610784) | 0.206083 ± 0.000560348 (W 0.0015113) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.61765 ± 0.00183528 (W 0.00151532) | 0.617741 ± 0.00110779 (W 0.00371543) | 0.6568 ± 0.00244043 (W 0.00180008) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.47901 ± 0.00200281 (W 0.00385565) | 1.47681 ± 0.000517012 (W 0.00238448) | 1.62838 ± 0.00753518 (W 0.00284915) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 4.95025 ± 0.00611379 (W 0.00606724) | 4.94083 ± 0.00680889 (W 0.00330275) | 5.18929 ± 0.0142898 (W 0.0056254) | · | · |  |

### gemm, gemm-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.202774 ± 5.08626e-05 (W 0.000973372) | 0.516944 ± 0.00221867 (W 0.00327381) | 0.245272 ± 0.00190759 (W 0.00125087) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.205503 ± 0.00106208 (W 0.00150307) | 0.234513 ± 0.000168405 (W 0.000663265) | 0.406707 ± 0.00380635 (W 0.0172253) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.197014 ± 0.00100642 (W 0.000861934) | 0.204073 ± 0.000233603 (W 0.00130276) | 0.242402 ± 0.00169756 (W 0.00134514) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197934 ± 0.000666326 (W 0.000617873) | 0.217123 ± 0.000571052 (W 0.00109031) | 0.226743 ± 0.000523345 (W 0.00105028) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00456 ± 1.76163e-05 (W 2.93803e-05) | 0.00517 ± 3.05505e-05 (W 2.89344e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00576 ± 4.93288e-05 (W 0.000112277) | 0.004959 ± 1.48436e-05 (W 4.67782e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017619 ± 0.000127241 (W 0.000356337) | 0.023769 ± 7.45676e-05 (W 0.000385337) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.019949 ± 6.65833e-05 (W 0.000121919) | 0.0198 ± 5.70117e-05 (W 0.000837274) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.041548 ± 0.000716457 (W 0.000872779) | 0.056988 ± 0.0008251 (W 0.00081822) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.039929 ± 6.97639e-05 (W 8.91919e-05) | 0.047878 ± 0.000527289 (W 0.00167734) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074378 ± 0.00124873 (W 0.00112971) | 0.178974 ± 0.000659621 (W 0.00265674) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.069768 ± 0.000612726 (W 0.000451539) | 0.097077 ± 0.00223039 (W 0.00185926) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.238412 ± 0.00194363 (W 0.0015963) | 1.5291 ± 0.00996884 (W 0.0310312) | - | 🔵 colmat 6.41× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.434486 ± 0.00283281 (W 0.0022531) | 0.500855 ± 0.00297703 (W 0.0113524) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.976049 ± 0.00246685 (W 0.00359622) | 9.98141 ± 0.0412863 (W 0.501654) | - | 🔵 colmat 10.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.82114 ± 0.0524548 (W 0.0346919) | 3.92713 ± 0.0236708 (W 0.0649892) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.172525 ± 0.0018337 (W 0.0013797) | 0.593312 ± 0.00261733 (W 0.00636042) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.184364 ± 0.00423517 (W 0.000617803) | 0.278241 ± 0.000766101 (W 0.00338483) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.79895 ± 0.0118689 (W 0.00938056) | 22.2856 ± 0.146887 (W 0.044155) | - | 🔵 colmat 7.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.41315 ± 0.0618283 (W 0.04756) | 7.96223 ± 0.0266925 (W 0.0240618) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.62875 ± 0.0317791 (W 0.00376373) | 35.8681 ± 8.60218 (W 6.31189) | - | 🔵 colmat 22.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.91859 ± 0.0240374 (W 0.0669385) | 8.66182 ± 0.554291 (W 0.194254) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.075027 ± 0.00287177 (W 0.00200957) | 1.08851 ± 0.267599 (W 0.204997) | - | 🔵 colmat 14.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.131946 ± 0.00498409 (W 0.000365849) | 0.241752 ± 0.0101231 (W 0.0145438) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00256 ± 2.51661e-05 (W 1.54013e-05) | 0.00272 ± 5.7735e-06 (W 1.51658e-05) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00218 ± 2.08167e-05 (W 2.99032e-05) | 0.00234 ± 2.51661e-05 (W 3.28055e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00839 ± 0.000151438 (W 3.66906e-05) | 0.01955 ± 2.3388e-05 (W 2.614e-05) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007529 ± 0.000209667 (W 6.04913e-05) | 0.011359 ± 6.08276e-06 (W 4.55555e-05) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01781 ± 0.000393167 (W 7.6963e-05) | 0.039619 ± 0.00483186 (W 0.0367141) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017849 ± 1.67432e-05 (W 5.16265e-05) | 0.024539 ± 0.000277909 (W 0.00033486) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029539 ± 0.000141892 (W 0.000142232) | 0.126096 ± 0.035809 (W 0.0347707) | - | 🔵 colmat 4.27× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034288 ± 4.14769e-05 (W 0.000226573) | 0.050508 ± 0.000311929 (W 0.00154943) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.098267 ± 0.00083533 (W 0.000380301) | 0.339469 ± 0.00208467 (W 0.0269553) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.128096 ± 0.00208294 (W 0.000387659) | 0.230282 ± 0.00650285 (W 0.0142251) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.412457 ± 0.00285207 (W 0.00121155) | 1.28767 ± 0.00943285 (W 0.0504764) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.518593 ± 0.00307203 (W 0.00146442) | 1.47274 ± 0.00553448 (W 0.021394) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00476 ± 2.02567e-05 (W 3.11448e-05) | 0.00562 ± 3.10966e-05 (W 3.1356e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00659 ± 1.57162e-05 (W 4.32574e-05) | 0.00567 ± 2.08167e-05 (W 0.000164518) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01674 ± 0.000161298 (W 0.000313964) | 0.025179 ± 0.00022643 (W 0.000437659) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021819 ± 5.50757e-05 (W 8.53651e-05) | 0.02027 ± 0.000178691 (W 0.000129932) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.034079 ± 0.000266271 (W 0.000432285) | 0.055859 ± 0.000650777 (W 0.000240313) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.048658 ± 0.00033559 (W 0.00168031) | 0.046378 ± 1.73205e-05 (W 0.000277833) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051849 ± 0.000337095 (W 0.000321209) | 0.142846 ± 0.00176784 (W 0.00335769) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.070958 ± 0.000452527 (W 0.000213312) | 0.093887 ± 0.00197536 (W 0.00223395) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.228963 ± 0.00134128 (W 0.00143936) | 1.101 ± 0.0135704 (W 0.0227161) | - | 🔵 colmat 4.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.273702 ± 0.00402375 (W 0.00144315) | 0.473935 ± 0.0071659 (W 0.00773681) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.893512 ± 0.00795718 (W 0.00239849) | 7.56828 ± 0.27436 (W 0.11212) | - | 🔵 colmat 8.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.07474 ± 0.00395046 (W 0.00263063) | 3.6615 ± 0.00692202 (W 0.0558775) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00365 ± 3.56417e-05 (W 4.15716e-05) | 0.00396 ± 3.78594e-05 (W 3.39116e-05) | 0.00474 ± 3.51188e-05 (W 4.08191e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00468 ± 3.60555e-05 (W 7.34248e-05) | 0.00489 ± 1e-05 (W 5.58766e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01416 ± 8.02081e-05 (W 7.69045e-05) | 0.01636 ± 0.000737501 (W 0.000187692) | 0.018499 ± 4.58258e-05 (W 6.76262e-05) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01636 ± 7.44782e-05 (W 0.000127107) | 0.019439 ± 0.000230652 (W 0.000715248) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02692 ± 0.000190351 (W 0.000177348) | 0.035879 ± 6.35085e-05 (W 0.000722683) | 0.040549 ± 0.00025393 (W 0.000106171) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.032029 ± 0.000189033 (W 0.000207774) | 0.046359 ± 0.00037268 (W 0.000956332) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050138 ± 0.000405512 (W 0.000261033) | 0.073338 ± 0.00144244 (W 0.0036844) | 0.077938 ± 7.10422e-05 (W 0.000154991) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `lu/n128/b1 [api-inclusive]` | 0.057178 ± 0.000622174 (W 0.000333691) | 0.082677 ± 0.00161051 (W 0.0026346) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.189774 ± 0.000580718 (W 0.0012243) | 0.390587 ± 0.00529577 (W 0.00698248) | 0.238362 ± 0.000411461 (W 0.00106179) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.376389 ± 0.00117113 (W 0.00205495) | 0.407928 ± 0.00437062 (W 0.0115263) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.785036 ± 0.000773734 (W 0.00267107) | 1.80124 ± 0.030202 (W 0.0512929) | 1.16357 ± 0.00734248 (W 0.00427319) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 1.58654 ± 0.0107887 (W 0.0030025) | 1.91364 ± 0.0430938 (W 0.0333832) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.111946 ± 0.000200076 (W 0.00060423) | 0.211463 ± 0.000479698 (W 0.00181273) | 0.109767 ± 0.000145717 (W 0.000986754) | 🔵 colmat 1.89× faster than `faer` | · |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.129026 ± 0.00106964 (W 0.000484531) | 0.230003 ± 0.0012246 (W 0.00174773) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.12476 ± 0.0118661 (W 0.00373304) | 3.66612 ± 0.262014 (W 0.0105424) | 2.81104 ± 0.111586 (W 0.00306348) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.28693 ± 0.0596438 (W 0.00501152) | 3.9095 ± 0.0119191 (W 0.0126078) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.53807 ± 0.00227178 (W 0.00314255) | 2.83607 ± 0.258092 (W 0.276293) | 5.64632 ± 0.00984442 (W 0.00415658) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 1.76673 ± 0.00404922 (W 0.00336721) | 2.75277 ± 0.0147412 (W 0.225466) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.059328 ± 0.000302457 (W 0.000323273) | 0.084328 ± 0.000387467 (W 0.0132787) | 0.278352 ± 0.00219835 (W 0.00151163) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 4.69× faster than `lapack-openblas` |  |
| `lu/64x1024/b1 [api-inclusive]` | 0.071888 ± 0.000432088 (W 0.000244786) | 0.098807 ± 0.00720842 (W 0.00947404) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 0.000150111 (W 1.48324e-05) | 0.00189 ± 1e-05 (W 1.64317e-05) | 0.001879 ± 1.51767e-05 (W 2.04744e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00213 ± 5.7735e-06 (W 3.34664e-05) | 0.00232 ± 5.7735e-06 (W 3.20936e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00579 ± 0.000260116 (W 3.53582e-05) | 0.01011 ± 7.40968e-05 (W 1.64073e-05) | 0.00778 ± 2.88675e-05 (W 4.9972e-05) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007479 ± 5.50757e-06 (W 4.95197e-05) | 0.011359 ± 3.52184e-05 (W 3.55837e-05) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01427 ± 0.000478853 (W 5.45463e-05) | 0.02044 ± 3.25115e-05 (W 0.000290001) | 0.01761 ± 7.05006e-05 (W 5.54824e-05) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01744 ± 1e-05 (W 8.64367e-05) | 0.0241 ± 0.000481975 (W 0.000444634) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025239 ± 0.000162583 (W 0.00010481) | 0.042148 ± 0.000626176 (W 0.00167673) | 0.039209 ± 0.000228321 (W 0.000768949) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.030199 ± 0.000132035 (W 0.00011) | 0.047919 ± 0.00105957 (W 0.00197773) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.085347 ± 0.000403906 (W 0.000863052) | 0.174494 ± 0.000268887 (W 0.00838077) | 0.129006 ± 0.00132832 (W 0.00123298) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.104637 ± 0.000287855 (W 0.000645812) | 0.198043 ± 0.0033683 (W 0.0127154) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.370579 ± 0.00302635 (W 0.00187994) | 0.599711 ± 0.0280948 (W 0.0143509) | 0.628799 ± 0.00842732 (W 0.00448871) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.435306 ± 0.00673088 (W 0.00182891) | 0.658429 ± 0.0240323 (W 0.0239767) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00426 ± 1e-05 (W 4.71169e-05) | 0.00429 ± 1e-05 (W 3.53864e-05) | 0.004889 ± 1.53948e-05 (W 4.48018e-05) | · | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00535 ± 3e-05 (W 4.83032e-05) | 0.00542 ± 3.78594e-05 (W 4.61541e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.014869 ± 9.34897e-05 (W 0.000163463) | 0.01631 ± 9.83379e-05 (W 0.000403374) | 0.017879 ± 0.00023774 (W 4.18844e-05) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01756 ± 8.79223e-05 (W 8.62456e-05) | 0.019319 ± 0.000180325 (W 0.000371135) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.028739 ± 0.000205994 (W 0.000103915) | 0.035249 ± 0.000130512 (W 0.000253515) | 0.040649 ± 0.000236115 (W 8.55704e-05) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.040609 ± 1.52753e-05 (W 0.000190712) | 0.044929 ± 0.000511987 (W 0.00182801) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.046819 ± 0.000310054 (W 0.000151698) | 0.070168 ± 0.00128722 (W 0.00173305) | 0.062618 ± 0.000448776 (W 0.00056079) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `solve/n128/b1 [api-inclusive]` | 0.056958 ± 0.000750822 (W 0.000314951) | 0.080757 ± 0.00100424 (W 0.00186969) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.164775 ± 0.000183394 (W 0.00116517) | 0.335799 ± 0.00455233 (W 0.0115836) | 0.229163 ± 0.00147707 (W 0.0010621) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.379678 ± 0.00479271 (W 0.00434663) | 0.366729 ± 0.00440054 (W 0.00471309) | - | · | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.677968 ± 0.0042858 (W 0.00212112) | 1.56385 ± 0.0205633 (W 0.0565086) | 1.13671 ± 0.00524202 (W 0.00338135) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 1.5283 ± 0.0106886 (W 0.00475019) | 1.63535 ± 0.0159271 (W 0.0409048) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00944 ± 4.16333e-05 (W 7.37652e-05) | 0.00735 ± 6.80686e-05 (W 4.86847e-05) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.011019 ± 0.000105025 (W 0.000120055) | 0.00789 ± 1.76163e-05 (W 7.03861e-05) | - | 🔴 colmat 1.40× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037639 ± 0.000636632 (W 0.000450151) | 0.032559 ± 0.000122202 (W 0.000105688) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.039088 ± 0.000166164 (W 0.000200477) | 0.032169 ± 9.07377e-05 (W 6.94982e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.079167 ± 0.000254893 (W 0.000950335) | 0.081988 ± 0.000463455 (W 0.000985517) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.120386 ± 0.000493254 (W 0.000850513) | 0.080587 ± 0.00108781 (W 0.00150908) | - | 🔴 colmat 1.49× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.130166 ± 0.000935432 (W 0.000911287) | 0.369228 ± 0.000981545 (W 0.00208486) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.217773 ± 0.000170392 (W 0.00129231) | 0.188244 ± 0.000510131 (W 0.002602) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.473416 ± 0.00211387 (W 0.00207327) | 2.73559 ± 0.0795417 (W 0.0795893) | - | 🔵 colmat 5.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.905091 ± 0.00266302 (W 0.00264903) | 1.08189 ± 0.0608049 (W 0.011063) | - | 🔵 colmat 1.20× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.13864 ± 0.0041888 (W 0.00434029) | 10.8347 ± 0.227259 (W 0.339897) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.73705 ± 0.00337361 (W 0.00275801) | 5.05979 ± 0.0627279 (W 0.0733903) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.34052 ± 0.000869745 (W 0.00188752) | 0.835514 ± 0.0278372 (W 0.0120353) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.377938 ± 0.00678365 (W 0.00172778) | 0.488965 ± 0.00653478 (W 0.00123076) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 8.4358 ± 0.050043 (W 0.0238701) | 41.5304 ± 0.165022 (W 0.181593) | - | 🔵 colmat 4.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 10.7439 ± 0.145849 (W 0.0275287) | 17.7877 ± 0.416785 (W 0.0387988) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 5.68227 ± 0.642195 (W 0.00991192) | 40.6807 ± 50.444 (W 0.527296) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 8.11151 ± 0.0965541 (W 0.0359564) | 51.3552 ± 23.9677 (W 3.28832) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.163715 ± 0.00121923 (W 0.00129917) | 1.19025 ± 0.244084 (W 0.256698) | - | 🔵 colmat 7.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.243733 ± 0.00169452 (W 0.00126414) | 0.347349 ± 0.029696 (W 0.0277204) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00396 ± 6.50641e-05 (W 4.59369e-05) | 0.00688 ± 1.1547e-05 (W 2.46617e-05) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003409 ± 1.53948e-05 (W 3.56959e-05) | 0.00346 ± 2.3094e-05 (W 2.88097e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01822 ± 4.0501e-05 (W 4.60467e-05) | 0.050159 ± 0.000101933 (W 8.91588e-05) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01788 ± 0.0001117 (W 0.000150437) | 0.020239 ± 4.55741e-05 (W 5.78118e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.043829 ± 0.000160728 (W 0.000270942) | 0.083697 ± 0.000132917 (W 0.0724698) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.044369 ± 0.000310698 (W 0.000171001) | 0.050618 ± 0.000418031 (W 0.00088218) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.077098 ± 0.000343851 (W 0.000492408) | 0.488604 ± 0.0869733 (W 0.068433) | - | 🔵 colmat 6.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.084647 ± 0.000163707 (W 0.000149135) | 0.106606 ± 0.00105618 (W 0.00207491) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.268732 ± 0.00150829 (W 0.00141133) | 1.17986 ± 0.0784653 (W 0.0803) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.30617 ± 0.000365965 (W 0.00101009) | 0.488354 ± 0.00479143 (W 0.00345694) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.04207 ± 0.0120323 (W 0.00298139) | 2.84604 ± 0.0706244 (W 0.0832976) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 1.41053 ± 0.00473019 (W 0.0340498) | 2.60793 ± 0.336197 (W 0.0471248) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00952 ± 3.05505e-05 (W 3.28512e-05) | 0.007999 ± 2.12211e-05 (W 4.35236e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01233 ± 4.32474e-05 (W 2.95008e-05) | 0.008909 ± 1e-05 (W 4.90337e-05) | - | 🔴 colmat 1.38× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.032939 ± 0.000124231 (W 0.000232013) | 0.034309 ± 0.000134288 (W 9.956e-05) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040449 ± 9.60902e-05 (W 0.000224674) | 0.033799 ± 0.000107858 (W 0.000143003) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.068188 ± 0.000334863 (W 0.000223002) | 0.083447 ± 0.000248462 (W 0.000359579) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.080278 ± 0.000213854 (W 0.00020757) | 0.083307 ± 0.00131751 (W 0.00155986) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.110217 ± 0.000479632 (W 0.000498795) | 0.255512 ± 0.00152579 (W 0.00282898) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.141215 ± 0.000464069 (W 0.000538593) | 0.183584 ± 0.00302204 (W 0.00245994) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.482405 ± 0.00118507 (W 0.00201507) | 2.10893 ± 0.0302891 (W 0.033625) | - | 🔵 colmat 4.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.553713 ± 0.00114692 (W 0.00162682) | 0.96502 ± 0.0188538 (W 0.00995719) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 2.10005 ± 0.0025305 (W 0.0037779) | 8.55299 ± 0.309399 (W 0.211887) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.77583 ± 0.0130657 (W 0.0411319) | 4.98964 ± 0.0573017 (W 0.0539904) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00841 ± 5.50757e-05 (W 6.20185e-05) | 0.00681 ± 4.09512e-05 (W 3.92326e-05) | 0.00684 ± 2e-05 (W 6.54767e-05) | 🔴 colmat 1.23× slower than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.009739 ± 0.000137588 (W 9.6381e-05) | 0.0081 ± 0 (W 8.93605e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030679 ± 0.000200749 (W 0.000255206) | 0.027409 ± 4.04145e-05 (W 3.85253e-05) | 0.029929 ± 5.50757e-05 (W 0.000105262) | 🔴 colmat 1.12× slower than `faer` | · |  |
| `lu/n64/b1 [api-inclusive]` | 0.034679 ± 0.000208806 (W 0.000329014) | 0.030889 ± 0.000106927 (W 8.07465e-05) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061718 ± 0.000177858 (W 0.00037773) | 0.072288 ± 0.000727748 (W 0.000802283) | 0.077148 ± 0.000186244 (W 0.000103732) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108187 ± 0.000253003 (W 0.00104408) | 0.079168 ± 0.000155027 (W 0.00138007) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.110227 ± 0.00141606 (W 0.000919774) | 0.151835 ± 0.00172001 (W 0.00308266) | 0.115637 ± 0.000176315 (W 0.00084722) | 🔵 colmat 1.38× faster than `faer` | · |  |
| `lu/n128/b1 [api-inclusive]` | 0.199824 ± 0.00128851 (W 0.00131959) | 0.165084 ± 0.000256925 (W 0.00211146) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.426517 ± 0.000703136 (W 0.00201279) | 0.738237 ± 0.00702752 (W 0.00881856) | 0.572842 ± 0.000900589 (W 0.0022464) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `lu/n256/b1 [api-inclusive]` | 0.820734 ± 0.0149608 (W 0.00330063) | 0.801625 ± 0.00387284 (W 0.00874131) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.96899 ± 0.0144535 (W 0.00447067) | 3.11929 ± 0.0616427 (W 0.0665526) | 2.26214 ± 0.00988195 (W 0.00506844) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/n512/b1 [api-inclusive]` | 3.42693 ± 0.025257 (W 0.0071546) | 3.24766 ± 0.0237752 (W 0.053453) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.274592 ± 0.000429616 (W 0.00192058) | 0.383428 ± 0.00196942 (W 0.00210117) | 0.297021 ± 0.00269429 (W 0.00163175) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.31376 ± 0.00105078 (W 0.000950105) | 0.420947 ± 0.00041534 (W 0.00125662) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.48897 ± 0.173094 (W 0.00834125) | 8.88798 ± 0.63051 (W 0.0171853) | 12.5402 ± 2.54023 (W 0.0067974) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-openblas` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 6.96472 ± 0.0598372 (W 0.0114024) | 9.46153 ± 0.459564 (W 0.0220477) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 4.54129 ± 0.016708 (W 0.00789896) | 8.42289 ± 0.524569 (W 0.86755) | 13.4103 ± 0.0258221 (W 0.0108357) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.06891 ± 0.0139661 (W 0.0130791) | 8.51962 ± 0.329399 (W 0.79072) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.137905 ± 0.000379302 (W 0.000987763) | 0.186754 ± 0.00892075 (W 0.0362585) | 0.396778 ± 0.00197758 (W 0.00115294) | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.74 of the difference) | 🔵 colmat 2.88× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166055 ± 0.000391932 (W 0.000438385) | 0.214704 ± 0.0158807 (W 0.0266842) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00281 ± 2.51661e-05 (W 1.64985e-05) | 0.00299 ± 2.64575e-05 (W 1.68879e-05) | 0.00322 ± 1.73205e-05 (W 3.23141e-05) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0034 ± 4.52806e-05 (W 3.89872e-05) | 0.00348 ± 5.7735e-06 (W 2.16795e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.014949 ± 5.16753e-05 (W 8.55471e-05) | 0.018279 ± 0.000232831 (W 2.75735e-05) | 0.0175 ± 0.000280678 (W 0.000283006) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.017639 ± 8.5773e-05 (W 7.7397e-05) | 0.01993 ± 3.9879e-05 (W 5.89517e-05) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.037959 ± 0.000135769 (W 0.000155693) | 0.045198 ± 0.000276298 (W 0.000781855) | 0.039829 ± 0.000478156 (W 0.000569955) | 🔵 colmat 1.19× faster than `faer` | · |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.043859 ± 0.000152753 (W 7.72023e-05) | 0.048668 ± 0.000735371 (W 0.00056977) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.066538 ± 0.000153298 (W 0.000171114) | 0.089838 ± 0.00235499 (W 0.00217825) | 0.060808 ± 0.000295014 (W 0.000396912) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-openblas` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.075987 ± 0.000433786 (W 0.000303645) | 0.097977 ± 0.000882629 (W 0.00119115) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.240883 ± 0.000560036 (W 0.000894763) | 0.364229 ± 0.00255453 (W 0.00427978) | 0.272781 ± 0.00360681 (W 0.00174714) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-openblas` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.273372 ± 0.00162927 (W 0.00130334) | 0.406067 ± 0.00247134 (W 0.00245577) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.976559 ± 0.000761512 (W 0.003078) | 1.37474 ± 0.0343713 (W 0.0456676) | 1.44115 ± 0.0248884 (W 0.00483469) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `cholesky/n512/b1 [api-inclusive]` | 1.26696 ± 0.0172956 (W 0.0213164) | 1.42226 ± 0.00843668 (W 0.0433349) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00921 ± 4e-05 (W 3.205e-05) | 0.00738 ± 0.00175227 (W 6.40406e-05) | 0.007649 ± 3.59212e-05 (W 5.91963e-05) | · | 🔴 colmat 1.20× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01093 ± 6.76782e-05 (W 7.44399e-05) | 0.0088 ± 2.08167e-05 (W 7.12131e-05) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031809 ± 0.000150997 (W 0.000224878) | 0.029329 ± 7.54983e-05 (W 0.000108121) | 0.032529 ± 5.56776e-05 (W 4.42516e-05) | 🔴 colmat 1.08× slower than `faer` | · |  |
| `solve/n64/b1 [api-inclusive]` | 0.035319 ± 0.00019 (W 0.000165663) | 0.032469 ± 5.56776e-05 (W 5.63028e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062558 ± 0.000135769 (W 0.000281567) | 0.073488 ± 0.000130615 (W 0.000989548) | 0.082047 ± 4.04145e-05 (W 8.25124e-05) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n96/b1 [api-inclusive]` | 0.107417 ± 0.000522714 (W 0.00138755) | 0.081828 ± 0.00134632 (W 0.00109341) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.108797 ± 0.000609418 (W 0.000367137) | 0.143935 ± 0.00168532 (W 0.0021241) | 0.113556 ± 0.000251197 (W 0.00068736) | 🔵 colmat 1.32× faster than `faer` | · |  |
| `solve/n128/b1 [api-inclusive]` | 0.197423 ± 0.0021227 (W 0.00229346) | 0.162245 ± 0.00103016 (W 0.00216598) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.411347 ± 0.000345302 (W 0.00151998) | 0.627891 ± 0.00161268 (W 0.00941745) | 0.557303 ± 0.000933077 (W 0.00180878) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n256/b1 [api-inclusive]` | 0.822314 ± 0.00202947 (W 0.00295728) | 0.720547 ± 0.0115087 (W 0.00864917) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.91454 ± 0.00362282 (W 0.0018129) | 2.78062 ± 0.0407192 (W 0.071684) | 2.21447 ± 0.00301929 (W 0.00285263) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `solve/n512/b1 [api-inclusive]` | 3.3807 ± 0.015791 (W 0.00783531) | 3.0709 ± 0.0382 (W 0.046827) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00423 ± 3.51188e-05 (W 3.36155e-05) | 0.00507 ± 1e-05 (W 3.04828e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00554 ± 3.01164e-05 (W 5.6993e-05) | 0.00458 ± 9.45163e-05 (W 8.78134e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.013209 ± 8.66045e-05 (W 5.91802e-05) | 0.02299 ± 0.000139632 (W 0.000290636) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01731 ± 5.74195e-05 (W 0.000158001) | 0.016999 ± 5.47449e-05 (W 0.00014173) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.035189 ± 0.000466083 (W 0.000624404) | 0.058438 ± 0.000471593 (W 0.000959578) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.036729 ± 0.000316592 (W 0.0002701) | 0.038919 ± 0.000182511 (W 0.000470406) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.055638 ± 0.000996812 (W 0.000607279) | 0.114827 ± 0.000246408 (W 0.00180198) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.059268 ± 0.000482804 (W 0.000383016) | 0.075538 ± 0.0010992 (W 0.00141906) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.184464 ± 0.00202156 (W 0.000559616) | 0.981159 ± 0.00470113 (W 0.0232822) | - | 🔵 colmat 5.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.290531 ± 0.00058716 (W 0.00180717) | 0.375267 ± 0.00372078 (W 0.00517285) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.686498 ± 0.00215369 (W 0.00280394) | 5.28052 ± 0.0616658 (W 0.266091) | - | 🔵 colmat 7.69× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.2173 ± 0.00706065 (W 0.00371545) | 1.98998 ± 0.195316 (W 0.0324814) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.140896 ± 0.00174139 (W 0.00160017) | 0.522464 ± 0.00421109 (W 0.00362423) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161165 ± 0.000765441 (W 0.00106328) | 0.197854 ± 0.00136704 (W 0.0046478) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.14336 ± 0.00474518 (W 0.0218288) | 15.7785 ± 0.0747616 (W 0.0515375) | - | 🔵 colmat 7.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.81806 ± 0.0407398 (W 0.019846) | 4.83557 ± 0.0148044 (W 0.00697305) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.968499 ± 0.002203 (W 0.00671465) | 22.3954 ± 5.41173 (W 5.02264) | - | 🔵 colmat 23.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.33871 ± 0.0359246 (W 0.18327) | 7.56065 ± 0.1637 (W 0.142456) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.051129 ± 0.000534057 (W 0.000731307) | 1.06973 ± 0.259768 (W 0.203923) | - | 🔵 colmat 20.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.126566 ± 0.000820126 (W 0.000432257) | 0.224633 ± 0.00346929 (W 0.00761377) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00219 ± 8.0829e-05 (W 1.73205e-05) | 0.00259 ± 5.7735e-05 (W 1.67332e-05) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00177 ± 3.21455e-05 (W 3.36155e-05) | 0.0017 ± 2.51661e-05 (W 1.58114e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00919 ± 0.000262165 (W 2.69481e-05) | 0.0193 ± 0.000214795 (W 1.25817e-05) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00673 ± 2.12211e-05 (W 4.8859e-05) | 0.00675 ± 1.1547e-05 (W 4.17995e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01677 ± 0.00081431 (W 3.20515e-05) | 0.030049 ± 0.036704 (W 0.00377312) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013429 ± 8.05419e-05 (W 4.98327e-05) | 0.01696 ± 0.000166304 (W 0.000260642) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.026179 ± 0.00135677 (W 0.000186601) | 0.119556 ± 0.0640856 (W 0.034759) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024249 ± 1.1547e-05 (W 0.000253851) | 0.031859 ± 0.000650231 (W 0.00118001) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.089618 ± 0.000143667 (W 0.000275053) | 0.388588 ± 0.035962 (W 0.0604022) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.105327 ± 0.000284623 (W 0.00105937) | 0.172704 ± 0.00563407 (W 0.00639119) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.360229 ± 0.00112073 (W 0.00181046) | 0.928681 ± 0.0520517 (W 0.0566345) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.389998 ± 0.000949409 (W 0.00113429) | 0.682448 ± 0.0331986 (W 0.0275772) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00484 ± 5.7735e-06 (W 3.03018e-05) | 0.005579 ± 0.000249721 (W 3.84708e-05) | - | 🔵 colmat 1.15× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00658 ± 1.47309e-05 (W 3.80158e-05) | 0.00545 ± 3.82143e-05 (W 6.23635e-05) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01312 ± 9.50438e-06 (W 4.34891e-05) | 0.02371 ± 0.000453762 (W 0.000460295) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.018779 ± 0.000111505 (W 5.41322e-05) | 0.017349 ± 0.000112694 (W 0.000466595) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029279 ± 0.0003295 (W 0.000220409) | 0.056448 ± 0.000185562 (W 0.000258247) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.037889 ± 0.000410533 (W 0.00013219) | 0.037469 ± 0.000268514 (W 0.000360503) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045149 ± 0.00025 (W 0.000607462) | 0.109007 ± 0.00141086 (W 0.000875466) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.062418 ± 0.000517436 (W 0.00025446) | 0.077038 ± 0.00103057 (W 0.00120819) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.175595 ± 0.00130995 (W 0.00120112) | 0.680448 ± 0.00495408 (W 0.00685797) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.212723 ± 0.000635925 (W 0.00144786) | 0.356839 ± 0.0025626 (W 0.0040522) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.681469 ± 0.00247545 (W 0.00266931) | 4.16143 ± 0.0206534 (W 0.109053) | - | 🔵 colmat 6.11× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.847364 ± 0.0082264 (W 0.00378886) | 1.86711 ± 0.163856 (W 0.0228326) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00333 ± 4e-05 (W 3.27109e-05) | 0.00363 ± 3.78594e-05 (W 3.36036e-05) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00433 ± 5.56776e-05 (W 4.74342e-05) | 0.0044 ± 3.4641e-05 (W 5.89915e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01157 ± 9.66282e-05 (W 5.28706e-05) | 0.013979 ± 0.000111132 (W 9.54898e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.013089 ± 7.93725e-05 (W 0.000225303) | 0.016059 ± 1.18462e-05 (W 0.000218209) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.02377 ± 7.45676e-05 (W 0.000202478) | 0.033109 ± 0.000175594 (W 0.000711008) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.026449 ± 0.000224367 (W 0.000133038) | 0.036689 ± 0.000210079 (W 0.000282969) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.038719 ± 0.000217945 (W 0.000399375) | 0.064468 ± 0.000326548 (W 0.00126318) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.043439 ± 0.000751798 (W 0.000262991) | 0.072778 ± 0.000539302 (W 0.00129177) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.130346 ± 0.000318957 (W 0.000315624) | 0.2879 ± 0.00296133 (W 0.00414138) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.222233 ± 0.00105957 (W 0.00133495) | 0.30576 ± 0.00438952 (W 0.00722415) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.542702 ± 0.000786954 (W 0.00294604) | 1.18928 ± 0.0529509 (W 0.0255233) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 0.93127 ± 0.00407104 (W 0.00308099) | 1.2626 ± 0.00892912 (W 0.0305259) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.086977 ± 0.00091309 (W 0.00054879) | 0.155755 ± 0.00121138 (W 0.00158788) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.094687 ± 0.000512282 (W 0.000682334) | 0.163275 ± 0.00146678 (W 0.00113777) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.39088 ± 0.0131401 (W 0.00403163) | 2.50894 ± 0.00512772 (W 0.0105951) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.5458 ± 0.00462284 (W 0.00681581) | 2.66069 ± 0.00963693 (W 0.0104033) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.03509 ± 0.00127401 (W 0.00458606) | 1.64295 ± 0.0352829 (W 0.126872) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.15514 ± 0.00732255 (W 0.00346829) | 1.8116 ± 0.0130889 (W 0.11022) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.050048 ± 0.000145717 (W 0.000296792) | 0.090567 ± 0.0161136 (W 0.00921167) | - | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.057468 ± 9.65764e-05 (W 0.000324886) | 0.084547 ± 0.00814488 (W 0.00587309) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 5.7735e-06 (W 1.09545e-05) | 0.00129 ± 1.1547e-05 (W 1.94936e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00172 ± 5.7735e-06 (W 3.11448e-05) | 0.00164 ± 5.7735e-07 (W 2.91548e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00567 ± 1e-05 (W 1.91625e-05) | 0.00559 ± 0.000722311 (W 1.73205e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00667 ± 1.1547e-05 (W 4.70765e-05) | 0.00662 ± 0.00015179 (W 2.36685e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.011009 ± 0.000808002 (W 4.40148e-05) | 0.013789 ± 4.0129e-05 (W 0.000258649) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013169 ± 1.76163e-05 (W 5.77174e-05) | 0.016579 ± 0.000280643 (W 0.000359115) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.019449 ± 0.00127115 (W 0.00013081) | 0.026899 ± 7.76745e-05 (W 0.00066969) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n128/b1 [api-inclusive]` | 0.023879 ± 8.14453e-05 (W 7.9707e-05) | 0.029309 ± 0.000737496 (W 0.000669343) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.065268 ± 0.00188936 (W 0.000621476) | 0.134935 ± 0.00150725 (W 0.00297622) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.081068 ± 0.000306072 (W 0.000206064) | 0.146795 ± 0.00127931 (W 0.00442303) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.231212 ± 0.000656488 (W 0.00152125) | 0.386638 ± 0.0152947 (W 0.0242751) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.285431 ± 0.00160968 (W 0.00242344) | 0.453025 ± 0.0261739 (W 0.025556) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00409 ± 5.50757e-05 (W 4.15933e-05) | 0.00403 ± 5.7735e-06 (W 2.97859e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005219 ± 5.70117e-05 (W 3.40617e-05) | 0.004929 ± 5.50757e-06 (W 2.997e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01229 ± 8.44808e-05 (W 3.92594e-05) | 0.01445 ± 3.56417e-05 (W 0.000277565) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.0142 ± 0.00020567 (W 7.36023e-05) | 0.01637 ± 7.59627e-05 (W 0.000403039) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.025029 ± 0.000104083 (W 0.000137198) | 0.032159 ± 0.000332866 (W 0.000457198) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.027839 ± 0.000118731 (W 0.000102153) | 0.035999 ± 0.000179536 (W 0.000432053) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.040399 ± 0.000501704 (W 0.000211538) | 0.061648 ± 0.000295973 (W 0.000834668) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.044999 ± 0.000422529 (W 0.000127755) | 0.068168 ± 0.00140329 (W 0.000806726) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.123826 ± 0.000243379 (W 0.000998939) | 0.272272 ± 0.00281349 (W 0.00252633) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.222744 ± 0.00122885 (W 0.00174484) | 0.296471 ± 0.00148501 (W 0.00489977) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.484375 ± 0.00152671 (W 0.00200361) | 1.09225 ± 0.00419865 (W 0.0395147) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.91753 ± 0.0052946 (W 0.0033523) | 1.19586 ± 0.004172 (W 0.0456122) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006899 ± 2.47049e-05 (W 3.33497e-05) | 0.00651 ± 2.51661e-05 (W 3.94107e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00834 ± 2.13776e-05 (W 4.36955e-05) | 0.00625 ± 2.08167e-05 (W 5.95836e-05) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.028689 ± 0.000235867 (W 0.000337387) | 0.029419 ± 8.544e-05 (W 0.000219016) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.028459 ± 2.51661e-05 (W 0.000163646) | 0.025339 ± 0.000261598 (W 0.000758092) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.058538 ± 0.000341731 (W 0.000515311) | 0.071418 ± 0.000594584 (W 0.000911718) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.066228 ± 0.00019975 (W 0.00136532) | 0.061128 ± 0.000590452 (W 0.00144331) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.098586 ± 0.00141536 (W 0.00177284) | 0.196804 ± 0.00236085 (W 0.0024651) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.097887 ± 0.000268514 (W 0.000432724) | 0.120376 ± 0.00189532 (W 0.00175858) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.345919 ± 0.000522198 (W 0.00137621) | 1.56369 ± 0.0297762 (W 0.0367361) | - | 🔵 colmat 4.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.548572 ± 0.000768271 (W 0.00108466) | 0.557012 ± 0.00834511 (W 0.00687004) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.47353 ± 0.0019383 (W 0.00301011) | 9.86986 ± 0.275628 (W 0.459663) | - | 🔵 colmat 6.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.428 ± 0.000913419 (W 0.00589573) | 4.00063 ± 0.00953177 (W 0.0259534) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.283521 ± 0.000671484 (W 0.00106604) | 0.595971 ± 0.003407 (W 0.00305746) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.30594 ± 0.00162583 (W 0.00108649) | 0.31254 ± 0.00154683 (W 0.00386122) | - | · | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.96657 ± 0.0264143 (W 0.0162675) | 21.8568 ± 0.0269296 (W 0.056765) | - | 🔵 colmat 4.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.11036 ± 0.0324099 (W 0.0817315) | 8.96421 ± 0.0111829 (W 0.0328391) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.73127 ± 0.0405493 (W 0.00397553) | 33.0188 ± 6.01531 (W 5.90224) | - | 🔵 colmat 12.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 5.51639 ± 0.0438748 (W 0.113698) | 9.32353 ± 50.3201 (W 0.744245) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.114947 ± 0.000303447 (W 0.00106542) | 1.20021 ± 0.256248 (W 0.268771) | - | 🔵 colmat 10.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.182544 ± 0.000794628 (W 0.00108549) | 0.30442 ± 0.0116387 (W 0.0242963) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00848 ± 1.73205e-05 (W 3.7151e-05) | 0.00598 ± 1.1547e-05 (W 1.14978e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 3.78594e-05 (W 3.83432e-05) | 0.00806 ± 1.52753e-05 (W 3.96131e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047239 ± 0.000150111 (W 0.000131846) | 0.046228 ± 0.000125048 (W 3.88754e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044578 ± 8.75043e-05 (W 0.000139522) | 0.044578 ± 6.05558e-05 (W 0.000126985) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070638 ± 8.00021e-05 (W 0.000131473) | 0.071238 ± 0.115657 (W 0.000198349) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068187 ± 0.000225456 (W 0.00012341) | 0.071737 ± 0.000155629 (W 0.000310333) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.121606 ± 0.000392378 (W 0.00026879) | 0.132785 ± 0.11366 (W 0.109798) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.120836 ± 0.000248462 (W 0.000375601) | 0.132956 ± 0.000263122 (W 0.00158377) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.363618 ± 0.000653529 (W 0.00215401) | 0.815634 ± 0.102664 (W 0.215281) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.347009 ± 0.00154043 (W 0.00104536) | 0.430206 ± 0.00234097 (W 0.00937182) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.11282 ± 0.00298163 (W 0.00237944) | 2.36712 ± 0.14707 (W 0.172707) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09765 ± 0.0114822 (W 0.00379059) | 1.98768 ± 0.0196568 (W 0.0621255) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00767 ± 0.000130309 (W 4.00649e-05) | 0.00721 ± 0.000115832 (W 3.66101e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00948 ± 7.2111e-05 (W 5.49391e-05) | 0.00717 ± 2.51661e-05 (W 4.61649e-05) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026839 ± 0.000245561 (W 0.000390743) | 0.030899 ± 0.000100167 (W 0.000122352) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.030269 ± 0.000306105 (W 0.000128062) | 0.026619 ± 0.000174127 (W 0.000630549) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.051998 ± 0.000419293 (W 0.000652944) | 0.071178 ± 0.000167472 (W 0.000454273) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.067207 ± 0.000235181 (W 0.00166612) | 0.060798 ± 0.000284488 (W 0.0013266) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.077737 ± 0.000272342 (W 0.000378285) | 0.159885 ± 0.00203472 (W 0.00194736) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.100127 ± 0.000192873 (W 0.000364005) | 0.121586 ± 0.0010746 (W 0.00273609) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.33105 ± 0.00150324 (W 0.00144891) | 1.16419 ± 0.0106973 (W 0.018919) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.374689 ± 0.002669 (W 0.00112519) | 0.524724 ± 0.00231389 (W 0.0061561) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.38494 ± 0.00386679 (W 0.005084) | 7.23094 ± 0.0342048 (W 0.146612) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.66598 ± 0.00387166 (W 0.00393784) | 3.81532 ± 0.0237784 (W 0.0344178) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00593 ± 2.08167e-05 (W 3.2775e-05) | 0.00523 ± 5.7735e-06 (W 2.93292e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00718 ± 3.21455e-05 (W 5.42144e-05) | 0.00617 ± 9.80833e-05 (W 3.54993e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021339 ± 0.000103828 (W 0.000144233) | 0.02168 ± 0.000176976 (W 0.000169187) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.02367 ± 0.000138264 (W 0.000146397) | 0.024569 ± 0.000280957 (W 0.000162241) | - | · | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.044289 ± 0.000121355 (W 0.000256044) | 0.049498 ± 0.000419119 (W 0.000709814) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1 [api-inclusive]` | 0.055548 ± 5.68624e-05 (W 0.00161769) | 0.059288 ± 0.000320468 (W 0.000498428) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074077 ± 0.000422102 (W 0.000381413) | 0.097087 ± 0.000873747 (W 0.00245566) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.081138 ± 0.000600825 (W 0.000453385) | 0.105807 ± 0.00104704 (W 0.00167383) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.286991 ± 0.000637887 (W 0.0029607) | 0.424416 ± 0.00424391 (W 0.00782353) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.476715 ± 0.00386539 (W 0.00182559) | 0.464046 ± 0.0033316 (W 0.00566315) | - | · | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.31355 ± 0.00631198 (W 0.0022599) | 1.91871 ± 0.00894846 (W 0.0589853) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.11448 ± 0.0129794 (W 0.00354565) | 1.99201 ± 0.010757 (W 0.0338816) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.220163 ± 0.000245764 (W 0.00120225) | 0.245722 ± 0.000962874 (W 0.00106408) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.240363 ± 0.00118207 (W 0.000945872) | 0.263292 ± 0.00416711 (W 0.00117117) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.0561 ± 0.00224395 (W 0.00437551) | 4.6641 ± 0.0788452 (W 0.0124951) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.30682 ± 0.019164 (W 0.00651916) | 4.86479 ± 0.00395292 (W 0.00883335) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.643 ± 0.00144765 (W 0.00638454) | 3.40685 ± 0.109637 (W 0.142215) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 2.88052 ± 0.00872495 (W 0.00361249) | 3.63043 ± 0.201838 (W 0.192461) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.094847 ± 0.000568888 (W 0.000127004) | 0.119636 ± 0.011596 (W 0.0211399) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.85 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.108946 ± 0.00012741 (W 0.000220328) | 0.133046 ± 0.0190338 (W 0.0177918) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00762 ± 2.88675e-05 (W 1.24579e-05) | 0.007599 ± 2.28108e-05 (W 1.48054e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0081 ± 3.51188e-05 (W 4.695e-05) | 0.00803 ± 1e-05 (W 2.16402e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043368 ± 4.50925e-05 (W 0.000114238) | 0.043359 ± 1.52753e-05 (W 0.000156171) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044598 ± 5.18684e-05 (W 0.000128465) | 0.044549 ± 8.18535e-05 (W 0.000138893) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064318 ± 0.0002498 (W 0.000159757) | 0.067818 ± 0.000196978 (W 0.000257876) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.067798 ± 0.000215716 (W 0.000244274) | 0.071548 ± 8.20183e-05 (W 0.000198634) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.111747 ± 0.000201098 (W 0.00017864) | 0.122956 ± 0.000862632 (W 0.00241373) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n128/b1 [api-inclusive]` | 0.116847 ± 0.000435737 (W 0.000178181) | 0.129546 ± 0.00112263 (W 0.00117892) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.297331 ± 0.00096158 (W 0.00204612) | 0.366828 ± 0.00379211 (W 0.00895711) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.31848 ± 0.00037099 (W 0.00123568) | 0.387678 ± 0.00650889 (W 0.00464557) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.892162 ± 0.0019961 (W 0.00132901) | 1.01614 ± 0.0270186 (W 0.0275948) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.96627 ± 0.00930742 (W 0.00232769) | 1.1737 ± 0.0159716 (W 0.0342165) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.006809 ± 2.60832e-05 (W 3.91433e-05) | 0.00596 ± 1.52753e-05 (W 5.10118e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.008 ± 2.0664e-05 (W 3.93726e-05) | 0.00697 ± 4.67654e-05 (W 4.47236e-05) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.02259 ± 3.76431e-05 (W 0.000113019) | 0.022739 ± 0.000532936 (W 0.000397736) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.025329 ± 0.000109697 (W 0.000129843) | 0.025599 ± 0.000312143 (W 0.000580836) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.044619 ± 0.000299645 (W 0.000316718) | 0.050069 ± 0.000248355 (W 0.000297947) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.057148 ± 0.000610273 (W 0.00168959) | 0.059018 ± 0.000283078 (W 0.00177578) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.072058 ± 0.000288444 (W 0.000336853) | 0.096687 ± 0.000776938 (W 0.00154398) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.081678 ± 0.000156622 (W 0.00030815) | 0.106957 ± 0.00140397 (W 0.00142304) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.260701 ± 0.000943518 (W 0.00111326) | 0.396487 ± 0.00451498 (W 0.00591531) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.30568 ± 0.000778353 (W 0.00156681) | 0.432507 ± 0.00308281 (W 0.0071137) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 1.16584 ± 0.00867686 (W 0.00240394) | 1.65211 ± 0.0182696 (W 0.0263952) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 2.04675 ± 0.00577303 (W 0.00921106) | 1.77547 ± 0.00688745 (W 0.0299312) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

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
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `eab1664171b787e4d261ab3f5bdc619951092dfdd58c785f96aea2e60a0465d5`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-openblas/extern/upstream-faer --label evo2-small-openblas-j8580 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T082335Z-evo2-small-openblas-j8580/`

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
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2949857.787 kHz, median 2969051.0 kHz; max 44.125 °C; observer `8-15`; min_freq_khz 2850000 (24 cell(s), 4110 sample(s))  **WARNING: run0-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (171 sample(s) across 18 cell(s); recorded; run kept).**
</details>

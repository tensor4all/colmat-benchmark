# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T03:30:41.604050Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.54%, worst 707.52% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 63 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.57%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.001029 ± 0.000191808 (W 0.000414314) | 0.00512 ± 0.000283902 (W 0.000462129) | 0.00079 ± 5.7735e-06 (W 3.08221e-05) | 🔵 colmat 4.98× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00329 ± 0.00010583 (W 0.000125778) | 0.006859 ± 0.000283931 (W 0.000346917) | 0.00576 ± 2e-05 (W 2.73167e-05) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00425 ± 9.53939e-05 (W 0.000164758) | 0.010549 ± 0.000606342 (W 0.000570686) | 0.019449 ± 0.000262241 (W 0.00107801) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 4.58× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00673 ± 0.00013004 (W 0.00014549) | 0.01523 ± 0.000773706 (W 0.000415398) | 0.014149 ± 0.000112117 (W 0.000248067) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015619 ± 0.000265293 (W 0.00031274) | 0.021649 ± 0.000563631 (W 0.000332232) | 0.030579 ± 0.000373229 (W 0.000658445) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030499 ± 0.000461194 (W 0.000218909) | 0.347529 ± 0.000689319 (W 0.00434037) | 0.047918 ± 0.000376387 (W 0.000546116) | 🔵 colmat 11.39× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.088558 ± 0.00012766 (W 0.000197026) | 0.492584 ± 0.00372635 (W 0.00793022) | 0.128666 ± 0.000851734 (W 0.00153644) | 🔵 colmat 5.56× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.482635 ± 0.00319038 (W 0.00398361) | 0.798514 ± 0.0322449 (W 0.0338994) | 0.292291 ± 0.0011015 (W 0.00136249) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.65× slower than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.18449 ± 0.00689791 (W 0.0057456) | 1.92816 ± 0.00953577 (W 0.0824589) | 0.823924 ± 0.00250653 (W 0.00444874) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.44× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037409 ± 0.000442505 (W 0.000733233) | 0.209933 ± 0.00248846 (W 0.00404264) | 0.128766 ± 0.00101066 (W 0.000464183) | 🔵 colmat 5.61× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.069978 ± 0.00023 (W 0.00163144) | 0.148125 ± 0.000946802 (W 0.0065307) | 0.074927 ± 0.000272446 (W 0.00110557) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.037718 ± 0.00335344 (W 0.000550194) | 0.159495 ± 0.00136275 (W 0.00327036) | 0.056649 ± 0.000307978 (W 0.000270148) | 🔵 colmat 4.23× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.034329 ± 0.000242693 (W 0.000681112) | 0.048268 ± 0.000808598 (W 0.0011167) | 0.066048 ± 0.000115326 (W 0.000567708) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00109 ± 0.000122202 (W 0.000139104) | 0.00515 ± 0.000312143 (W 0.000315657) | 0.00079 ± 5.7735e-06 (W 2.28035e-05) | 🔵 colmat 4.72× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` (marginal: spread 0.80 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00334 ± 6.4291e-05 (W 8.63087e-05) | 0.0067 ± 0.000210079 (W 0.000582617) | 0.00577 ± 1.95021e-05 (W 3.63483e-05) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00433 ± 2.51661e-05 (W 6.91028e-05) | 0.01103 ± 0.00029023 (W 0.000526046) | 0.01945 ± 4.98029e-05 (W 3.84096e-05) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 4.49× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00645 ± 6.06658e-05 (W 0.000117146) | 0.01486 ± 0.000357911 (W 0.000380045) | 0.0142 ± 0.000240146 (W 0.000269559) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.014389 ± 0.00010055 (W 0.000196859) | 0.02167 ± 0.000291377 (W 0.000676164) | 0.030749 ± 0.000472582 (W 0.000799687) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030489 ± 0.000142945 (W 0.000220436) | 0.346318 ± 0.00193394 (W 0.0164118) | 0.048039 ± 0.0006 (W 0.000415861) | 🔵 colmat 11.36× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.086187 ± 0.000440719 (W 0.00040298) | 0.490024 ± 0.00261779 (W 0.00653704) | 0.128996 ± 0.000602854 (W 0.00123988) | 🔵 colmat 5.69× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.485084 ± 0.0033819 (W 0.00471347) | 0.789944 ± 0.00380386 (W 0.0303174) | 0.291901 ± 0.000932434 (W 0.00124094) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.66× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.17658 ± 0.00327486 (W 0.0065758) | 1.93662 ± 0.00259334 (W 0.00705793) | 0.826113 ± 0.00476074 (W 0.00470515) | 🔵 colmat 1.65× faster than `faer` | 🔴 colmat 1.42× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028559 ± 0.000113006 (W 0.000258457) | 0.079987 ± 0.00133332 (W 0.0025126) | 0.063658 ± 0.000181475 (W 0.000760481) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.073747 ± 0.000784921 (W 0.000901933) | 0.198883 ± 0.00329823 (W 0.00610608) | 0.111516 ± 0.00973758 (W 0.00367575) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.034129 ± 0.000417321 (W 0.000517926) | 0.048869 ± 0.00107002 (W 0.00124409) | 0.066157 ± 0.000238496 (W 0.00134825) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037788 ± 0.000400446 (W 0.0032664) | 0.160155 ± 0.000355012 (W 0.00313489) | 0.056708 ± 0.000160104 (W 0.000230478) | 🔵 colmat 4.24× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00309 ± 0.000110151 (W 8.04984e-05) | 0.00326 ± 1.73205e-05 (W 3.49886e-05) | 0.00456 ± 1.52753e-05 (W 2.53417e-05) | · | 🔵 colmat 1.48× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00451 ± 7.97308e-05 (W 8.90505e-05) | 0.01192 ± 0.000607975 (W 0.000403917) | 0.01101 ± 9.03715e-05 (W 4.78884e-05) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.008489 ± 0.00016383 (W 8.79278e-05) | 0.01722 ± 0.00079295 (W 0.000887073) | 0.022739 ± 0.00012741 (W 0.000298667) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.68× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015809 ± 5.27289e-05 (W 0.000188065) | 0.02188 ± 0.000259744 (W 0.000310097) | 0.037859 ± 5.19615e-05 (W 0.000351508) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.044319 ± 0.000236679 (W 0.000269322) | 0.057818 ± 0.00049085 (W 0.000734829) | 0.072988 ± 3.05014e-05 (W 0.000358214) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.100957 ± 0.000466083 (W 0.00033628) | 0.402027 ± 0.00213783 (W 0.00371438) | 0.154405 ± 0.000480139 (W 0.00112493) | 🔵 colmat 3.98× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.569021 ± 0.00047606 (W 0.00214448) | 0.928981 ± 0.00416525 (W 0.00483498) | 0.466236 ± 0.00534695 (W 0.0431459) | 🔵 colmat 1.63× faster than `faer` | 🔴 colmat 1.22× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.09105 ± 0.00523397 (W 0.00590025) | 1.1368 ± 0.0932145 (W 0.0926212) | 1.06346 ± 0.00177286 (W 0.00195768) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.15237 ± 0.0645076 (W 0.0527012) | 3.16646 ± 0.0483378 (W 0.101647) | 3.32639 ± 0.00208829 (W 0.00910141) | · | 🔵 colmat 1.06× faster than `lapack-openblas` (marginal: spread 0.69 of the difference) |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.109216 ± 0.00119776 (W 0.00022843) | 0.31351 ± 0.00158949 (W 0.00470937) | 0.372598 ± 0.0016996 (W 0.00164138) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.138326 ± 0.00163443 (W 0.00219646) | 0.272611 ± 0.000782068 (W 0.00374571) | 0.284511 ± 0.00124772 (W 0.00132992) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.098396 ± 0.00209605 (W 0.00103692) | 0.253492 ± 0.00364357 (W 0.00534594) | 0.177834 ± 0.000347247 (W 0.00105992) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099927 ± 0.00025 (W 0.000777252) | 0.118816 ± 0.0010061 (W 0.00212683) | 0.203263 ± 0.00226288 (W 0.00281411) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.03× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00334 ± 0.000170098 (W 0.000111603) | 0.00325 ± 3.21455e-05 (W 2.54951e-05) | 0.00454 ± 1.58219e-05 (W 2.3795e-05) | · | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00457 ± 0.000117189 (W 6.09918e-05) | 0.01236 ± 0.00038338 (W 0.000340973) | 0.01099 ± 2.3094e-05 (W 0.00110466) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00856 ± 6.87047e-05 (W 0.000139579) | 0.017169 ± 0.000513923 (W 0.000616346) | 0.022659 ± 1.95021e-05 (W 0.000256432) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.015519 ± 3.64737e-05 (W 0.000107723) | 0.022239 ± 9.45163e-05 (W 0.000398534) | 0.037639 ± 0.000308058 (W 0.000210903) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043029 ± 0.000161391 (W 0.000416594) | 0.057958 ± 0.000175214 (W 0.000908884) | 0.072738 ± 0.00032078 (W 0.000343836) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.099247 ± 0.000525484 (W 0.000364405) | 0.401927 ± 0.00518023 (W 0.0142097) | 0.154575 ± 0.000508167 (W 0.000792635) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.569361 ± 0.00140249 (W 0.00368049) | 0.93241 ± 0.00147335 (W 0.00548301) | 0.462575 ± 0.00121022 (W 0.00190427) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 1.08628 ± 0.00487264 (W 0.00757879) | 1.37022 ± 0.173221 (W 0.133675) | 1.06564 ± 0.0860966 (W 0.00358471) | · | · | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.14361 ± 0.0383625 (W 0.0415854) | 3.15563 ± 0.0295068 (W 0.0498025) | 3.319 ± 0.0156439 (W 0.00245454) | · | 🔵 colmat 1.06× faster than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101207 ± 0.000292079 (W 0.000441611) | 1.99881 ± 0.0785288 (W 0.102521) | 0.176085 ± 0.000814064 (W 0.00152989) | 🔵 colmat 19.75× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.144476 ± 0.00107472 (W 0.00200431) | 0.336859 ± 0.00351735 (W 0.00954706) | 0.32063 ± 0.00192289 (W 0.00858017) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-openblas` |  |
| `gemm/4096x64x64/b1` | 0.099757 ± 0.000671143 (W 0.00131033) | 0.117986 ± 0.000621316 (W 0.0026561) | 0.203294 ± 0.00190567 (W 0.00241386) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.097657 ± 0.0021439 (W 0.00282897) | 0.257242 ± 0.00721825 (W 0.0331959) | 0.178364 ± 0.000415881 (W 0.000924727) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 2.08167e-05 (W 3.57771e-05) | 0.00535 ± 0.000265651 (W 0.000715288) | 0.00045 ± 5.7735e-06 (W 2.16795e-05) | 🔵 colmat 8.63× faster than `faer` | 🔴 colmat 1.38× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00328 ± 0.000119626 (W 0.000108329) | 0.00572 ± 0.000500633 (W 0.000401273) | 0.00287 ± 5.7735e-06 (W 2.9685e-05) | 🔵 colmat 1.74× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00407 ± 7e-05 (W 0.000115556) | 0.0062 ± 0.000469184 (W 0.000691574) | 0.00954 ± 3.78594e-05 (W 2.64064e-05) | 🔵 colmat 1.52× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00493 ± 5.85947e-05 (W 0.000103996) | 0.01016 ± 0.000632993 (W 0.000521181) | 0.00817 ± 5.85947e-05 (W 0.000705735) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00874 ± 2.64575e-05 (W 0.000157328) | 0.020029 ± 0.000492172 (W 0.000866352) | 0.018149 ± 0.00105105 (W 0.00079418) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.01797 ± 3.59212e-05 (W 0.000454549) | 0.397257 ± 0.00442007 (W 0.00532253) | 0.027479 ± 0.000196299 (W 0.000574917) | 🔵 colmat 22.11× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045138 ± 9.86577e-05 (W 0.000347264) | 0.6437 ± 0.00291955 (W 0.0337255) | 0.064078 ± 0.00046188 (W 0.000901305) | 🔵 colmat 14.26× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.103697 ± 0.000479927 (W 0.000290803) | 0.788475 ± 0.0861474 (W 0.0383269) | 0.136205 ± 0.00109877 (W 0.00172592) | 🔵 colmat 7.60× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.674508 ± 0.001643 (W 0.00379006) | 1.15358 ± 0.000991847 (W 0.00901804) | 0.378818 ± 0.000768136 (W 0.00193201) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.78× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031548 ± 0.00018273 (W 0.000412674) | 0.199753 ± 0.00175389 (W 0.00279295) | 0.064567 ± 0.0002705 (W 0.000779564) | 🔵 colmat 6.33× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.053098 ± 0.00421485 (W 0.000285517) | 0.084887 ± 0.00125954 (W 0.00225281) | 0.054328 ± 0.000115036 (W 0.000723456) | 🔵 colmat 1.60× faster than `faer` | · | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.018839 ± 0.000505206 (W 0.000573626) | 0.081727 ± 0.00103652 (W 0.00239281) | 0.029879 ± 0.00028006 (W 0.000161957) | 🔵 colmat 4.34× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.02305 ± 0.000147604 (W 0.00043386) | 0.027369 ± 0.000782581 (W 0.000711835) | 0.049828 ± 0.00097278 (W 0.00138841) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00061 ± 1.1547e-05 (W 2.91548e-05) | 0.005129 ± 0.00025064 (W 0.000325752) | 0.00046 ± 0 (W 1.81659e-05) | 🔵 colmat 8.41× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0033 ± 0.000135277 (W 9.30118e-05) | 0.005559 ± 6.71342e-05 (W 0.000285766) | 0.00288 ± 5.7735e-06 (W 3.16228e-05) | 🔵 colmat 1.68× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-openblas` (marginal: spread 0.64 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.003979 ± 0.000107037 (W 0.000142307) | 0.00663 ± 0.000407538 (W 0.0004084) | 0.00957 ± 5.50757e-05 (W 2.6612e-05) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004819 ± 9.96845e-05 (W 0.000151302) | 0.0106 ± 0.0004 (W 0.000331477) | 0.00846 ± 0.000210571 (W 0.00031511) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00875 ± 9.41293e-05 (W 0.00017871) | 0.019809 ± 0.000699479 (W 0.000705188) | 0.019079 ± 0.00155483 (W 0.00219099) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016589 ± 0.000180943 (W 0.000428296) | 0.394977 ± 0.00140524 (W 0.00573058) | 0.02713 ± 0.000251258 (W 0.000426816) | 🔵 colmat 23.81× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044629 ± 0.000181357 (W 0.000153653) | 0.64101 ± 0.00605461 (W 0.00446155) | 0.064278 ± 0.000202978 (W 0.00103584) | 🔵 colmat 14.36× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.104196 ± 0.0010356 (W 0.000291976) | 0.761925 ± 0.0174845 (W 0.0572534) | 0.134536 ± 0.000658584 (W 0.00109436) | 🔵 colmat 7.31× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 0.676518 ± 0.00299328 (W 0.00493587) | 1.15595 ± 0.00294451 (W 0.00788207) | 0.376378 ± 0.000793219 (W 0.00326386) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.80× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02621 ± 0.00021035 (W 0.000127778) | 0.492484 ± 0.021845 (W 0.0320714) | 0.033319 ± 0.0010416 (W 0.000884438) | 🔵 colmat 18.79× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.051138 ± 0.00477079 (W 0.000884044) | 0.071488 ± 0.00180334 (W 0.00679197) | 0.089677 ± 0.00237493 (W 0.00363827) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.022689 ± 0.000128582 (W 0.000296125) | 0.027829 ± 0.00112612 (W 0.00127351) | 0.049878 ± 0.000508646 (W 0.000842928) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.018229 ± 0.000429872 (W 0.000548773) | 0.083587 ± 0.000781748 (W 0.00236884) | 0.030019 ± 0.000135769 (W 0.000247649) | 🔵 colmat 4.59× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0031 ± 6.39296e-05 (W 0.000110051) | 0.005309 ± 0.000580018 (W 0.000290042) | 0.00226 ± 1.52753e-05 (W 2.60768e-05) | 🔵 colmat 1.71× faster than `faer` | 🔴 colmat 1.37× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.0038 ± 2.88675e-05 (W 2.60768e-05) | 0.00953 ± 0.000978421 (W 0.000635475) | 0.00521 ± 0.000223383 (W 0.000132549) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00544 ± 7e-05 (W 4.84582e-05) | 0.01804 ± 0.0736014 (W 0.000577721) | 0.01109 ± 7.45453e-05 (W 0.000120927) | · | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00981 ± 4.53909e-05 (W 0.000186116) | 0.021709 ± 0.000207926 (W 0.000450367) | 0.01812 ± 0.000126083 (W 9.13636e-05) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023769 ± 0.000241475 (W 0.000204612) | 0.030749 ± 0.000242487 (W 0.000530943) | 0.036469 ± 0.000275863 (W 0.0005107) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051419 ± 0.000431432 (W 0.000249798) | 0.350619 ± 0.0021242 (W 0.00530355) | 0.067918 ± 0.000469184 (W 0.000469376) | 🔵 colmat 6.82× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.161615 ± 0.00494895 (W 0.00146623) | 0.552732 ± 0.000390308 (W 0.00343945) | 0.196424 ± 0.00147797 (W 0.00123753) | 🔵 colmat 3.42× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.669489 ± 0.00200627 (W 0.00304891) | 0.974049 ± 0.00184041 (W 0.00420188) | 0.533443 ± 0.00489385 (W 0.00411631) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.86143 ± 0.00508974 (W 0.00538258) | 2.5116 ± 0.0281029 (W 0.0446064) | 1.37739 ± 0.00236751 (W 0.0850037) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064487 ± 0.00125268 (W 0.00159321) | 0.30436 ± 0.000728583 (W 0.00222536) | 0.158745 ± 0.00112358 (W 0.00100182) | 🔵 colmat 4.72× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-openblas` |  |
| `gemm/4096x16x240/b1` | 0.070698 ± 0.000526099 (W 0.00191305) | 0.154745 ± 0.000586202 (W 0.00385244) | 0.133256 ± 0.00597364 (W 0.00423642) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052459 ± 0.00037072 (W 0.000256301) | 0.175594 ± 0.0014391 (W 0.0129406) | 0.084158 ± 5.97523e-05 (W 0.000320899) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.051968 ± 0.00016773 (W 0.000248806) | 0.064697 ± 0.00214268 (W 0.00179179) | 0.106266 ± 0.00153271 (W 0.00255495) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00269 ± 7.63763e-05 (W 0.000610795) | 0.005519 ± 0.000213417 (W 0.000418973) | 0.00225 ± 1e-05 (W 3.04959e-05) | 🔵 colmat 2.05× faster than `faer` | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00379 ± 7.0946e-05 (W 0.000196853) | 0.009519 ± 0.000754606 (W 0.000417976) | 0.00534 ± 0.000217808 (W 0.000175449) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00543 ± 0.000155349 (W 9.08801e-05) | 0.01676 ± 0.000861181 (W 0.00080747) | 0.01097 ± 6.35085e-06 (W 0.000133159) | 🔵 colmat 3.09× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00963 ± 0.000155532 (W 7.24106e-05) | 0.021999 ± 0.000390167 (W 0.000487538) | 0.018039 ± 5.25389e-05 (W 0.000206292) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.87× faster than `lapack-openblas` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022949 ± 0.000196554 (W 0.000218925) | 0.031089 ± 4.04145e-05 (W 0.000521373) | 0.036319 ± 0.000282902 (W 0.000754155) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `gemm/256x256x256/b1` | 0.051768 ± 0.000393625 (W 0.000177351) | 0.350229 ± 0.00446567 (W 0.0103809) | 0.067228 ± 0.000453248 (W 0.000458999) | 🔵 colmat 6.77× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `gemm/384x384x384/b1` | 0.157615 ± 0.000447996 (W 0.00120586) | 0.555042 ± 0.00313279 (W 0.00307253) | 0.196154 ± 0.000145717 (W 0.00119673) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `gemm/512x512x512/b1` | 0.669069 ± 0.000514588 (W 0.00189225) | 0.968498 ± 0.00203901 (W 0.00629663) | 0.494894 ± 0.00155618 (W 0.0024969) | 🔵 colmat 1.45× faster than `faer` | 🔴 colmat 1.35× slower than `lapack-openblas` |  |
| `gemm/768x768x768/b1` | 1.85743 ± 0.00487566 (W 0.00718059) | 2.50587 ± 0.00835541 (W 0.0406161) | 1.3666 ± 0.003353 (W 0.00373247) | 🔵 colmat 1.35× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-openblas` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059198 ± 0.000334799 (W 0.000569515) | 1.01795 ± 0.0300575 (W 0.0493897) | 0.080777 ± 0.000482113 (W 0.000475666) | 🔵 colmat 17.20× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.074467 ± 0.000778801 (W 0.00248597) | 0.189204 ± 0.00197832 (W 0.00729187) | 0.153875 ± 0.00908685 (W 0.0023583) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-openblas` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.051808 ± 0.000474785 (W 0.000236701) | 0.062948 ± 0.00216246 (W 0.000721124) | 0.103917 ± 0.00120658 (W 0.00258776) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052698 ± 0.000207445 (W 0.00025046) | 0.176435 ± 0.00253144 (W 0.014029) | 0.083918 ± 0.000410496 (W 0.000568798) | 🔵 colmat 3.35× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `ec1416d50b41316013f26631e8a968b3168640222d4c97c61238dd23517d9e26`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor openblas --checkout ~/work/p281.6/before --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-before-colmat-kernels-openblas-16t --job-id 10953 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T032407Z-p281.6-before-colmat-kernels-openblas-16t/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 16T: min 2000000 kHz, mean 2919093.836 kHz, median 2970657.0 kHz; max 54.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1218 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (109 sample(s) across 9 cell(s); recorded; run kept).**
</details>

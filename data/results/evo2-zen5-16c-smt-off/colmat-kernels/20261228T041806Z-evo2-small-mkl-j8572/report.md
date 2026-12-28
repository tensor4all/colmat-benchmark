# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T05:14:26.291345Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.49%, worst 9882.07% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 598 of 3264 engine cells exceed 5% and carry `!`; median within-process relative SD 0.96%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00142 ± 1.95021e-05 (W 1.51658e-05) | 0.00507 ± 0.000120554 (W 0.000559328) | 0.00545 ± 0.000362285 (W 0.000322258) | 🔵 colmat 3.57× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00299 ± 2.51661e-05 (W 5.01717e-05) | 0.00609 ± 6.37992e-05 (W 0.000330126) | 0.007569 ± 0.000203077 (W 0.000317741) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00611 ± 6.61589e-05 (W 0.000198923) | 0.01136 ± 0.000927502 (W 0.000706392) | 0.00968 ± 8.66025e-05 (W 0.000427333) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00829 ± 0.000178681 (W 0.000525611) | 0.01509 ± 0.860869 (W 0.000716955) | 0.019889 ± 0.000345095 (W 0.000455332) | · | 🔵 colmat 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01583 ± 0.00028782 (W 0.000189553) | 0.02157 ± 0.000119709 (W 0.000345083) | 0.032899 ± 5.03322e-05 (W 0.00033219) | 🔵 colmat 1.36× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030719 ± 0.000126623 (W 0.000173436) | 0.349209 ± 0.00114177 (W 0.00175125) | 0.072797 ± 0.000155725 (W 0.000305119) | 🔵 colmat 11.37× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.089567 ± 0.000268576 (W 0.00156774) | 0.490604 ± 0.00283492 (W 0.00541329) | 0.191404 ± 0.000667258 (W 0.00109274) | 🔵 colmat 5.48× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.486865 ± 0.00407954 (W 0.00425269) | 0.796735 ± 0.00788072 (W 0.0323729) | 0.555723 ± 0.0037133 (W 0.00796967) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.32904 ± 0.0264203 (W 0.0303719) | 1.93407 ± 0.00415974 (W 0.0683234) | 1.37179 ± 0.232743 (W 0.108278) | 🔵 colmat 1.46× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.035879 ± 0.000319739 (W 0.000225947) | 0.208074 ± 0.00270456 (W 0.00399843) | 0.128096 ± 0.00022745 (W 0.00104186) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 3.57× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.071547 ± 0.000511078 (W 0.00199701) | 0.149705 ± 0.00153987 (W 0.00486474) | 0.117817 ± 0.00660226 (W 0.00344916) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.65× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.038009 ± 0.00021362 (W 0.000608591) | 0.159805 ± 0.0018941 (W 0.00279923) | 0.094917 ± 0.000270617 (W 0.000902458) | 🔵 colmat 4.20× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035479 ± 0.00184449 (W 0.00167899) | 0.048618 ± 0.000290827 (W 0.00164713) | 0.087807 ± 0.000396485 (W 0.000373598) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0014 ± 2.3094e-05 (W 1.3274e-05) | 0.00501 ± 0.000457857 (W 0.000588905) | 0.00526 ± 0.000108583 (W 0.000204808) | 🔵 colmat 3.58× faster than `faer` | 🔵 colmat 3.76× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00311 ± 4.04145e-05 (W 2.19089e-05) | 0.00633 ± 5.18684e-05 (W 0.000263179) | 0.00744 ± 0.000288271 (W 0.000220523) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00589 ± 0.000104835 (W 0.000183968) | 0.0106 ± 0.000548483 (W 0.000441392) | 0.009799 ± 0.000210516 (W 0.000258225) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00753 ± 0.000125301 (W 0.00010832) | 0.013529 ± 0.000225123 (W 0.000285692) | 0.019339 ± 0.000631435 (W 0.00048351) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01499 ± 1.47309e-05 (W 0.000132576) | 0.021319 ± 0.000162891 (W 0.000386174) | 0.032619 ± 1.52753e-05 (W 0.000185492) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030219 ± 0.000680284 (W 0.000138442) | 0.345639 ± 0.00239289 (W 0.00323223) | 0.071918 ± 5.03322e-05 (W 0.00140005) | 🔵 colmat 11.44× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.086647 ± 0.000649952 (W 0.000286891) | 0.488734 ± 0.0027701 (W 0.00244227) | 0.190274 ± 0.000425323 (W 0.0012437) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.486925 ± 0.00312036 (W 0.00575055) | 0.789375 ± 0.0162537 (W 0.0155745) | 0.547613 ± 0.00408841 (W 0.00129666) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.25017 ± 0.0508088 (W 0.0632414) | 1.9384 ± 0.0904837 (W 0.0104385) | 1.36261 ± 0.00254891 (W 0.00327701) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028439 ± 0.000297377 (W 0.000167392) | 0.078057 ± 0.000899789 (W 0.00144272) | 0.128256 ± 0.000695725 (W 0.000818395) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 4.51× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.075817 ± 0.000244111 (W 0.0012223) | 0.195243 ± 0.00376701 (W 0.0143909) | 0.121066 ± 0.000646323 (W 0.00211436) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.038329 ± 0.00185785 (W 0.0017442) | 0.049458 ± 0.0450358 (W 0.00327807) | 0.088117 ± 0.00056525 (W 0.000767248) | · | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037789 ± 0.000633167 (W 0.000804241) | 0.160915 ± 0.00320511 (W 0.00338668) | 0.094027 ± 0.000359073 (W 0.000354429) | 🔵 colmat 4.26× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00217 ± 3.05505e-05 (W 3.50714e-05) | 0.00327 ± 5.7735e-07 (W 2.1822e-05) | 0.01198 ± 0.000159615 (W 0.000631162) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 5.52× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.005679 ± 0.000157259 (W 9.37347e-05) | 0.0125 ± 0.000410512 (W 0.000495426) | 0.01265 ± 0.000400712 (W 0.000443986) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.009459 ± 0.000421584 (W 0.000301221) | 0.01826 ± 0.000333217 (W 0.000652237) | 0.024579 ± 0.000207926 (W 0.000427498) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016579 ± 0.000190788 (W 0.000166004) | 0.021839 ± 0.000215516 (W 0.000453849) | 0.047668 ± 0.000650026 (W 0.00068795) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045668 ± 0.000103684 (W 0.000210431) | 0.058318 ± 0.000515655 (W 0.000932829) | 0.126166 ± 0.000677348 (W 0.0016993) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.101637 ± 0.000192873 (W 0.000404475) | 0.402677 ± 0.00155241 (W 0.00428959) | 0.296111 ± 0.00858876 (W 0.00205891) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.658149 ± 0.00161081 (W 0.00459693) | 0.93012 ± 0.00427237 (W 0.0040782) | 0.884992 ± 0.00297106 (W 0.00360321) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.17171 ± 0.00121903 (W 0.00742457) | 1.28472 ± 0.00912942 (W 0.10307) | 2.09075 ± 1.06874 (W 0.0111296) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.91 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.18938 ± 0.019765 (W 0.0400386) | 3.13313 ± 0.0551459 (W 0.0612929) | 6.61243 ± 0.00761424 (W 0.0347929) | · | 🔵 colmat 2.07× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110986 ± 0.000244043 (W 0.000363827) | 0.31242 ± 0.00815826 (W 0.00364235) | 0.482705 ± 0.00495481 (W 0.0123015) | 🔵 colmat 2.81× faster than `faer` | 🔵 colmat 4.35× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.139995 ± 0.00187961 (W 0.00297704) | 0.271301 ± 0.00132288 (W 0.00382897) | 0.426527 ± 0.00148669 (W 0.00432831) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 3.05× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099577 ± 0.000169214 (W 0.000349113) | 0.257022 ± 0.00168989 (W 0.00564179) | 0.372388 ± 0.000589025 (W 0.00171207) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.74× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.100607 ± 0.000390043 (W 0.000429034) | 0.117276 ± 0.000634061 (W 0.00182479) | 0.511994 ± 0.00262258 (W 0.0111849) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00224 ± 6.1101e-05 (W 2.38747e-05) | 0.00329 ± 1.52753e-05 (W 2.28035e-05) | 0.011399 ± 0.000361677 (W 0.000644754) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 5.09× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.006099 ± 0.000154662 (W 8.75054e-05) | 0.0127 ± 0.000104532 (W 0.000575411) | 0.012779 ± 0.000221217 (W 0.000249694) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00903 ± 0.000213854 (W 0.000183851) | 0.018169 ± 0.00051366 (W 0.00108565) | 0.024399 ± 0.000264575 (W 0.000203664) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01645 ± 0.000165016 (W 0.000189059) | 0.021879 ± 0.000197384 (W 0.000554806) | 0.047048 ± 0.000378462 (W 0.000256282) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.86× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043759 ± 0.00012434 (W 0.000220786) | 0.057989 ± 0.000878958 (W 0.00100025) | 0.125896 ± 0.0177109 (W 0.00172772) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 2.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.100177 ± 0.000261024 (W 0.000293217) | 0.401938 ± 0.00866026 (W 0.0138057) | 0.289881 ± 0.00556066 (W 0.00213586) | 🔵 colmat 4.01× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.66101 ± 0.00489562 (W 0.00681834) | 0.936571 ± 0.00436725 (W 0.00384768) | 0.877772 ± 0.00615722 (W 0.00443768) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16898 ± 0.00526122 (W 0.00394643) | 1.2943 ± 0.0442129 (W 0.0883814) | 1.98221 ± 0.00640464 (W 0.00613255) | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.71 of the difference) | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.15041 ± 0.0170684 (W 0.0602196) | 3.14791 ± 0.029957 (W 0.0567178) | 6.61654 ± 0.0122743 (W 0.020289) | · | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101277 ± 9.32577e-05 (W 0.000448126) | 1.94813 ± 0.0340003 (W 0.0641011) | 6.78256 ± 0.0500986 (W 0.0315201) | 🔵 colmat 19.24× faster than `faer` | 🔵 colmat 66.97× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.150135 ± 0.000829964 (W 0.0040311) | 0.334729 ± 0.00538743 (W 0.00821329) | 0.514434 ± 0.0305185 (W 0.00311863) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 3.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.101387 ± 0.000889708 (W 0.000581779) | 0.115636 ± 0.000951371 (W 0.00152752) | 0.463485 ± 0.0310396 (W 0.0162017) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 4.57× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099167 ± 0.000345717 (W 0.000865026) | 0.255242 ± 0.00325657 (W 0.00854081) | 0.374008 ± 0.000575529 (W 0.00138358) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 5.7735e-06 (W 3.20936e-05) | 0.00514 ± 0.000524436 (W 0.00041414) | 0.004999 ± 0.000208327 (W 0.000170544) | 🔵 colmat 8.03× faster than `faer` | 🔵 colmat 7.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00254 ± 4.58258e-05 (W 0.000144143) | 0.00492 ± 0.000556507 (W 0.000501552) | 0.00645 ± 0.000378321 (W 0.000190495) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00453 ± 1.52753e-05 (W 2.28035e-05) | 0.006859 ± 0.00046276 (W 0.000556575) | 0.00875 ± 0.000178326 (W 0.000193671) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.93× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00702 ± 0.00019218 (W 0.000161608) | 0.0106 ± 0.000491664 (W 0.000316037) | 0.012609 ± 8.6122e-05 (W 0.000294719) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.00907 ± 0.000118462 (W 0.000246814) | 0.02047 ± 0.000173754 (W 0.000474387) | 0.02794 ± 0.000466176 (W 0.000364527) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018249 ± 0.000240069 (W 0.000279294) | 0.394938 ± 0.00162562 (W 0.00596931) | 0.050529 ± 0.000822284 (W 0.0013481) | 🔵 colmat 21.64× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045999 ± 0.000187705 (W 0.00023557) | 0.64485 ± 0.00333752 (W 0.00506487) | 0.140055 ± 0.00206989 (W 0.00117368) | 🔵 colmat 14.02× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105397 ± 0.000596923 (W 0.000328947) | 0.780475 ± 0.0305804 (W 0.140684) | 0.32266 ± 0.00132274 (W 0.00307345) | 🔵 colmat 7.41× faster than `faer` | 🔵 colmat 3.06× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 0.677828 ± 0.00355661 (W 0.00553161) | 1.14927 ± 0.00316002 (W 0.00689366) | 0.968599 ± 0.0045296 (W 0.0081742) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.030589 ± 0.000162583 (W 0.000223607) | 0.196484 ± 0.00804052 (W 0.0015418) | 0.075288 ± 0.000699457 (W 0.00050389) | 🔵 colmat 6.42× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.053499 ± 0.00027324 (W 0.000265951) | 0.084967 ± 0.0028208 (W 0.00332774) | 0.092657 ± 0.00616581 (W 0.00510806) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.019579 ± 0.000389449 (W 0.000611263) | 0.083387 ± 0.000955845 (W 0.00241485) | 0.072198 ± 0.00105205 (W 0.00281051) | 🔵 colmat 4.26× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023129 ± 0.000204525 (W 0.000415816) | 0.027369 ± 0.00078015 (W 0.00139937) | 0.092817 ± 0.00204123 (W 0.00150759) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.01× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00064 ± 1.52753e-05 (W 2.48998e-05) | 0.00483 ± 0.000158745 (W 0.00041981) | 0.00508 ± 8.62168e-05 (W 0.000182538) | 🔵 colmat 7.55× faster than `faer` | 🔵 colmat 7.94× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00245 ± 0.000100664 (W 0.000103296) | 0.00534 ± 0.000475114 (W 0.000556786) | 0.005799 ± 0.00045094 (W 0.000175705) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00329 ± 5e-05 (W 3.84708e-05) | 0.00671 ± 0.00020232 (W 0.000468411) | 0.008769 ± 0.000324993 (W 0.00035016) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00624 ± 0.000185203 (W 0.00011078) | 0.01053 ± 0.000618493 (W 0.000338894) | 0.01233 ± 0.000155027 (W 0.000329363) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009019 ± 0.000140144 (W 0.000151754) | 0.019169 ± 0.000623763 (W 0.000666204) | 0.027719 ± 0.000340196 (W 0.000209714) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 3.07× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.017329 ± 0.000296547 (W 0.000278748) | 0.394228 ± 0.00179084 (W 0.00430977) | 0.051238 ± 0.000534634 (W 0.000685766) | 🔵 colmat 22.75× faster than `faer` | 🔵 colmat 2.96× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045199 ± 0.00024924 (W 0.00027257) | 0.64571 ± 0.00233415 (W 0.00406684) | 0.140356 ± 0.000621185 (W 0.00148134) | 🔵 colmat 14.29× faster than `faer` | 🔵 colmat 3.11× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105147 ± 0.000182511 (W 0.000263946) | 0.805834 ± 0.0648446 (W 0.127017) | 0.31548 ± 0.00162303 (W 0.00305455) | 🔵 colmat 7.66× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.680468 ± 0.00549186 (W 0.00502182) | 1.154 ± 0.0037143 (W 0.0103042) | 0.97103 ± 0.00460512 (W 0.0116952) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.02656 ± 0.000358888 (W 9.19902e-05) | 0.460425 ± 0.0212043 (W 0.027748) | 0.178624 ± 0.000697161 (W 0.00130385) | 🔵 colmat 17.34× faster than `faer` | 🔵 colmat 6.73× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.058199 ± 0.000338837 (W 0.00117019) | 0.069258 ± 0.00397191 (W 0.00365616) | 0.163285 ± 0.00252446 (W 0.00396514) | 🔵 colmat 1.19× faster than `faer` (marginal: spread 0.63 of the difference) | 🔵 colmat 2.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.023679 ± 0.000359667 (W 0.000235209) | 0.026949 ± 0.000733846 (W 0.0018301) | 0.093387 ± 0.00146666 (W 0.00201556) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.94× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.019439 ± 0.000480416 (W 0.000461944) | 0.084677 ± 0.001937 (W 0.00187543) | 0.071348 ± 0.00235635 (W 0.00375391) | 🔵 colmat 4.36× faster than `faer` | 🔵 colmat 3.67× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.002 ± 2.51661e-05 (W 2.30217e-05) | 0.00502 ± 0.000135277 (W 0.000561152) | 0.00565 ± 0.00011 (W 0.000208399) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00479 ± 2.88675e-05 (W 4.17516e-05) | 0.009139 ± 0.00059628 (W 0.000734047) | 0.00843 ± 0.000145258 (W 0.000211854) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0097 ± 0.000131149 (W 0.000145795) | 0.016989 ± 0.000272006 (W 0.000970745) | 0.015869 ± 0.000154079 (W 0.000193358) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.010329 ± 0.000208127 (W 0.000147293) | 0.021359 ± 0.000205322 (W 0.000422157) | 0.028679 ± 0.000521568 (W 0.000529717) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024659 ± 0.000199249 (W 0.000155467) | 0.030929 ± 0.0001 (W 0.000279159) | 0.064808 ± 0.000413884 (W 0.00100483) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052019 ± 0.000255799 (W 0.000168141) | 0.354419 ± 0.00231011 (W 0.00855102) | 0.152196 ± 0.000432366 (W 0.00143249) | 🔵 colmat 6.81× faster than `faer` | 🔵 colmat 2.93× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.162095 ± 0.000565871 (W 0.00134578) | 0.551153 ± 0.00130971 (W 0.00309529) | 0.444106 ± 0.00206546 (W 0.00360687) | 🔵 colmat 3.40× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.670059 ± 0.00122312 (W 0.00459036) | 0.96346 ± 0.00445583 (W 0.014026) | 1.06063 ± 0.00329515 (W 0.00507939) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94828 ± 0.0202779 (W 0.0168011) | 2.5206 ± 0.00308534 (W 0.0116864) | 3.35655 ± 0.131422 (W 0.175257) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.063768 ± 0.000202978 (W 0.000336155) | 0.30688 ± 0.00143482 (W 0.003064) | 0.244452 ± 0.237269 (W 0.00200823) | 🔵 colmat 4.81× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.072228 ± 3.45977e-05 (W 0.00227958) | 0.155745 ± 0.00152412 (W 0.00328239) | 0.187994 ± 0.0056746 (W 0.0023403) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053909 ± 0.000585685 (W 0.000141599) | 0.176845 ± 0.000936878 (W 0.0172569) | 0.214664 ± 0.00420362 (W 0.00775128) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052838 ± 0.000492443 (W 0.000223384) | 0.062169 ± 0.00183658 (W 0.000862032) | 0.257242 ± 0.00651083 (W 0.0119945) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 4.87× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00172 ± 2.3094e-05 (W 1.81659e-05) | 0.00545 ± 0.111358 (W 0.000667161) | 0.00571 ± 0.000277849 (W 0.00015679) | · | 🔵 colmat 3.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00368 ± 2.08167e-05 (W 3.11448e-05) | 0.00943 ± 0.000642365 (W 0.000600069) | 0.00864 ± 0.000180278 (W 0.000289237) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00682 ± 0.000114806 (W 9.2358e-05) | 0.01694 ± 0.000415812 (W 0.000817891) | 0.016179 ± 0.000331105 (W 0.000271165) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01022 ± 0.000230131 (W 0.000258018) | 0.021449 ± 0.000140001 (W 0.000333236) | 0.028389 ± 6.4291e-05 (W 0.000713641) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.023919 ± 0.000105987 (W 0.000182437) | 0.030769 ± 9.29157e-05 (W 0.000123774) | 0.063918 ± 0.000696372 (W 0.000612903) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052118 ± 0.000369098 (W 0.000254136) | 0.356579 ± 0.00246854 (W 0.0104653) | 0.150755 ± 0.00111524 (W 0.0018127) | 🔵 colmat 6.84× faster than `faer` | 🔵 colmat 2.89× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.158985 ± 0.000892767 (W 0.00129452) | 0.551552 ± 0.0032406 (W 0.00431189) | 0.446276 ± 0.00276582 (W 0.00407989) | 🔵 colmat 3.47× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.669439 ± 0.00441856 (W 0.00380619) | 0.97132 ± 0.00386595 (W 0.00641112) | 1.00811 ± 0.0123114 (W 0.00127642) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.96081 ± 0.021332 (W 0.0350779) | 2.51729 ± 0.00649505 (W 0.0100924) | 3.34241 ± 0.00637269 (W 0.00943027) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.060428 ± 0.0596676 (W 0.00178785) | 0.981959 ± 0.0415754 (W 0.0740458) | 0.3338 ± 0.00132824 (W 0.00188949) | 🔵 colmat 16.25× faster than `faer` | 🔵 colmat 5.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.073338 ± 0.000505206 (W 0.00170426) | 0.193094 ± 0.00632408 (W 0.00921716) | 0.262571 ± 0.00273003 (W 0.00783898) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.052568 ± 0.000390948 (W 0.000192258) | 0.064388 ± 0.00246562 (W 0.00202263) | 0.242133 ± 0.012187 (W 0.00632813) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 4.61× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053588 ± 0.00040501 (W 0.000213022) | 0.177714 ± 0.0026593 (W 0.0044537) | 0.213353 ± 0.00134476 (W 0.006387) | 🔵 colmat 3.32× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00445 ± 2.88675e-05 (W 3.1148e-05) | 0.005279 ± 2.85832e-05 (W 4.33036e-05) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.005839 ± 4.95008e-05 (W 0.000118005) | 0.0051 ± 8.0829e-05 (W 5.60196e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.017449 ± 0.000162583 (W 0.000257785) | 0.029199 ± 0.00162428 (W 0.0012179) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.020119 ± 9.29157e-05 (W 8.09154e-05) | 0.023619 ± 7.50555e-05 (W 0.00357441) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.041459 ± 0.000296704 (W 0.00113073) | 0.071117 ± 0.0068045 (W 0.00846799) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.047099 ± 9.84886e-05 (W 0.0016923) | 0.066858 ± 0.00829968 (W 0.00633075) | - | 🔵 colmat 1.42× faster than `faer` (marginal: spread 0.79 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.076968 ± 0.00142524 (W 0.00100407) | 0.193983 ± 0.00463124 (W 0.00702503) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n128/b1 [api-inclusive]` | 0.099726 ± 0.00153982 (W 0.00036822) | 0.110917 ± 0.0109313 (W 0.0136945) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.261391 ± 0.00671364 (W 0.00208004) | 1.54105 ± 0.0729702 (W 0.0286497) | - | 🔵 colmat 5.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.482385 ± 0.00137061 (W 0.00262543) | 0.665499 ± 0.0353538 (W 0.0322104) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.981809 ± 0.00461628 (W 0.00353959) | 9.09405 ± 0.256268 (W 0.0598934) | - | 🔵 colmat 9.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.09932 ± 0.0310706 (W 0.00562154) | 4.78829 ± 0.0832229 (W 0.726249) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.227643 ± 0.0012574 (W 0.00131608) | 0.724887 ± 0.01325 (W 0.00942346) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.202013 ± 0.00223954 (W 0.00161158) | 0.353029 ± 0.00608664 (W 0.00500585) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 2.49921 ± 0.0409579 (W 0.0205779) | 23.2963 ± 0.13454 (W 0.0630151) | - | 🔵 colmat 9.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 3.34923 ± 0.0616903 (W 0.0620882) | 8.67545 ± 0.0513808 (W 0.202772) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.03521 ± 0.0124198 (W 0.00827712) | 12.5131 ± 1.30294 (W 1.60909) | - | 🔵 colmat 12.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.02278 ± 0.0548464 (W 0.0865501) | 7.97762 ± 1.96462 (W 0.469033) | - | 🔵 colmat 2.64× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.098537 ± 0.00173179 (W 0.00228327) | 0.447616 ± 0.0148808 (W 0.0509462) | - | 🔵 colmat 4.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.128436 ± 0.00187329 (W 0.00149878) | 0.258571 ± 0.00748139 (W 0.00482894) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00682 ± 5.08953e-05 (W 4.0917e-05) | 0.00598 ± 3.21455e-05 (W 4.66926e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00851 ± 0.00012329 (W 3.5344e-05) | 0.007239 ± 0.000130462 (W 7.61065e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.032459 ± 0.000238956 (W 6.58027e-05) | 0.028069 ± 0.00021 (W 4.87852e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.035649 ± 0.000126623 (W 5.2213e-05) | 0.031009 ± 0.000274651 (W 0.000109179) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.106576 ± 0.000640794 (W 0.000473941) | 0.080037 ± 0.000305669 (W 0.000707474) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.121836 ± 0.000290873 (W 0.0017337) | 0.089757 ± 0.00035171 (W 0.000664741) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.196193 ± 0.00341564 (W 0.00174075) | 0.217913 ± 0.00105788 (W 0.00038956) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.239412 ± 0.0184586 (W 0.00183591) | 0.208793 ± 0.000525763 (W 0.00179616) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.740727 ± 0.0164591 (W 0.00281593) | 2.14836 ± 0.0109145 (W 0.00465637) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.937171 ± 0.0151315 (W 0.00353876) | 1.83945 ± 0.0224749 (W 0.00570726) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.36424 ± 0.0148333 (W 0.00828355) | 13.1638 ± 0.0824381 (W 0.224099) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.29796 ± 0.0168214 (W 0.018149) | 12.6113 ± 0.790975 (W 0.153367) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.369108 ± 0.000611449 (W 0.00386505) | 0.831444 ± 0.00386904 (W 0.00287827) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.346919 ± 0.00241149 (W 0.00164078) | 0.547853 ± 0.00424693 (W 0.00489775) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.79041 ± 0.0194357 (W 0.0435788) | 28.919 ± 0.0855671 (W 0.0775136) | - | 🔵 colmat 4.26× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.56024 ± 0.0803472 (W 0.926626) | 11.8219 ± 0.0580456 (W 0.199458) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.65566 ± 0.0401535 (W 0.017364) | 7.69761 ± 9.06011 (W 0.190786) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 6.51403 ± 0.0183433 (W 0.0513774) | 24.7263 ± 2.14077 (W 1.00264) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.245192 ± 0.00265493 (W 0.000604043) | 0.514584 ± 0.0112897 (W 0.00169598) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.374168 ± 0.00114893 (W 0.0015351) | 0.816914 ± 0.00544228 (W 0.00186438) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00252 ± 7.37111e-05 (W 2.30217e-05) | 0.00264 ± 2.3094e-05 (W 2.34521e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00223 ± 9.50438e-06 (W 3.3663e-05) | 0.002149 ± 0.00010843 (W 2.58109e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00852 ± 5.87963e-05 (W 5.91887e-05) | 0.019149 ± 0.000103925 (W 1.44326e-05) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00768 ± 3.27159e-05 (W 7.05571e-05) | 0.01134 ± 0.000756395 (W 3.72048e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01885 ± 0.000483364 (W 8.55699e-05) | 0.037499 ± 0.00219032 (W 0.00250167) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.018359 ± 0.000136137 (W 0.000120807) | 0.031969 ± 0.00281852 (W 0.00173155) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.030239 ± 0.000190788 (W 0.000172424) | 0.071827 ± 0.00404154 (W 0.0256768) | - | 🔵 colmat 2.38× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.034839 ± 8.24035e-05 (W 0.000259365) | 0.050949 ± 0.00456895 (W 0.00233606) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.101987 ± 0.000833929 (W 0.000801892) | 0.417867 ± 0.0239062 (W 0.0210528) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.135436 ± 0.00147005 (W 0.000634928) | 0.282531 ± 0.0030068 (W 0.00556991) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.376549 ± 0.00120102 (W 0.00412352) | 1.63761 ± 0.027636 (W 0.0435586) | - | 🔵 colmat 4.35× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.542993 ± 0.00706912 (W 0.00154565) | 1.97115 ± 0.278331 (W 0.0215381) | - | 🔵 colmat 3.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00052 ± 5.7735e-06 (W 5.94138e-05) | 0.00045 ± 5.7735e-06 (W 1.30384e-05) | 0.00035 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.85 of the difference) | 🔴 colmat 1.49× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00113 ± 0 (W 4.9295e-05) | 0.00102 ± 5.7735e-06 (W 2.16795e-05) | 0.00073 ± 1.1547e-05 (W 1.58114e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 1.55× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00201 ± 2.88675e-05 (W 5.83095e-05) | 0.00186 ± 2e-05 (W 3.82256e-05) | 0.00123 ± 5.7735e-06 (W 1e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.63× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00291 ± 2.08167e-05 (W 6.5192e-05) | 0.002679 ± 0.000104644 (W 5.80517e-05) | 0.00182 ± 5.7735e-06 (W 1.30384e-05) | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.82 of the difference) | 🔴 colmat 1.60× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.008469 ± 1.58219e-05 (W 0.000156506) | 0.00821 ± 7.26659e-05 (W 0.000104409) | 0.00521 ± 2e-05 (W 2.1822e-05) | · | 🔴 colmat 1.63× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.021279 ± 0.000147242 (W 0.000259359) | 0.024599 ± 0.000600156 (W 0.000427088) | 0.02091 ± 0.0001 (W 9.4833e-05) | 🔵 colmat 1.16× faster than `faer` | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004909 ± 4.59384e-05 (W 3.03315e-05) | 0.00564 ± 1e-05 (W 4.12577e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00678 ± 2.46374e-05 (W 9.15817e-05) | 0.00559 ± 8.0829e-05 (W 0.000115109) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.016759 ± 0.000429512 (W 0.000512309) | 0.027009 ± 0.000849153 (W 0.000968236) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.021699 ± 0.000323574 (W 0.000107514) | 0.030519 ± 0.0150091 (W 0.00278971) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.033489 ± 0.000265016 (W 0.000374566) | 0.067898 ± 0.00541115 (W 0.00431384) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.042029 ± 0.000226789 (W 0.000206539) | 0.053988 ± 0.00385398 (W 0.00494344) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.060648 ± 0.000780534 (W 0.000518826) | 0.161525 ± 0.0095578 (W 0.00897246) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.072058 ± 0.000390512 (W 0.000317273) | 0.117126 ± 0.00399712 (W 0.0117953) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.260092 ± 0.000720208 (W 0.00227735) | 1.12913 ± 0.00452479 (W 0.0120978) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.32165 ± 0.00690558 (W 0.00181636) | 0.569192 ± 0.0204523 (W 0.0202088) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.866363 ± 0.00190794 (W 0.00335199) | 7.62846 ± 0.0664807 (W 0.313267) | - | 🔵 colmat 8.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 1.25756 ± 0.0419216 (W 0.0047018) | 4.46788 ± 0.106276 (W 0.0672061) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01329 ± 5.50757e-05 (W 6.84712e-05) | 0.057178 ± 0.00157068 (W 0.00284674) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.039629 ± 0.000993042 (W 0.00141469) | 0.301501 ± 0.00573854 (W 0.0942649) | - | 🔵 colmat 7.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.076698 ± 0.00109861 (W 0.00050708) | 0.603671 ± 0.0127232 (W 0.00750782) | - | 🔵 colmat 7.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.133446 ± 0.000617333 (W 0.000626913) | 0.94707 ± 0.0083258 (W 0.00854753) | - | 🔵 colmat 7.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.470265 ± 0.000626019 (W 0.00223111) | 3.3902 ± 0.0252932 (W 0.0273381) | - | 🔵 colmat 7.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.55013 ± 0.0917316 (W 0.0925973) | 16.1308 ± 0.153686 (W 1.41775) | - | 🔵 colmat 10.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.414217 ± 0.00359005 (W 0.00211817) | 3.02852 ± 0.112543 (W 0.101466) | - | 🔵 colmat 7.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 5.28491 ± 0.0119737 (W 0.0256488) | 56.7685 ± 1.53705 (W 1.89207) | - | 🔵 colmat 10.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.64733 ± 0.0377801 (W 0.158405) | 7.33325 ± 0.0411952 (W 0.0952843) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.368169 ± 0.00400041 (W 0.00398429) | 0.681969 ± 0.00762105 (W 0.00657876) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021359 ± 9.34897e-05 (W 9.27324e-05) | 0.064748 ± 0.00145775 (W 0.00195222) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.01412 ± 8.96289e-05 (W 6.99943e-05) | 0.057868 ± 0.00113583 (W 0.00154115) | - | 🔵 colmat 4.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.067188 ± 0.000743034 (W 0.000688861) | 0.32596 ± 0.00261922 (W 0.0129382) | - | 🔵 colmat 4.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.053209 ± 0.000310044 (W 0.000113231) | 0.28543 ± 0.00432468 (W 0.00409008) | - | 🔵 colmat 5.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.132856 ± 0.000829719 (W 0.00114893) | 0.693668 ± 0.013755 (W 0.0117269) | - | 🔵 colmat 5.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.136276 ± 0.00105973 (W 0.000821973) | 0.63032 ± 0.0191225 (W 0.00682677) | - | 🔵 colmat 4.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.236633 ± 0.00188697 (W 0.00256086) | 1.09104 ± 0.0106032 (W 0.0103276) | - | 🔵 colmat 4.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.268281 ± 0.000320468 (W 0.00209208) | 0.95583 ± 0.0026498 (W 0.00725239) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.63961 ± 0.00240757 (W 0.00297934) | 3.80858 ± 0.0177351 (W 0.0995893) | - | 🔵 colmat 5.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.02231 ± 0.00793246 (W 0.00452618) | 3.07324 ± 0.108284 (W 0.0308913) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.34838 ± 0.0421523 (W 0.0082163) | 18.9302 ± 0.229879 (W 0.101189) | - | 🔵 colmat 8.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 3.67977 ± 0.0244171 (W 0.0160874) | 11.8423 ± 0.586408 (W 0.751967) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.733607 ± 0.00747236 (W 0.0195013) | 3.08597 ± 0.481317 (W 0.16051) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.700308 ± 0.00300859 (W 0.0036544) | 1.36065 ± 0.00829087 (W 0.0143613) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 8.50312 ± 0.040013 (W 0.0667278) | 61.0492 ± 0.650216 (W 1.51349) | - | 🔵 colmat 7.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 11.9733 ± 0.0498886 (W 0.0656911) | 29.4767 ± 2.16902 (W 1.38469) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 3.90036 ± 1.21422 (W 0.0447842) | 8.09955 ± 0.262133 (W 0.0782938) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.15853 ± 0.0860923 (W 0.146307) | 11.8045 ± 0.863145 (W 0.94773) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.385397 ± 0.00140622 (W 0.00492211) | 0.703438 ± 0.00559026 (W 0.00719598) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.216173 ± 0.00412527 (W 0.029118) | 0.593871 ± 0.00601191 (W 0.0140385) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040159 ± 0.000304357 (W 0.000159164) | 0.093637 ± 0.000450814 (W 0.000805525) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040489 ± 0.000238607 (W 0.000151839) | 0.093707 ± 0.000469361 (W 0.000364829) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.145066 ± 0.00019708 (W 0.000797559) | 0.344079 ± 0.0006812 (W 0.00112795) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.145775 ± 0.000601858 (W 0.000180423) | 0.340389 ± 0.000910458 (W 0.00103375) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.359899 ± 0.0034399 (W 0.00142064) | 0.788155 ± 0.00169106 (W 0.000700949) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.365359 ± 0.00451226 (W 0.00124761) | 0.781286 ± 0.00298628 (W 0.00132172) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.694068 ± 0.00143263 (W 0.0025169) | 1.44808 ± 0.00230041 (W 0.0121024) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.692538 ± 0.00132576 (W 0.00143297) | 1.46514 ± 0.0143492 (W 0.00845593) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.11675 ± 0.0112093 (W 0.00879204) | 7.89273 ± 0.14665 (W 0.0133897) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.14122 ± 0.0173433 (W 0.00747916) | 7.94546 ± 0.0793407 (W 0.0136777) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 15.0681 ± 0.37924 (W 0.0231763) | 33.8593 ± 1.4653 (W 0.202135) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 15.0902 ± 0.0240586 (W 0.0179212) | 33.8854 ± 0.572603 (W 0.920969) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.608581 ± 0.00257391 (W 0.0028351) | 1.61046 ± 0.0100471 (W 0.012707) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.609381 ± 0.00286623 (W 0.003658) | 1.6038 ± 0.0161322 (W 0.0153135) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 13.0841 ± 0.0114711 (W 0.0345039) | 28.1188 ± 0.229321 (W 1.0008) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 13.0559 ± 0.0414371 (W 0.0325344) | 27.9135 ± 0.109608 (W 0.52997) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 9.8314 ± 0.00285206 (W 0.351286) | 23.7971 ± 0.258311 (W 1.3094) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 9.86263 ± 0.0257839 (W 0.0253955) | 23.8866 ± 0.0726805 (W 1.20238) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.564812 ± 0.00175745 (W 0.00417631) | 1.60196 ± 0.0188056 (W 0.00722568) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.566592 ± 0.00236675 (W 0.00257356) | 1.58726 ± 0.022745 (W 0.0118679) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.095967 ± 0.00313885 (W 0.000271993) | 0.121577 ± 0.000925379 (W 0.00123138) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096257 ± 0.000747953 (W 0.000353454) | 0.121336 ± 0.000160416 (W 0.00031447) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.32889 ± 0.002096 (W 0.00232048) | 0.623321 ± 0.00398014 (W 0.00223934) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.332 ± 0.000509065 (W 0.00116935) | 0.62837 ± 0.000845596 (W 0.00351135) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.672419 ± 0.00251905 (W 0.00206277) | 1.50425 ± 0.0130503 (W 0.00521854) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.675378 ± 0.00177474 (W 0.00165795) | 1.51034 ± 0.00212475 (W 0.00491424) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.20125 ± 0.00813667 (W 0.00513567) | 2.16699 ± 0.0690901 (W 0.367061) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 1.19689 ± 0.00424139 (W 0.00682901) | 2.11922 ± 0.00936126 (W 0.0586225) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.61059 ± 0.0773824 (W 0.0148984) | 10.4505 ± 0.103137 (W 0.326407) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.61444 ± 0.0249081 (W 0.0076458) | 10.531 ± 0.134789 (W 0.0929184) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 19.6457 ± 0.0240244 (W 0.360587) | 45.4364 ± 1.15288 (W 1.38251) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 19.706 ± 0.0697164 (W 0.0367171) | 44.9161 ± 0.88956 (W 1.07127) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.847993 ± 0.00616803 (W 0.00457197) | 2.07002 ± 0.00769336 (W 0.0181469) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.865873 ± 0.0015504 (W 0.00618153) | 2.10905 ± 0.0096798 (W 0.0186452) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.674 ± 0.0508993 (W 0.0414537) | 37.4836 ± 0.150787 (W 1.1655) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.8765 ± 0.0342917 (W 0.230186) | 37.623 ± 1.11235 (W 1.36589) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 12.6184 ± 0.0196074 (W 0.0303304) | 34.5961 ± 0.522242 (W 1.16564) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 12.8432 ± 2.72736 (W 0.0255078) | 35.3632 ± 2.39409 (W 2.17928) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.824564 ± 0.00320592 (W 0.00691678) | 2.04663 ± 0.00486991 (W 0.00905495) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.840703 ± 0.00316367 (W 0.00552003) | 2.07942 ± 0.0218435 (W 0.0299362) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.043969 ± 0.000208087 (W 0.000246242) | 0.075918 ± 0.000320625 (W 8.79619e-05) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.044749 ± 0.000212619 (W 0.000443315) | 0.075778 ± 0.000545008 (W 0.000178441) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.130036 ± 0.000377651 (W 0.00074549) | 0.329849 ± 0.0036063 (W 0.00332041) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.141855 ± 0.00135754 (W 0.00346268) | 0.33024 ± 0.00132487 (W 0.00214602) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.243092 ± 0.00166145 (W 0.00185839) | 0.808165 ± 0.00407735 (W 0.00352186) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.244752 ± 0.00108301 (W 0.00129028) | 0.815364 ± 0.00191262 (W 0.00511446) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.411267 ± 0.00104014 (W 0.00182474) | 1.53898 ± 0.0399971 (W 0.00510644) | - | 🔵 colmat 3.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.413707 ± 0.00929351 (W 0.0027001) | 1.5617 ± 0.00900398 (W 0.00715208) | - | 🔵 colmat 3.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.43578 ± 0.00890668 (W 0.00401634) | 4.97979 ± 0.0330898 (W 0.185017) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.45371 ± 0.00682385 (W 0.0065141) | 4.96548 ± 0.100394 (W 0.148604) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.53272 ± 0.0348463 (W 0.0120625) | 19.8032 ± 0.604821 (W 0.969514) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 5.53991 ± 0.0132698 (W 0.0107945) | 19.972 ± 0.369926 (W 0.280262) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: f64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.188855 ± 0.000250081 (W 0.000856399) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 0.94452 ± 0.0032192 (W 0.00292443) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 3.20289 ± 0.0156989 (W 0.00528298) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.39602 ± 0.0113506 (W 0.00551035) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 23.9246 ± 0.0476965 (W 0.142202) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 157.388 ± 0.298969 (W 0.585558) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00544 ± 0.000168028 (W 0.000117388) | 0.0048 ± 0.000557704 (W 0.000412071) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00567 ± 0.00012741 (W 0.000152939) | 0.00519 ± 0.000372335 (W 0.000521037) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01164 ± 0.000226775 (W 0.000183865) | 0.02137 ± 0.000726072 (W 0.00234118) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01142 ± 6.245e-05 (W 0.000386884) | 0.02146 ± 0.00342597 (W 0.00322494) | - | 🔵 colmat 1.88× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028949 ± 0.000389744 (W 0.000755943) | 0.059879 ± 0.00323579 (W 0.00524532) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02825 ± 0.000310849 (W 0.000453343) | 0.061258 ± 0.00506794 (W 0.00388778) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.040628 ± 0.000170647 (W 0.0004194) | 0.094857 ± 0.00205986 (W 0.0058043) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.040329 ± 0.000491762 (W 0.00120536) | 0.091507 ± 0.00723915 (W 0.0049035) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.131945 ± 0.00189028 (W 0.000810684) | 0.495885 ± 0.0244698 (W 0.033856) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.132106 ± 0.00211093 (W 0.00178095) | 0.495574 ± 0.00333571 (W 0.0420657) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.64785 ± 0.0018735 (W 0.00565845) | 1.65396 ± 0.0311249 (W 0.0638365) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.65182 ± 0.00568487 (W 0.00307565) | 1.6184 ± 0.0417352 (W 0.0644427) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.093737 ± 0.00465024 (W 0.00908056) | 0.097727 ± 0.0021724 (W 0.00387394) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.094327 ± 0.00185637 (W 0.00512919) | 0.100637 ± 0.00194918 (W 0.00223362) | - | 🔵 colmat 1.07× faster than `faer` (marginal: spread 0.81 of the difference) | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.8319 ± 0.00624932 (W 0.0874541) | 3.62861 ± 0.1043 (W 0.458592) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.81927 ± 0.0117129 (W 0.0873214) | 3.79633 ± 0.123389 (W 0.317334) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00367 ± 3.56417e-05 (W 3.15785e-05) | 0.00396 ± 2.08167e-05 (W 2.1822e-05) | 0.00714 ± 6.60328e-05 (W 4.98417e-05) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00476 ± 2.3094e-05 (W 0.000106227) | 0.00497 ± 4.3589e-05 (W 4.89816e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01455 ± 0.000138924 (W 0.000141973) | 0.018849 ± 0.000237551 (W 0.000592016) | 0.022909 ± 4.0501e-05 (W 7.40223e-05) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.016559 ± 0.000102632 (W 0.000113944) | 0.022469 ± 0.00351349 (W 0.00353909) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.027469 ± 0.000100947 (W 0.000232271) | 0.043348 ± 0.00378996 (W 0.0082086) | 0.051068 ± 6.05833e-05 (W 0.000779458) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.039129 ± 0.000706258 (W 0.00143367) | 0.059338 ± 0.00414628 (W 0.00485774) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.050669 ± 0.000264443 (W 0.000407031) | 0.092867 ± 0.00872526 (W 0.00964469) | 0.092817 ± 9.2376e-05 (W 0.000194036) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.085667 ± 0.000242487 (W 0.000339497) | 0.100647 ± 0.006161 (W 0.00882465) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.201854 ± 0.000762955 (W 0.00251683) | 0.560513 ± 0.0320458 (W 0.0258962) | 0.263152 ± 2.72547 (W 0.0875327) | 🔵 colmat 2.78× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.435776 ± 0.00151904 (W 0.00311849) | 0.584322 ± 0.0209229 (W 0.0194564) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.839273 ± 0.00405263 (W 0.0041714) | 2.57893 ± 0.0992509 (W 0.119924) | 0.905701 ± 0.0122577 (W 0.00659555) | 🔵 colmat 3.07× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.84376 ± 0.0150526 (W 0.00603976) | 2.84366 ± 7.76548 (W 0.0758685) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.126106 ± 0.000418609 (W 0.00111765) | 0.274992 ± 0.00253344 (W 0.00541642) | 0.161775 ± 0.000270617 (W 0.00105014) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.151066 ± 0.000336135 (W 0.00125274) | 0.329989 ± 0.0060344 (W 0.00753117) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 1.88651 ± 0.0469881 (W 0.00460741) | 4.08994 ± 0.23262 (W 0.020274) | 1.40649 ± 0.0161181 (W 0.00291938) | 🔵 colmat 2.17× faster than `faer` | 🔴 colmat 1.34× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 2.80467 ± 0.0215884 (W 0.00539635) | 5.12512 ± 0.00139185 (W 0.0493471) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.62464 ± 0.00191477 (W 0.00224594) | 1.73839 ± 0.019274 (W 0.0911403) | 1.32325 ± 0.00292399 (W 0.00933767) | 🔵 colmat 2.78× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `lu/256x4096/b1 [api-inclusive]` | 1.07645 ± 0.0212485 (W 0.00919653) | 2.57777 ± 0.0956396 (W 0.0788553) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.045529 ± 0.000422966 (W 0.000896924) | 0.099077 ± 0.000927919 (W 0.00608187) | 0.105746 ± 0.0638241 (W 0.00481109) | 🔵 colmat 2.18× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.076438 ± 0.000605318 (W 0.00125799) | 0.140056 ± 0.00193582 (W 0.00598669) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00669 ± 3.60555e-05 (W 2.8376e-05) | 0.005969 ± 8.27063e-05 (W 3.38408e-05) | 0.016689 ± 6.60328e-05 (W 5.20893e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00745 ± 8.96289e-05 (W 5.86626e-05) | 0.00719 ± 7.57188e-05 (W 4.92057e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.032399 ± 0.000158219 (W 9.60729e-05) | 0.027849 ± 0.000389971 (W 5.83627e-05) | 0.128266 ± 7e-05 (W 0.000877514) | 🔴 colmat 1.16× slower than `faer` | 🔵 colmat 3.96× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.032139 ± 0.000115326 (W 9.1815e-05) | 0.030689 ± 0.00042194 (W 0.000118828) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.106807 ± 0.000531131 (W 0.000342687) | 0.079607 ± 0.000544426 (W 0.000148136) | 0.434226 ± 0.000906697 (W 0.00088178) | 🔴 colmat 1.34× slower than `faer` | 🔵 colmat 4.07× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.113957 ± 0.000869742 (W 0.00133301) | 0.087937 ± 0.000130615 (W 0.000185979) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.200023 ± 0.00129534 (W 0.00165182) | 0.212754 ± 0.00050519 (W 0.00096307) | 1.03601 ± 0.00117914 (W 0.00264013) | 🔵 colmat 1.06× faster than `faer` | 🔵 colmat 5.18× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.222453 ± 0.00076952 (W 0.00133812) | 0.192744 ± 0.000445009 (W 0.00116487) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.740016 ± 0.00366767 (W 0.00226941) | 1.95334 ± 0.00573462 (W 0.0101072) | 8.83694 ± 0.0128517 (W 0.00986739) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 11.94× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.875053 ± 0.00141735 (W 0.00324312) | 1.73331 ± 0.00574342 (W 0.00683642) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.34313 ± 0.00870557 (W 0.00904455) | 11.3196 ± 0.107821 (W 0.0930334) | 70.865 ± 0.0916469 (W 0.0553172) | 🔵 colmat 3.39× faster than `faer` | 🔵 colmat 21.20× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.0211 ± 0.0308799 (W 0.0107269) | 10.4254 ± 0.0607955 (W 0.12715) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.276021 ± 0.000943981 (W 0.00144224) | 0.531863 ± 0.000621796 (W 0.00282457) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.291091 ± 0.00832569 (W 0.00222678) | 0.494704 ± 0.00623952 (W 0.00889519) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 6.15894 ± 0.0099522 (W 0.0313496) | 7.48436 ± 0.0113111 (W 0.107413) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.89222 ± 0.124838 (W 0.0359926) | 8.17545 ± 0.0757457 (W 0.053258) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.79759 ± 0.0588971 (W 0.0113226) | 19.7137 ± 0.0733118 (W 0.94651) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 4.8892 ± 0.0504008 (W 0.019405) | 18.5792 ± 0.304509 (W 0.0964597) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.32202 ± 0.000359212 (W 0.00184194) | 0.751626 ± 0.00589041 (W 0.00143756) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.31859 ± 0.0018078 (W 0.00107353) | 0.678679 ± 0.00207001 (W 0.00448158) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00169 ± 0.000141539 (W 1.14018e-05) | 0.00185 ± 0.000107858 (W 2.16795e-05) | 0.002 ± 5.50757e-05 (W 4.08656e-05) | · | 🔵 colmat 1.18× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00219 ± 1.1547e-05 (W 0.00012478) | 0.0023 ± 0.000118462 (W 1.51658e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.006079 ± 0.000256925 (W 3.57239e-05) | 0.00886 ± 0.000745352 (W 3.73524e-05) | 0.00795 ± 0.000329242 (W 5.93153e-05) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.007589 ± 3.50761e-05 (W 7.10577e-05) | 0.01013 ± 0.000772147 (W 3.37224e-05) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.0141 ± 0.000335152 (W 6.01107e-05) | 0.025479 ± 0.00451569 (W 0.00169142) | 0.02236 ± 0.000844405 (W 7.90399e-05) | 🔵 colmat 1.81× faster than `faer` (marginal: spread 0.70 of the difference) | 🔵 colmat 1.59× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.017909 ± 3.23574e-05 (W 0.000115453) | 0.034649 ± 0.00273754 (W 0.00160478) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.025869 ± 0.000183576 (W 0.000154208) | 0.044209 ± 0.00450761 (W 0.00420002) | 0.057029 ± 0.00126598 (W 0.000134708) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.030859 ± 0.000181751 (W 0.00018743) | 0.046118 ± 0.00273646 (W 0.00473081) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.082588 ± 0.000853686 (W 0.000373724) | 0.188774 ± 0.00360301 (W 0.00887106) | 0.172405 ± 0.00446008 (W 0.00961866) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.113066 ± 0.00104739 (W 0.00123014) | 0.231463 ± 0.00201694 (W 0.010741) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.31014 ± 0.00214481 (W 0.00320156) | 0.919061 ± 0.0117997 (W 0.0240354) | 0.588541 ± 0.00189517 (W 0.0305235) | 🔵 colmat 2.96× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-mkl` |  |
| `cholesky/n512/b1 [api-inclusive]` | 0.453146 ± 0.0030159 (W 0.00138988) | 1.09468 ± 0.00773061 (W 0.0587393) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 0 (W 5.21536e-05) | 0.0005 ± 1e-05 (W 1.30384e-05) | 0.00034 ± 5.7735e-07 (W 1.67988e-05) | 🔴 colmat 1.12× slower than `faer` (marginal: spread 0.87 of the difference) | 🔴 colmat 1.65× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00127 ± 1e-05 (W 4.20714e-05) | 0.00118 ± 1.73205e-05 (W 8.94427e-06) | 0.00069 ± 0 (W 2.50998e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.84× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0023 ± 2.08167e-05 (W 9.28978e-05) | 0.00215 ± 4.93288e-05 (W 3.78153e-05) | 0.00115 ± 5.7735e-06 (W 7.28011e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.62 of the difference) | 🔴 colmat 2.00× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00318 ± 2e-05 (W 0.000115149) | 0.00295 ± 2.3094e-05 (W 3.78153e-05) | 0.00172 ± 5.7735e-06 (W 8.94427e-06) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00928 ± 0.00011 (W 0.000124612) | 0.009249 ± 0.000164044 (W 0.000161994) | 0.005 ± 5.7735e-06 (W 1.51658e-05) | · | 🔴 colmat 1.86× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.02434 ± 0.000618512 (W 0.000502284) | 0.028709 ± 0.000478574 (W 0.000585773) | 0.02037 ± 7.3146e-05 (W 8.8347e-05) | 🔵 colmat 1.18× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.0046 ± 3.72872e-05 (W 4.16197e-05) | 0.00426 ± 1e-05 (W 2.88097e-05) | 0.00709 ± 1.76163e-05 (W 7.21339e-05) | 🔴 colmat 1.08× slower than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.005539 ± 7.47685e-05 (W 8.27176e-05) | 0.00518 ± 1.52753e-05 (W 3.35887e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.015139 ± 0.000282773 (W 7.35207e-05) | 0.018819 ± 0.000564269 (W 0.00206559) | 0.022799 ± 0.000133167 (W 0.000110649) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01753 ± 0.000100351 (W 7.08823e-05) | 0.023429 ± 0.00379384 (W 0.00321418) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029709 ± 0.000189033 (W 8.61974e-05) | 0.044578 ± 0.00270752 (W 0.00407298) | 0.050368 ± 7.508e-05 (W 0.000175072) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.033819 ± 0.000115902 (W 9.30054e-05) | 0.053909 ± 0.00304444 (W 0.00493828) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.051088 ± 0.000238956 (W 0.000415437) | 0.094837 ± 0.00504788 (W 0.00926845) | 0.091998 ± 0.000155211 (W 0.000805686) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.057748 ± 0.000125033 (W 0.000198601) | 0.108627 ± 0.0105526 (W 0.008842) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.197534 ± 0.000398873 (W 0.00159023) | 0.464906 ± 0.0266191 (W 0.324027) | 0.255152 ± 0.00387285 (W 0.00323729) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.436096 ± 0.000556447 (W 0.00187849) | 0.503484 ± 0.00926816 (W 0.0302092) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.745677 ± 0.00375029 (W 0.00358186) | 2.29256 ± 0.0752786 (W 0.0600652) | 0.892162 ± 0.18807 (W 0.00645042) | 🔵 colmat 3.07× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.74636 ± 0.00977821 (W 0.00406855) | 2.62296 ± 0.0308201 (W 0.111888) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.005759 ± 6.5041e-05 (W 3.02688e-05) | 0.048749 ± 0.00150213 (W 0.00117014) | 0.00705 ± 5.1316e-05 (W 5.19923e-05) | 🔵 colmat 8.46× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.020759 ± 9e-05 (W 3.676e-05) | 0.253912 ± 0.00780191 (W 0.00322987) | 0.035519 ± 0.00034176 (W 0.000101341) | 🔵 colmat 12.23× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.052488 ± 6.67108e-05 (W 4.80552e-05) | 0.503134 ± 0.0128384 (W 0.00916291) | 0.110436 ± 0.000343948 (W 0.000992865) | 🔵 colmat 9.59× faster than `faer` | 🔵 colmat 2.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.108177 ± 0.00102053 (W 6.12397e-05) | 0.717827 ± 0.020084 (W 0.00670338) | 0.120186 ± 0.00313976 (W 0.0017025) | 🔵 colmat 6.64× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.407887 ± 0.000286764 (W 0.0028165) | 2.08199 ± 0.0261436 (W 0.0242957) | 0.337189 ± 1.85265 (W 0.00520662) | 🔵 colmat 5.10× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 1.35269 ± 0.00494494 (W 0.0045737) | 6.0149 ± 0.106611 (W 0.0787208) | 1.49352 ± 0.00266429 (W 0.00976514) | 🔵 colmat 4.45× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.32952 ± 0.000740968 (W 0.00131227) | 1.13507 ± 0.0202805 (W 0.0122321) | 0.233353 ± 0.00091 (W 0.00320411) | 🔵 colmat 3.44× faster than `faer` | 🔴 colmat 1.41× slower than `lapack-mkl` |  |
| `qr_factor/4096x256/b1` | 4.83903 ± 0.00802773 (W 0.0319267) | 15.1514 ± 0.102955 (W 1.22793) | 3.32283 ± 0.0778644 (W 0.102479) | 🔵 colmat 3.13× faster than `faer` | 🔴 colmat 1.46× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.59996 ± 0.00314369 (W 0.00330998) | 4.68511 ± 0.199424 (W 0.0385815) | 1.97798 ± 0.00696439 (W 0.00770521) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.116696 ± 0.000601083 (W 0.000982588) | 0.412867 ± 0.000675006 (W 0.0110194) | 0.101587 ± 0.00117531 (W 0.00274746) | 🔵 colmat 3.54× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01127 ± 4.72582e-05 (W 4.27808e-05) | 0.058468 ± 0.00240641 (W 0.00165295) | 0.01415 ± 2.36714e-05 (W 3.72599e-05) | 🔵 colmat 5.19× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01292 ± 8.62168e-05 (W 6.16141e-05) | 0.059199 ± 0.00166608 (W 0.00233816) | - | 🔵 colmat 4.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.045049 ± 0.000157672 (W 0.000112006) | 0.297451 ± 0.0110636 (W 0.00252305) | 0.059488 ± 0.000243064 (W 0.000504262) | 🔵 colmat 6.60× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.049079 ± 0.000474816 (W 0.000138933) | 0.29601 ± 0.00158752 (W 0.00408774) | - | 🔵 colmat 6.03× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.098617 ± 0.000464579 (W 0.0002386) | 0.61937 ± 0.0253841 (W 0.00809497) | 0.158275 ± 0.00127226 (W 0.00226387) | 🔵 colmat 6.28× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.127396 ± 0.000449333 (W 0.000895779) | 0.63883 ± 0.016017 (W 0.0115408) | - | 🔵 colmat 5.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.183835 ± 0.000691583 (W 0.0013954) | 0.875763 ± 0.0205462 (W 0.00772352) | 0.188054 ± 0.00213197 (W 0.00197948) | 🔵 colmat 4.76× faster than `faer` | · |  |
| `qr/n128/b1 [api-inclusive]` | 0.254362 ± 0.00123089 (W 0.00124153) | 0.9368 ± 0.00357357 (W 0.00518678) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.570762 ± 0.00244003 (W 0.018019) | 2.59075 ± 0.0141322 (W 0.0462806) | 0.566052 ± 0.00141609 (W 0.00526316) | 🔵 colmat 4.54× faster than `faer` | · |  |
| `qr/n256/b1 [api-inclusive]` | 0.968049 ± 0.00724606 (W 0.00391726) | 2.80815 ± 0.142751 (W 0.0248067) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.92508 ± 0.00640277 (W 0.0933644) | 8.65337 ± 0.0554751 (W 0.126039) | 2.72694 ± 0.00524189 (W 0.010968) | 🔵 colmat 4.50× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 3.45425 ± 0.0150422 (W 0.0106167) | 9.16809 ± 0.621241 (W 1.24951) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.405757 ± 0.00270493 (W 0.00281761) | 1.23265 ± 0.0161479 (W 0.00674226) | 0.340599 ± 0.00245132 (W 0.00581926) | 🔵 colmat 3.04× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 0.655859 ± 0.00245715 (W 0.00522909) | 1.40423 ± 0.108064 (W 0.335321) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 6.52354 ± 0.174345 (W 0.123585) | 20.786 ± 0.163941 (W 0.90527) | 7.29886 ± 0.208569 (W 0.110634) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 10.6026 ± 0.0133914 (W 0.0761866) | 25.0987 ± 1.89259 (W 2.32872) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.73321 ± 0.0066495 (W 0.00330387) | 5.28248 ± 0.0828105 (W 0.0533992) | 2.19823 ± 0.0103124 (W 0.0100725) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 2.46262 ± 0.0138621 (W 0.00641566) | 6.12443 ± 0.245508 (W 0.101552) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.129326 ± 0.000632076 (W 0.000717655) | 0.431587 ± 0.024878 (W 0.0105786) | 0.126876 ± 0.00126895 (W 0.00259586) | 🔵 colmat 3.34× faster than `faer` | · | `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.175864 ± 0.00300253 (W 0.00117363) | 0.497154 ± 0.00503991 (W 0.0119949) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.039979 ± 0.000153948 (W 0.000103698) | 0.095217 ± 0.000353412 (W 0.000164712) | 0.036929 ± 0.000174356 (W 7.45131e-05) | 🔵 colmat 2.38× faster than `faer` | 🔴 colmat 1.08× slower than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.040198 ± 5.9808e-05 (W 0.000116598) | 0.094787 ± 0.000708684 (W 0.000138816) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.147496 ± 0.000623266 (W 0.000280138) | 0.357999 ± 0.000205183 (W 0.0011512) | 0.178535 ± 0.000278981 (W 0.00105892) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.146985 ± 0.000864079 (W 0.000288938) | 0.354219 ± 0.000880076 (W 0.00213015) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.364379 ± 0.000954621 (W 0.0010561) | 0.790315 ± 0.00415332 (W 0.00145491) | 0.408617 ± 0.000432936 (W 0.00171777) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.376548 ± 0.0151542 (W 0.00147005) | 0.791155 ± 0.00317668 (W 0.00132627) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.679068 ± 0.00274422 (W 0.00140569) | 1.40228 ± 0.00103665 (W 0.0115054) | 0.773676 ± 0.00302274 (W 0.00239453) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.678199 ± 0.0020117 (W 0.00107772) | 1.41503 ± 0.0115393 (W 0.0103193) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.05044 ± 0.0115631 (W 0.00615192) | 7.76935 ± 0.0133709 (W 0.0176762) | 4.16646 ± 0.0102696 (W 0.0055618) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 3.04439 ± 0.00349918 (W 0.00784687) | 7.84417 ± 0.0145003 (W 0.0224503) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 13.1042 ± 0.0857938 (W 0.0183146) | 31.979 ± 1.05949 (W 1.08144) | 17.3872 ± 0.497824 (W 0.744221) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 13.1466 ± 0.0529602 (W 0.0233747) | 32.2334 ± 0.368741 (W 0.64174) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.565332 ± 0.00232896 (W 0.00153654) | 1.58472 ± 0.0131943 (W 0.00612121) | 0.562562 ± 0.00504884 (W 0.0180657) | 🔵 colmat 2.80× faster than `faer` | · |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.565062 ± 0.00205669 (W 0.00256155) | 1.58568 ± 0.0140298 (W 0.0123422) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 9.76312 ± 0.0126829 (W 0.0109449) | 23.8574 ± 0.102169 (W 0.203373) | 9.67762 ± 0.0312742 (W 0.135415) | 🔵 colmat 2.44× faster than `faer` | · |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 9.7817 ± 0.144954 (W 0.0252181) | 23.7937 ± 0.369538 (W 1.23227) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 12.9937 ± 0.0295863 (W 0.507981) | 28.2251 ± 0.535475 (W 11.0271) | 55.8435 ± 0.0941762 (W 1.66955) | 🔵 colmat 2.17× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 4.30× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 13.0265 ± 0.0317447 (W 0.0561737) | 28.0039 ± 0.188407 (W 0.244007) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.600791 ± 0.00324362 (W 0.00284393) | 1.60226 ± 0.017001 (W 0.0191656) | 1.6989 ± 0.00995834 (W 0.00622272) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.603441 ± 0.00344281 (W 0.00420795) | 1.59486 ± 0.0148399 (W 0.0148952) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.097127 ± 0.000686246 (W 0.000899234) | 0.122976 ± 0.00238475 (W 0.00101027) | 0.138465 ± 0.00116666 (W 0.00110081) | 🔵 colmat 1.27× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.096747 ± 7.37111e-05 (W 0.000203421) | 0.122696 ± 0.000606822 (W 0.000644166) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.336019 ± 0.00947229 (W 0.00171321) | 0.65173 ± 0.00215878 (W 0.0028042) | 0.547613 ± 0.00365526 (W 0.004062) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n64/b1 [api-inclusive]` | 0.33079 ± 0.000877497 (W 0.00164897) | 0.65788 ± 0.00144369 (W 0.00239899) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.671599 ± 0.00714561 (W 0.0030854) | 1.49214 ± 0.0115751 (W 0.00577502) | 1.07756 ± 0.00293548 (W 0.00420181) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.676269 ± 0.00237131 (W 0.00202979) | 1.50686 ± 0.016001 (W 0.005834) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.18488 ± 0.00334199 (W 0.00687061) | 2.09678 ± 0.0511073 (W 0.0734737) | 1.96536 ± 0.00729731 (W 0.00527867) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.18204 ± 0.00289417 (W 0.00569966) | 2.08309 ± 0.122767 (W 0.0439061) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 4.55437 ± 0.0299427 (W 0.00980964) | 10.3556 ± 0.0453137 (W 0.06603) | 8.43789 ± 0.0345133 (W 0.0268898) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `svd_thin/n256/b1 [api-inclusive]` | 4.5706 ± 0.0116487 (W 0.0120335) | 10.4529 ± 0.0208313 (W 0.101976) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 17.8281 ± 0.0434871 (W 0.0921697) | 42.0587 ± 0.284309 (W 1.41664) | 38.9096 ± 1.09578 (W 0.828456) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 17.946 ± 0.0537024 (W 0.689671) | 43.0096 ± 0.414718 (W 0.760312) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.829874 ± 0.002206 (W 0.00523523) | 2.04954 ± 0.0355299 (W 0.0107679) | 1.31817 ± 0.00309013 (W 0.0129393) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.838484 ± 0.00541927 (W 0.00395652) | 2.11028 ± 0.207628 (W 0.0141239) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 12.669 ± 0.411777 (W 0.653905) | 34.1806 ± 0.277773 (W 1.09738) | 21.7998 ± 0.313129 (W 1.44495) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 12.8529 ± 0.351713 (W 0.044453) | 34.6231 ± 0.369097 (W 1.96378) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.6513 ± 0.0330817 (W 0.0674151) | 37.4109 ± 0.472136 (W 1.93787) | 68.5162 ± 0.348046 (W 1.54346) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 4.38× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.7618 ± 0.380735 (W 0.0316032) | 37.5768 ± 0.374267 (W 0.912822) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.848554 ± 0.00475146 (W 0.00701422) | 2.05624 ± 0.0248743 (W 0.0160151) | 2.77958 ± 0.163206 (W 0.0298544) | 🔵 colmat 2.42× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.872703 ± 0.00520306 (W 0.00554718) | 2.08757 ± 0.0184433 (W 0.0901348) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.043999 ± 0.00026976 (W 0.000259361) | 0.075758 ± 0.000513086 (W 4.6436e-05) | 0.078068 ± 0.000241572 (W 0.000848426) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.044519 ± 0.000285325 (W 0.000243478) | 0.075298 ± 0.000652135 (W 0.000124705) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.128856 ± 0.000724316 (W 0.00525192) | 0.32759 ± 0.00102238 (W 0.00274407) | 0.198324 ± 0.00185652 (W 0.00453284) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.140625 ± 0.000811308 (W 0.00265291) | 0.32652 ± 0.00209041 (W 0.00173019) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.242712 ± 0.00184715 (W 0.00169142) | 0.810415 ± 0.00438809 (W 0.020988) | 0.495575 ± 0.00282589 (W 0.00648143) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 2.04× faster than `lapack-mkl` |  |
| `eigh/n96/b1 [api-inclusive]` | 0.243843 ± 0.000474078 (W 0.00120529) | 0.810244 ± 0.00277107 (W 0.0044712) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.410057 ± 0.000889513 (W 0.00204173) | 1.53888 ± 0.00367383 (W 0.00518142) | 0.93367 ± 0.0047287 (W 0.0150673) | 🔵 colmat 3.75× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 0.409468 ± 0.00154346 (W 0.00210515) | 1.56131 ± 0.00782295 (W 0.00782502) | - | 🔵 colmat 3.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.35133 ± 0.000340196 (W 0.0052301) | 5.10702 ± 0.123609 (W 0.186773) | 3.38508 ± 0.0783209 (W 0.00893922) | 🔵 colmat 3.78× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `eigh/n256/b1 [api-inclusive]` | 1.36865 ± 0.00794269 (W 0.00538543) | 4.99016 ± 0.00776599 (W 0.0923331) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 5.14863 ± 0.0268021 (W 0.0281127) | 18.5112 ± 0.304338 (W 0.646115) | 11.0625 ± 0.00907205 (W 0.0343169) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 5.19638 ± 0.0141632 (W 0.0151088) | 18.751 ± 0.244029 (W 0.184843) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details open markdown="1">
<summary><code>eig</code>: f64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.204223 ± 0.000152775 (W 0.000819692) | - | 0.206283 ± 0.00027573 (W 0.000700027) | - | · | `*` one row has no measurement here |
| `eig/n64/b1` | 0.929171 ± 0.00134656 (W 0.00205937) | - | 1.20083 ± 0.000890618 (W 0.000784249) | - | 🔵 colmat 1.29× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 3.05019 ± 0.00782412 (W 0.00450584) | - | 3.61683 ± 0.00340841 (W 0.00903966) | - | 🔵 colmat 1.19× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 5.24763 ± 0.0410988 (W 0.00951157) | - | 7.70521 ± 0.0501288 (W 0.016654) | - | 🔵 colmat 1.47× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 23.428 ± 0.0762207 (W 0.0957535) | - | 33.4347 ± 0.187766 (W 1.85043) | - | 🔵 colmat 1.43× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 158.351 ± 0.113999 (W 0.283325) | - | 333.368 ± 0.563946 (W 1.66177) | - | 🔵 colmat 2.11× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details open markdown="1">
<summary><code>householder_apply</code>: f64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00502 ± 2.51661e-05 (W 9.73766e-05) | 0.00466 ± 5.85947e-05 (W 0.000453354) | 0.075538 ± 0.00178576 (W 0.00581345) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔵 colmat 15.05× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00509 ± 6.80686e-05 (W 0.00062996) | 0.00503 ± 0.00038553 (W 0.00046089) | 0.00784 ± 0.000131036 (W 2.07894e-05) | · | 🔵 colmat 1.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01045 ± 0.000169589 (W 0.000258378) | 0.021199 ± 0.00363944 (W 0.00374281) | 0.103037 ± 0.00118052 (W 0.00545301) | 🔵 colmat 2.03× faster than `faer` (marginal: spread 0.60 of the difference) | 🔵 colmat 9.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.01014 ± 2.64575e-05 (W 0.000268969) | 0.018929 ± 0.0017608 (W 0.00281314) | 0.022319 ± 0.000300222 (W 0.000354384) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.02525 ± 0.000395235 (W 0.000481048) | 0.059578 ± 0.00216989 (W 0.00221282) | 0.220933 ± 0.0042435 (W 0.00949949) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 8.75× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.024639 ± 0.000138684 (W 0.00022775) | 0.058998 ± 0.00204074 (W 0.00370419) | 0.037609 ± 0.000705006 (W 0.00104139) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.035059 ± 0.000308923 (W 0.000673276) | 0.097157 ± 0.00252136 (W 0.00590086) | 0.386488 ± 0.00337065 (W 0.00923477) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 11.02× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.035139 ± 0.000121655 (W 0.000471229) | 0.096257 ± 0.00484362 (W 0.00530276) | 0.057768 ± 0.00624902 (W 0.00116394) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.129236 ± 0.00216062 (W 0.00117939) | 0.464995 ± 0.0231284 (W 0.0566661) | 1.21981 ± 0.00387498 (W 0.0106372) | 🔵 colmat 3.60× faster than `faer` | 🔵 colmat 9.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.129726 ± 0.00151744 (W 0.00117468) | 0.458465 ± 0.0152333 (W 0.0262525) | 0.236743 ± 0.000675006 (W 0.001468) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.6401 ± 0.00142131 (W 0.00250032) | 1.60299 ± 0.0150884 (W 0.0739033) | 8.92439 ± 0.0940113 (W 0.0138101) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 13.94× faster than `lapack-mkl` |  |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.64207 ± 0.00248843 (W 0.00386744) | 1.52328 ± 0.0205473 (W 0.0730552) | 1.25194 ± 0.0112067 (W 0.00770868) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.065958 ± 0.00142514 (W 0.000681887) | 0.113296 ± 0.00188559 (W 0.00281167) | 0.249392 ± 0.00373888 (W 0.00443826) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 3.78× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.066068 ± 0.00100927 (W 0.00096853) | 0.108187 ± 0.0018726 (W 0.00191508) | 0.099667 ± 0.032411 (W 0.00106181) | 🔵 colmat 1.64× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.6411 ± 0.0207813 (W 0.161345) | 4.12532 ± 0.255401 (W 0.310506) | 4.20648 ± 0.210716 (W 0.00855647) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.6241 ± 0.0892201 (W 0.0719021) | 3.44836 ± 0.153477 (W 0.419162) | 3.59596 ± 0.0126842 (W 0.006008) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00934 ± 3e-05 (W 5.31244e-05) | 0.00698 ± 0.00031241 (W 4.95903e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01078 ± 5.0797e-05 (W 9.43679e-05) | 0.00757 ± 0.000177858 (W 5.78291e-05) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.037449 ± 0.000905612 (W 0.000383987) | 0.032329 ± 0.000328075 (W 0.00015035) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.038569 ± 9.55528e-05 (W 0.000287849) | 0.030329 ± 0.000422177 (W 0.000149164) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.080888 ± 0.000408575 (W 0.000579632) | 0.082247 ± 0.0106825 (W 0.00143527) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.118727 ± 0.000816129 (W 0.00112139) | 0.081227 ± 0.00129932 (W 0.0143868) | - | 🔴 colmat 1.46× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.164205 ± 0.00356172 (W 0.00341326) | 0.368278 ± 0.0112151 (W 0.00955112) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.234482 ± 0.000835169 (W 0.00221049) | 0.208244 ± 0.0190474 (W 0.0237108) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.598882 ± 0.0195862 (W 0.0711163) | 2.80275 ± 0.0341827 (W 0.025295) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 1.02572 ± 0.00452284 (W 0.248437) | 1.55666 ± 0.0736487 (W 0.151885) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.0416 ± 0.00556369 (W 0.00709496) | 9.36777 ± 0.0457799 (W 0.142949) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 3.91245 ± 0.0630124 (W 0.056254) | 5.75326 ± 0.0401662 (W 0.0589533) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.478745 ± 0.00141234 (W 0.00197128) | 1.01197 ± 0.00808019 (W 0.00551822) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.441326 ± 0.000910018 (W 0.00195939) | 0.544903 ± 0.00238632 (W 0.00503031) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 6.33845 ± 0.00778407 (W 0.0076024) | 41.5001 ± 0.22403 (W 0.313725) | - | 🔵 colmat 6.55× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 8.66749 ± 0.0654542 (W 0.0174441) | 16.5309 ± 0.116988 (W 0.147913) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 2.05583 ± 0.077091 (W 0.00782344) | 13.7932 ± 0.432432 (W 0.24768) | - | 🔵 colmat 6.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.81258 ± 0.106078 (W 0.0147686) | 10.0976 ± 24.3408 (W 0.656946) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.131686 ± 0.00217203 (W 0.002385) | 0.466306 ± 0.00231734 (W 0.00723287) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.194124 ± 0.000222336 (W 0.00173305) | 0.282841 ± 0.00321229 (W 0.00463859) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.01054 ± 8.06866e-05 (W 5.51117e-05) | 0.009269 ± 7.05006e-05 (W 2.03273e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.012939 ± 7.59408e-05 (W 0.00017841) | 0.01048 ± 2.08167e-05 (W 6.54011e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.070027 ± 0.000198369 (W 0.000348729) | 0.055808 ± 0.000292592 (W 0.000220758) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.078307 ± 0.000500633 (W 0.000421792) | 0.060278 ± 0.000302875 (W 0.000298264) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.171935 ± 0.000755725 (W 0.00202553) | 0.173694 ± 0.000899237 (W 0.00117262) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.231252 ± 0.00261838 (W 0.00104138) | 0.175485 ± 0.00018374 (W 0.00149229) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.282821 ± 0.000427122 (W 0.000998223) | 0.543813 ± 0.00496082 (W 0.0043771) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.384168 ± 0.00227111 (W 0.00183559) | 0.512613 ± 0.00298623 (W 0.00291141) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.14474 ± 0.0182704 (W 0.00483309) | 4.45185 ± 0.0505563 (W 0.00837454) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.5105 ± 0.0116401 (W 0.00399118) | 4.09784 ± 0.0408073 (W 0.00978784) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.63036 ± 0.169186 (W 0.249274) | 18.2678 ± 0.0846284 (W 0.0593763) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 7.01739 ± 0.0444296 (W 0.0147628) | 18.9658 ± 0.136694 (W 0.145067) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.63274 ± 0.00313744 (W 0.00267466) | 1.79871 ± 0.0573532 (W 0.016854) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.573412 ± 0.00391268 (W 0.00209577) | 1.18537 ± 0.00598207 (W 0.00230735) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 11.3825 ± 0.357222 (W 1.23192) | 48.3354 ± 0.645156 (W 1.75442) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 13.3387 ± 0.118064 (W 0.0563567) | 20.7521 ± 0.0958388 (W 0.739911) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.92799 ± 0.196973 (W 0.336252) | 11.4391 ± 0.391014 (W 0.214654) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 10.6031 ± 0.187877 (W 0.583386) | 41.0379 ± 13.461 (W 0.907361) | - | 🔵 colmat 3.87× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.401237 ± 0.00210639 (W 0.00207564) | 1.07028 ± 0.00218904 (W 0.00130694) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.467815 ± 0.00532363 (W 0.00300964) | 1.64335 ± 0.00165307 (W 0.00560001) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00414 ± 1e-05 (W 2.50839e-05) | 0.006049 ± 2.85832e-05 (W 2.51635e-05) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.003799 ± 0.000158547 (W 0.000121496) | 0.003479 ± 1.70392e-05 (W 2.32422e-05) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01885 ± 0.00146458 (W 5.41692e-05) | 0.046718 ± 0.000283608 (W 0.000171899) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.019089 ± 2.95014e-05 (W 7.85576e-05) | 0.02033 ± 0.000167482 (W 6.9995e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.046319 ± 0.00024023 (W 0.000191396) | 0.084768 ± 0.00241711 (W 0.00192724) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.046448 ± 0.000131149 (W 0.000122521) | 0.056458 ± 0.00251907 (W 0.00457554) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.079628 ± 0.000245941 (W 0.000220593) | 0.172084 ± 0.00488743 (W 0.00531491) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.086257 ± 0.000642628 (W 0.000214386) | 0.109646 ± 0.00909681 (W 0.0106795) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.73 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.271042 ± 0.00235687 (W 0.00113683) | 0.869422 ± 0.0139673 (W 0.0573923) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.325269 ± 0.00136407 (W 0.00091445) | 0.572162 ± 0.10732 (W 0.0218466) | - | 🔵 colmat 1.76× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.831653 ± 0.00311105 (W 0.0041773) | 2.46342 ± 0.173143 (W 0.120664) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.35245 ± 0.00562686 (W 0.0168542) | 2.32762 ± 0.0124256 (W 0.0444372) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00085 ± 5.7735e-06 (W 0.000119038) | 0.00072 ± 1.1547e-05 (W 3.70135e-05) | 0.00064 ± 5.7735e-06 (W 1.73205e-05) | 🔴 colmat 1.18× slower than `faer` (marginal: spread 0.92 of the difference) | 🔴 colmat 1.33× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00203 ± 1e-05 (W 3.71484e-05) | 0.00175 ± 1e-05 (W 3.63346e-05) | 0.00168 ± 5.7735e-06 (W 2.38747e-05) | 🔴 colmat 1.16× slower than `faer` | 🔴 colmat 1.21× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00365 ± 1.1547e-05 (W 4.4578e-05) | 0.00321 ± 2.08167e-05 (W 2.58844e-05) | 0.00312 ± 5.7735e-06 (W 2.23607e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.17× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.0054 ± 4e-05 (W 6.21788e-05) | 0.00479 ± 4.98029e-05 (W 3.20936e-05) | 0.005029 ± 2.09841e-05 (W 1.6769e-05) | 🔴 colmat 1.13× slower than `faer` | 🔴 colmat 1.07× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.014 ± 4.95008e-05 (W 6.53781e-05) | 0.0154 ± 0.000210191 (W 4.66187e-05) | 0.01732 ± 0.000214554 (W 0.00010271) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.035159 ± 0.000196044 (W 0.00018431) | 0.042459 ± 0.00100424 (W 0.000457549) | 0.064008 ± 0.000343948 (W 0.000899739) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00947 ± 2.28108e-05 (W 5.44637e-05) | 0.00768 ± 2.3094e-05 (W 3.055e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.011929 ± 5.04017e-05 (W 0.000144704) | 0.00832 ± 2.58908e-05 (W 5.114e-05) | - | 🔴 colmat 1.43× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.033289 ± 0.000310859 (W 0.000290973) | 0.032549 ± 0.000185203 (W 0.000114586) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.040069 ± 0.000200749 (W 0.000115815) | 0.032179 ± 0.000280238 (W 6.05805e-05) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.071398 ± 0.000485799 (W 0.000769192) | 0.085798 ± 0.00891972 (W 0.00921743) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.078868 ± 0.000130347 (W 0.000284548) | 0.085427 ± 0.0149918 (W 0.0112724) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.131526 ± 0.000221886 (W 0.00167691) | 0.267052 ± 0.00516088 (W 0.00812034) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.151405 ± 0.000424421 (W 0.000638638) | 0.206984 ± 0.00353564 (W 0.0256677) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.588482 ± 0.00258111 (W 0.0248279) | 2.15428 ± 0.018498 (W 0.0229921) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.64423 ± 0.000600083 (W 0.0029598) | 1.20756 ± 0.108505 (W 0.0479212) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.04915 ± 0.471812 (W 0.60616) | 7.93339 ± 0.164764 (W 0.0746006) | - | 🔵 colmat 3.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.65641 ± 0.0549698 (W 0.018395) | 5.27953 ± 0.0398922 (W 0.0691884) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.025189 ± 0.000135525 (W 0.000176341) | 0.068148 ± 0.00143297 (W 0.00267913) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.071358 ± 0.00182485 (W 0.000186157) | 0.350519 ± 0.00484538 (W 0.00463174) | - | 🔵 colmat 4.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.197434 ± 0.000940443 (W 0.00124644) | 0.674078 ± 0.0211546 (W 0.0113221) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.33559 ± 0.00149587 (W 0.00236845) | 1.13666 ± 0.0749415 (W 0.0195272) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.02759 ± 0.00373117 (W 0.0593078) | 4.51455 ± 0.179349 (W 0.0454886) | - | 🔵 colmat 4.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 3.10064 ± 0.00520781 (W 0.00719131) | 18.1715 ± 0.349966 (W 1.15492) | - | 🔵 colmat 5.86× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.775446 ± 0.00266638 (W 0.00291275) | 3.07352 ± 0.0507561 (W 0.0913534) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 11.3105 ± 0.566311 (W 0.371615) | 85.3751 ± 1.35746 (W 2.79332) | - | 🔵 colmat 7.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 4.76682 ± 0.264008 (W 0.0124494) | 11.0834 ± 1.00912 (W 0.809036) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.419927 ± 0.00112668 (W 0.00214401) | 0.760086 ± 0.00543767 (W 0.0105299) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.047448 ± 1.12694e-05 (W 0.00053705) | 0.087937 ± 0.00197923 (W 0.00247756) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.02467 ± 0.000921709 (W 0.00011119) | 0.081337 ± 0.00141001 (W 0.00174791) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.119677 ± 0.000216002 (W 0.000634521) | 0.426786 ± 0.00594228 (W 0.00834616) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.123896 ± 0.00136994 (W 0.00174895) | 0.392858 ± 0.00725079 (W 0.00700063) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.281982 ± 0.000635421 (W 0.00163525) | 0.840523 ± 0.0163146 (W 0.0208595) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.33745 ± 0.00129576 (W 0.0029142) | 0.814295 ± 0.0137403 (W 0.0118809) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.508994 ± 0.00315902 (W 0.00200188) | 1.44317 ± 0.112688 (W 0.0113465) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.60868 ± 0.00162527 (W 0.0029124) | 1.33019 ± 0.112579 (W 0.0139533) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.39412 ± 0.00890069 (W 0.00521899) | 5.36532 ± 0.036883 (W 0.0685528) | - | 🔵 colmat 3.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 2.11934 ± 0.00865021 (W 0.00959686) | 4.54326 ± 0.413791 (W 0.0590046) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.65654 ± 0.0738616 (W 0.0555534) | 22.3125 ± 0.0276742 (W 2.09093) | - | 🔵 colmat 4.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 7.35905 ± 0.271154 (W 0.0615167) | 17.8823 ± 1.36079 (W 0.775684) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 1.03676 ± 0.0649663 (W 0.0170094) | 3.39726 ± 0.0902926 (W 0.34154) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.32203 ± 0.00821227 (W 0.00759526) | 1.9504 ± 0.0258557 (W 0.0152605) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 17.9181 ± 0.214599 (W 0.139751) | 99.1589 ± 0.358026 (W 2.59809) | - | 🔵 colmat 5.53× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 27.0881 ± 0.277357 (W 0.891658) | 49.2415 ± 4.16409 (W 1.49608) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 5.00817 ± 0.487152 (W 0.139318) | 11.4223 ± 0.782776 (W 0.205724) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 7.46096 ± 0.266426 (W 0.0737816) | 15.3183 ± 0.822127 (W 0.170704) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.450156 ± 0.00653129 (W 0.00375018) | 0.795575 ± 0.0114424 (W 0.0090636) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.388188 ± 0.00368109 (W 0.00199311) | 0.782366 ± 0.00859411 (W 0.0168632) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.049498 ± 0.000125301 (W 7.7957e-05) | 0.107617 ± 0.000701166 (W 0.00067173) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.049849 ± 0.000123977 (W 0.000150347) | 0.107726 ± 0.000599456 (W 0.000173679) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.218573 ± 0.0035844 (W 0.00115984) | 0.435796 ± 0.00132866 (W 0.0015546) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.218893 ± 0.000489932 (W 0.00087288) | 0.431867 ± 0.00181989 (W 0.000793921) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.546813 ± 0.00172965 (W 0.00117407) | 1.02103 ± 0.000366947 (W 0.000596948) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.545403 ± 0.000853803 (W 0.00157025) | 1.01154 ± 0.00149516 (W 0.00109376) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 1.00686 ± 0.00356828 (W 0.00143809) | 2.04463 ± 0.00383993 (W 0.00537796) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.00871 ± 0.00313976 (W 0.00263064) | 2.04486 ± 0.00291616 (W 0.00547408) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.69331 ± 0.18184 (W 0.015973) | 13.0366 ± 0.0613141 (W 0.0255319) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 4.97396 ± 0.149264 (W 0.0127872) | 13.1412 ± 0.0919679 (W 0.201982) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 24.5624 ± 0.0453291 (W 0.0799178) | 41.362 ± 0.73567 (W 0.297569) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 24.6198 ± 0.0803774 (W 0.135576) | 42.0604 ± 0.422448 (W 0.868851) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.03951 ± 0.00299186 (W 0.00494118) | 2.04957 ± 0.0275379 (W 0.0142218) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.03629 ± 0.00203766 (W 0.00248067) | 2.04921 ± 0.0252529 (W 0.0982154) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 24.7465 ± 0.0643174 (W 0.272185) | 47.5093 ± 2.76827 (W 2.15715) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 24.9875 ± 0.192701 (W 0.671268) | 47.6885 ± 2.51319 (W 1.41249) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 18.206 ± 0.305168 (W 0.771321) | 40.9863 ± 0.576911 (W 2.52545) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 18.2271 ± 0.00940317 (W 0.270615) | 41.549 ± 0.454621 (W 1.15876) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 1.0202 ± 0.0089852 (W 0.00406044) | 2.03535 ± 0.0888421 (W 0.0270912) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.03176 ± 0.0107185 (W 0.00505058) | 2.02481 ± 0.0154026 (W 0.0199763) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.126356 ± 0.000217025 (W 0.000156301) | 0.156305 ± 0.000503885 (W 0.000796649) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.126936 ± 0.000846798 (W 0.00022634) | 0.155635 ± 0.000247205 (W 0.000358371) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.456566 ± 0.00101032 (W 0.00203553) | 0.777365 ± 0.00143921 (W 0.00379985) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.462795 ± 0.000525738 (W 0.00217145) | 0.786135 ± 0.00534081 (W 0.00453123) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.95449 ± 0.00553253 (W 0.00258073) | 1.98507 ± 0.00391697 (W 0.00697661) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.952781 ± 0.00365715 (W 0.00153599) | 1.99641 ± 0.00809612 (W 0.0111903) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.73411 ± 0.00699348 (W 0.00518932) | 2.97581 ± 0.0553685 (W 0.0665594) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.74289 ± 0.0109099 (W 0.00608359) | 3.02026 ± 0.00446026 (W 0.0594433) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.78866 ± 0.171133 (W 0.0176728) | 16.7594 ± 0.0398781 (W 0.132244) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 6.78613 ± 0.165158 (W 0.0338103) | 17.2139 ± 0.0660184 (W 0.644663) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 31.9916 ± 0.0339387 (W 0.979564) | 56.5677 ± 2.48971 (W 1.92242) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1 [api-inclusive]` | 32.154 ± 0.147123 (W 0.325808) | 57.0663 ± 0.566352 (W 1.12453) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.41548 ± 0.00181976 (W 0.0639094) | 2.90409 ± 0.0166393 (W 0.0795839) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.43844 ± 0.0185218 (W 0.00573512) | 2.89681 ± 0.075076 (W 0.0339129) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 32.4299 ± 0.0878657 (W 0.571128) | 65.7598 ± 0.937442 (W 1.30837) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 32.6841 ± 0.0562887 (W 0.81702) | 66.7881 ± 1.13558 (W 1.52418) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 26.4486 ± 0.346129 (W 1.16845) | 60.2341 ± 2.82745 (W 1.86525) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 26.57 ± 0.0196456 (W 1.37518) | 61.1249 ± 0.973449 (W 4.14008) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 1.46065 ± 0.00668081 (W 0.00511156) | 3.00109 ± 0.333147 (W 0.424495) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.47461 ± 0.00993484 (W 0.00738456) | 3.00084 ± 0.0160849 (W 0.0376225) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055418 ± 0.00037899 (W 0.00028607) | 0.094127 ± 9.84886e-05 (W 0.000265198) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.056338 ± 0.000302655 (W 0.00062149) | 0.093898 ± 0.000333227 (W 0.000177961) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.185514 ± 0.000848587 (W 0.00139679) | 0.410487 ± 0.000432666 (W 0.00443326) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.187584 ± 0.000294449 (W 0.00136164) | 0.411927 ± 0.00251733 (W 0.00213368) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.360128 ± 0.0013958 (W 0.00155149) | 1.0103 ± 0.00104806 (W 0.00881349) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.362598 ± 0.00202778 (W 0.00182831) | 1.01343 ± 0.00106232 (W 0.00815938) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.641069 ± 0.00469573 (W 0.00329356) | 1.96392 ± 0.066807 (W 0.00894082) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.64353 ± 0.00570491 (W 0.00259427) | 1.97505 ± 0.00226655 (W 0.015085) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.1651 ± 0.127936 (W 0.0854445) | 7.53644 ± 0.08131 (W 0.0670929) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.18935 ± 0.00859751 (W 0.00810419) | 7.55211 ± 0.0153645 (W 0.072106) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.57083 ± 0.0327709 (W 0.0572955) | 27.8114 ± 0.59027 (W 0.62882) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 8.68602 ± 0.18689 (W 0.156548) | 27.3195 ± 0.0888779 (W 0.473083) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, c order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.422667 ± 0.000656074 (W 0.00167991) | - | - | - | - | `*` one row has no measurement here |
| `eig/n64/b1` | 2.22978 ± 0.00190764 (W 0.00381979) | - | - | - | - | `*` one row has no measurement here |
| `eig/n96/b1` | 5.94133 ± 0.0185978 (W 0.00863447) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.1542 ± 0.0134619 (W 0.221088) | - | - | - | - | `*` one row has no measurement here |
| `eig/n256/b1` | 48.5298 ± 0.111107 (W 0.0964152) | - | - | - | - | `*` one row has no measurement here |
| `eig/n512/b1` | 206.435 ± 0.917733 (W 0.648839) | - | - | - | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00953 ± 7.63763e-05 (W 0.000141691) | 0.014039 ± 0.00056009 (W 0.000451686) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00971 ± 8.41249e-05 (W 8.93325e-05) | 0.01409 ± 0.000202156 (W 0.000363084) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.029109 ± 0.000262742 (W 0.000578403) | 0.050048 ± 0.00643732 (W 0.00748725) | - | 🔵 colmat 1.72× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.028699 ± 0.000466083 (W 0.000758038) | 0.053009 ± 0.000894075 (W 0.0064475) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.054608 ± 0.000639713 (W 0.0013642) | 0.094727 ± 0.0115275 (W 0.014023) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.054408 ± 0.000396274 (W 0.00050312) | 0.111426 ± 0.0105587 (W 0.00326555) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.083057 ± 0.000628591 (W 0.00110652) | 0.167495 ± 0.0052662 (W 0.00534143) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.083117 ± 0.000713475 (W 0.000570509) | 0.172594 ± 0.00453676 (W 0.0122981) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.374948 ± 0.000746659 (W 0.00170082) | 0.805525 ± 0.0270767 (W 0.0228621) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.377358 ± 0.00233024 (W 0.00329894) | 0.754156 ± 0.0216524 (W 0.0248562) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.22092 ± 0.144884 (W 0.227961) | 2.73552 ± 0.0526793 (W 0.0891995) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.23246 ± 0.290576 (W 0.12284) | 2.76156 ± 0.0367411 (W 0.0631085) | - | 🔵 colmat 1.24× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.127106 ± 0.000701777 (W 0.00150664) | 0.201253 ± 0.00070316 (W 0.00852832) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.130236 ± 0.000459674 (W 0.00122102) | 0.200823 ± 0.00571682 (W 0.00823927) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 5.11416 ± 0.0576647 (W 0.16118) | 5.96967 ± 0.152669 (W 0.322242) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 5.08506 ± 0.114309 (W 0.178775) | 5.49779 ± 0.18278 (W 0.362366) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00831 ± 0 (W 3.38571e-05) | 0.0065 ± 2.5697e-05 (W 3.12122e-05) | 0.01071 ± 4.3589e-05 (W 7.31594e-05) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00976 ± 2.08167e-05 (W 0.000100976) | 0.00755 ± 0.000162891 (W 6.78469e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.030839 ± 0.00014 (W 0.000167839) | 0.02626 ± 6.40859e-05 (W 9.25051e-05) | 0.052578 ± 9.66282e-05 (W 0.000107603) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.70× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.034869 ± 6.65833e-05 (W 0.000176429) | 0.029329 ± 0.000130512 (W 7.98749e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.061498 ± 0.000142339 (W 0.000294765) | 0.071428 ± 0.000407799 (W 0.00945317) | 0.133466 ± 0.000260832 (W 0.000330424) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.95 of the difference) | 🔵 colmat 2.17× faster than `lapack-mkl` |  |
| `lu/n96/b1 [api-inclusive]` | 0.108577 ± 0.000581836 (W 0.00111722) | 0.080118 ± 0.00148736 (W 0.0128396) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.122876 ± 0.000484974 (W 0.000980671) | 0.178614 ± 0.0267139 (W 0.0220121) | 0.284271 ± 0.000751421 (W 0.00117458) | 🔵 colmat 1.45× faster than `faer` (marginal: spread 0.95 of the difference) | 🔵 colmat 2.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.229183 ± 0.00183567 (W 0.00173283) | 0.210163 ± 0.0162266 (W 0.0303912) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.466715 ± 0.0024561 (W 0.00347215) | 0.964409 ± 0.0361172 (W 0.0226356) | 0.520664 ± 0.00175515 (W 0.00499409) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.977909 ± 0.464194 (W 0.00596252) | 1.06239 ± 0.0328464 (W 0.0337371) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.79132 ± 0.00465402 (W 0.00566926) | 3.53701 ± 0.073545 (W 0.0840342) | 2.19663 ± 0.0321856 (W 0.050255) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `lu/n512/b1 [api-inclusive]` | 3.64827 ± 0.00895164 (W 0.0249263) | 4.33924 ± 0.402935 (W 0.0986391) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.337519 ± 0.000705431 (W 0.00272709) | 0.433777 ± 0.00375424 (W 0.0050529) | 0.606011 ± 0.00936208 (W 0.00232996) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` |  |
| `lu/1024x64/b1 [api-inclusive]` | 0.413207 ± 0.000602522 (W 0.00179639) | 0.517644 ± 0.00706579 (W 0.0050639) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 5.33047 ± 0.0631259 (W 0.071717) | 7.33109 ± 0.021102 (W 0.0265676) | 31.238 ± 0.0268559 (W 0.0554285) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 5.86× faster than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 7.05581 ± 0.143689 (W 0.0129494) | 9.20391 ± 0.0106575 (W 0.0365729) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.68026 ± 0.00912915 (W 0.0097131) | 3.34752 ± 0.101909 (W 0.175637) | 4.63331 ± 0.0299908 (W 0.0114309) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.04879 ± 0.0767599 (W 0.00416133) | 5.31857 ± 0.128785 (W 0.166456) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.091917 ± 0.153413 (W 0.000784328) | 0.134395 ± 0.0947299 (W 0.00747513) | 0.153815 ± 0.000315183 (W 0.00210601) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.166094 ± 0.000724459 (W 0.000871545) | 0.237092 ± 0.00647608 (W 0.00591588) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.010889 ± 0.000115976 (W 5.26327e-05) | 0.009319 ± 5.74485e-05 (W 2.56379e-05) | 0.01473 ± 7.3328e-05 (W 2.73185e-05) | 🔴 colmat 1.17× slower than `faer` | 🔵 colmat 1.35× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.011839 ± 0.000163464 (W 0.000113107) | 0.01047 ± 3.21455e-05 (W 5.54374e-05) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.071828 ± 0.000183394 (W 0.000367791) | 0.055898 ± 0.00016202 (W 0.000196556) | 0.098817 ± 0.000355012 (W 0.000730904) | 🔴 colmat 1.28× slower than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` |  |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.073448 ± 0.000263629 (W 0.00024389) | 0.058958 ± 7.26659e-05 (W 0.00011882) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.178865 ± 0.000274391 (W 0.00176309) | 0.174935 ± 0.00107784 (W 0.00168033) | 0.31203 ± 0.000436051 (W 0.00109828) | · | 🔵 colmat 1.74× faster than `lapack-mkl` |  |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.220733 ± 0.00200948 (W 0.00124661) | 0.173635 ± 0.000306345 (W 0.000876606) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.292931 ± 0.00230425 (W 0.00158025) | 0.513344 ± 0.00634825 (W 0.00264282) | 0.811374 ± 0.0034633 (W 0.00506926) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.367879 ± 0.00341461 (W 0.00185611) | 0.492814 ± 0.00266781 (W 0.00483692) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 1.07342 ± 0.00411145 (W 0.00417375) | 4.01726 ± 0.0329234 (W 0.00767163) | 6.63123 ± 0.0198377 (W 0.018848) | 🔵 colmat 3.74× faster than `faer` | 🔵 colmat 6.18× faster than `lapack-mkl` |  |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.43519 ± 0.0150984 (W 0.00532034) | 3.878 ± 0.0152434 (W 0.00989248) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 5.4719 ± 0.119476 (W 0.0990666) | 16.9301 ± 0.189691 (W 0.176842) | 49.6198 ± 0.03038 (W 0.0370157) | 🔵 colmat 3.09× faster than `faer` | 🔵 colmat 9.07× faster than `lapack-mkl` |  |
| `full_piv_lu/n512/b1 [api-inclusive]` | 6.79245 ± 0.0462002 (W 0.0142312) | 15.9239 ± 0.242576 (W 0.652088) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.466945 ± 0.000644696 (W 0.00224558) | 1.11866 ± 0.00142423 (W 0.00231488) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.519613 ± 0.00222344 (W 0.00221353) | 1.11841 ± 0.00302839 (W 0.00269791) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 9.9258 ± 0.0339237 (W 0.0279048) | 11.9522 ± 0.428944 (W 0.502744) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 12.0574 ± 0.0162371 (W 0.0404175) | 13.6764 ± 0.47065 (W 0.339822) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 8.06003 ± 0.23027 (W 0.0175934) | 32.5647 ± 0.223566 (W 0.968184) | - | 🔵 colmat 4.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 8.68263 ± 0.054499 (W 0.0159268) | 31.0989 ± 0.149522 (W 1.03087) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.403847 ± 0.00098857 (W 0.00169473) | 1.59711 ± 0.0271868 (W 0.00903049) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.419737 ± 0.00211986 (W 0.00209226) | 1.4997 ± 0.010102 (W 0.00643931) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00298 ± 6.02771e-05 (W 1.30384e-05) | 0.003 ± 5.7735e-06 (W 1.64317e-05) | 0.00464 ± 1.53948e-05 (W 0.000104414) | · | 🔵 colmat 1.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00377 ± 3.01164e-05 (W 4.66819e-05) | 0.00346 ± 1e-05 (W 2.89862e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.015569 ± 8.88819e-05 (W 6.54469e-05) | 0.0184 ± 0.000137769 (W 4.47917e-05) | 0.027539 ± 0.000212838 (W 0.000108937) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01884 ± 3.61985e-05 (W 6.24844e-05) | 0.020149 ± 2.64575e-05 (W 7.4298e-05) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.040279 ± 0.000169608 (W 0.000167144) | 0.047589 ± 0.000290466 (W 0.00187713) | 0.079468 ± 0.000388236 (W 0.000851236) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-mkl` |  |
| `cholesky/n96/b1 [api-inclusive]` | 0.045958 ± 0.000169638 (W 0.000159579) | 0.056508 ± 0.00280712 (W 0.00304336) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.068408 ± 0.000513939 (W 0.000256418) | 0.097937 ± 0.0015627 (W 0.00643494) | 0.263852 ± 0.00147543 (W 0.00101841) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 3.86× faster than `lapack-mkl` |  |
| `cholesky/n128/b1 [api-inclusive]` | 0.078938 ± 0.000229384 (W 0.000319365) | 0.103387 ± 0.00768561 (W 0.00532269) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.238562 ± 0.000579609 (W 0.00130354) | 0.409667 ± 0.00916226 (W 0.0146647) | 0.299491 ± 0.00662062 (W 0.012271) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 0.299581 ± 0.00117543 (W 0.00139773) | 0.482255 ± 0.0151429 (W 0.0144656) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.774206 ± 0.00655589 (W 0.001441) | 1.48587 ± 0.019582 (W 0.035573) | 0.802274 ± 0.096177 (W 0.0276622) | 🔵 colmat 1.92× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.19202 ± 0.00596736 (W 0.00279034) | 1.76009 ± 0.00163229 (W 0.0383611) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00094 ± 1e-05 (W 0.000120333) | 0.00083 ± 1e-05 (W 3.91152e-05) | 0.00064 ± 0 (W 1.22474e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.47× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00218 ± 5.7735e-06 (W 3.57771e-05) | 0.00202 ± 5.7735e-06 (W 1.92354e-05) | 0.00166 ± 0 (W 1.30384e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.31× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.0039 ± 2.3094e-05 (W 3.85513e-05) | 0.00363 ± 5.7735e-06 (W 2.24989e-05) | 0.00313 ± 5.7735e-06 (W 1.10091e-05) | 🔴 colmat 1.07× slower than `faer` | 🔴 colmat 1.25× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.005879 ± 3.9879e-05 (W 8.18914e-05) | 0.00558 ± 2.08167e-05 (W 2.43352e-05) | 0.00507 ± 1e-05 (W 2.07364e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.015699 ± 0.000332506 (W 0.00011471) | 0.01739 ± 0.000183222 (W 7.5923e-05) | 0.017649 ± 5.2915e-05 (W 4.50144e-05) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.045229 ± 0.00101173 (W 0.00108578) | 0.049039 ± 0.00125015 (W 0.000495117) | 0.066197 ± 0.000110546 (W 0.000277372) | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 1.46× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.009129 ± 0.000150444 (W 2.08399e-05) | 0.00704 ± 2.51661e-05 (W 3.66224e-05) | 0.0106 ± 1.73205e-05 (W 7.08117e-05) | 🔴 colmat 1.30× slower than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.0106 ± 1.52753e-05 (W 0.000102422) | 0.008329 ± 4.50592e-05 (W 0.000134701) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.031169 ± 0.000274651 (W 0.000120333) | 0.027729 ± 0.000138684 (W 0.00067744) | 0.051268 ± 0.000138132 (W 7.6565e-05) | 🔴 colmat 1.12× slower than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.035979 ± 2.51661e-05 (W 0.000127593) | 0.030939 ± 0.000232451 (W 6.8775e-05) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.062158 ± 0.000321921 (W 0.00024795) | 0.074898 ± 0.000361963 (W 0.000498055) | 0.129086 ± 6.65833e-05 (W 0.00143017) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `solve/n96/b1 [api-inclusive]` | 0.108346 ± 0.000520241 (W 0.0015122) | 0.081138 ± 0.00104976 (W 0.0121332) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.121396 ± 0.000363704 (W 0.00115832) | 0.179554 ± 0.00717436 (W 0.0146762) | 0.273261 ± 0.00103609 (W 0.00122326) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.224223 ± 0.00217385 (W 0.00168797) | 0.175985 ± 0.0226479 (W 0.0263634) | - | 🔴 colmat 1.27× slower than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.460735 ± 0.00248323 (W 0.00917581) | 0.790155 ± 0.0290003 (W 0.0403652) | 0.455995 ± 0.0513912 (W 0.00938493) | 🔵 colmat 1.71× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.95323 ± 0.00732007 (W 0.0523589) | 0.875862 ± 0.0329697 (W 0.024876) | - | 🔴 colmat 1.09× slower than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.57859 ± 0.0308084 (W 0.00349919) | 3.29794 ± 0.0431915 (W 0.565316) | 2.01077 ± 0.0741396 (W 0.0505051) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 3.34471 ± 0.027238 (W 0.00607186) | 3.89244 ± 0.193257 (W 0.0449284) | - | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.0102 ± 6.08276e-05 (W 2.46232e-05) | 0.058388 ± 0.00194701 (W 0.00129078) | 0.017019 ± 0.00012897 (W 5.56444e-05) | 🔵 colmat 5.72× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.052898 ± 0.000397593 (W 8.20134e-05) | 0.284511 ± 0.00113518 (W 0.00608183) | 0.101397 ± 0.00116466 (W 0.000977301) | 🔵 colmat 5.38× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.167675 ± 0.000546544 (W 0.000528646) | 0.575221 ± 0.00576756 (W 0.00798951) | 0.309881 ± 0.000517745 (W 0.00083265) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.285951 ± 0.00124797 (W 0.00346035) | 0.867423 ± 0.014322 (W 0.0111604) | 0.226023 ± 0.00697206 (W 0.00210148) | 🔵 colmat 3.03× faster than `faer` | 🔴 colmat 1.27× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n256/b1` | 0.911251 ± 0.00227464 (W 0.00326302) | 2.63509 ± 0.0502341 (W 0.0286339) | 0.742897 ± 0.0877611 (W 0.00836773) | 🔵 colmat 2.89× faster than `faer` | 🔴 colmat 1.23× slower than `lapack-mkl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 2.79306 ± 0.183276 (W 0.00929254) | 8.2477 ± 0.116406 (W 0.0889825) | 3.22555 ± 0.0266636 (W 0.0296693) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.612981 ± 0.00525666 (W 0.00335141) | 1.61712 ± 4.67789 (W 0.190826) | 0.423956 ± 0.0026379 (W 0.00748867) | · | 🔴 colmat 1.45× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/4096x256/b1` | 9.71718 ± 0.0315285 (W 0.562809) | 26.0291 ± 0.270705 (W 0.344584) | 8.55062 ± 0.207309 (W 0.364391) | 🔵 colmat 2.68× faster than `faer` | 🔴 colmat 1.14× slower than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.81145 ± 0.0603441 (W 0.0544605) | 8.54386 ± 0.124079 (W 0.274125) | 6.20759 ± 0.358181 (W 0.0484596) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.243332 ± 0.00120017 (W 0.00142732) | 0.555473 ± 0.00695371 (W 0.0151735) | 0.275482 ± 0.00135337 (W 0.00231555) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.02127 ± 0.000230088 (W 4.1427e-05) | 0.079047 ± 0.00134507 (W 0.00149541) | 0.034309 ± 0.000147986 (W 5.41295e-05) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.023409 ± 4.12351e-05 (W 5.67292e-05) | 0.081988 ± 0.000645655 (W 0.00186083) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.098397 ± 0.000452364 (W 0.000263031) | 0.353549 ± 0.00562096 (W 0.00554456) | 0.152395 ± 0.000830945 (W 0.000855821) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-mkl` |  |
| `qr/n64/b1 [api-inclusive]` | 0.121266 ± 0.00124456 (W 0.00132631) | 0.390868 ± 0.00619476 (W 0.00491785) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.242742 ± 0.00118462 (W 0.00118391) | 0.712328 ± 0.00902697 (W 0.0087507) | 0.447046 ± 0.00102942 (W 0.00297612) | 🔵 colmat 2.93× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.326759 ± 0.000996645 (W 0.00267499) | 0.827644 ± 0.00805009 (W 0.00804537) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.429286 ± 0.00309225 (W 0.00213796) | 1.1198 ± 0.00386059 (W 0.150462) | 0.384647 ± 0.00291271 (W 0.00572626) | 🔵 colmat 2.61× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-mkl` |  |
| `qr/n128/b1 [api-inclusive]` | 0.606971 ± 0.00208032 (W 0.00278359) | 1.29848 ± 0.0217687 (W 0.0112261) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 1.26973 ± 0.278215 (W 0.00543341) | 3.57684 ± 0.0141708 (W 0.0574472) | 1.28915 ± 0.00404 (W 0.00674266) | 🔵 colmat 2.82× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.0764 ± 0.00698973 (W 0.00858409) | 4.33526 ± 0.0521701 (W 0.0373302) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 4.17104 ± 0.0247703 (W 0.0135705) | 13.2285 ± 0.143815 (W 1.24565) | 6.91141 ± 0.0313935 (W 0.0323469) | 🔵 colmat 3.17× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |
| `qr/n512/b1 [api-inclusive]` | 7.11149 ± 0.0312282 (W 0.0287895) | 14.8647 ± 0.943866 (W 0.453905) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.759706 ± 0.00636453 (W 0.00361986) | 1.74588 ± 0.0119764 (W 0.0188474) | 0.990859 ± 0.0133263 (W 0.00879669) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-mkl` |  |
| `qr/1024x64/b1 [api-inclusive]` | 1.26227 ± 0.00867803 (W 0.00602992) | 2.25942 ± 0.159092 (W 0.0257648) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 14.7363 ± 0.351662 (W 0.976006) | 38.7276 ± 0.272594 (W 1.38027) | 20.98 ± 0.0850313 (W 0.579153) | 🔵 colmat 2.63× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `qr/4096x256/b1 [api-inclusive]` | 24.205 ± 0.150235 (W 1.13383) | 41.7954 ± 0.527952 (W 2.15316) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.04492 ± 0.0255059 (W 0.0123437) | 9.32161 ± 0.086351 (W 0.387578) | 7.31532 ± 0.0221008 (W 0.0900535) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-mkl` |  |
| `qr/256x4096/b1 [api-inclusive]` | 5.48608 ± 0.216671 (W 0.0292974) | 10.8924 ± 0.057355 (W 0.256719) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.270752 ± 0.000935537 (W 0.00161495) | 0.61583 ± 0.0126321 (W 0.0202076) | 0.32338 ± 0.00081431 (W 0.00227376) | 🔵 colmat 2.27× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-mkl` |  |
| `qr/64x1024/b1 [api-inclusive]` | 0.362929 ± 0.00863908 (W 0.00216877) | 0.741747 ± 0.0142799 (W 0.0299633) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.050248 ± 7.3146e-05 (W 4.3844e-05) | 0.105567 ± 0.000544426 (W 0.000116427) | 0.064058 ± 0.000531131 (W 0.000762411) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.050338 ± 8.05005e-05 (W 0.00012721) | 0.106366 ± 0.000255637 (W 0.000639628) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.216483 ± 8.32666e-05 (W 0.00108576) | 0.418927 ± 0.00132691 (W 0.00170722) | 0.30398 ± 0.00112149 (W 0.00153571) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.217603 ± 0.000354448 (W 0.00072859) | 0.413947 ± 0.000271355 (W 0.00122457) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.542243 ± 0.00231876 (W 0.00107653) | 1.00035 ± 0.00402744 (W 0.000348138) | 0.857513 ± 0.00314153 (W 0.000957046) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.543413 ± 0.00328315 (W 0.0022199) | 0.993799 ± 0.00511399 (W 0.0013595) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.993999 ± 0.00469701 (W 0.00257982) | 2.0198 ± 0.00617002 (W 0.00766526) | 1.69776 ± 0.0174009 (W 0.00665507) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 0.989289 ± 0.0037505 (W 0.00449443) | 2.02553 ± 0.00171038 (W 0.00888146) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 4.49658 ± 0.00566614 (W 0.01465) | 12.8724 ± 0.124092 (W 0.249685) | 7.76842 ± 0.0775037 (W 0.0113874) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `svd_values/n256/b1 [api-inclusive]` | 4.50083 ± 0.23061 (W 0.527562) | 12.8797 ± 0.0694204 (W 0.0316614) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 21.6109 ± 0.0973685 (W 0.160086) | 40.3353 ± 0.886476 (W 0.456091) | 32.8737 ± 0.0396294 (W 1.886) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-mkl` |  |
| `svd_values/n512/b1 [api-inclusive]` | 21.6117 ± 0.210225 (W 0.116192) | 39.7755 ± 0.506858 (W 1.5343) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 1.02517 ± 0.0112698 (W 0.00495621) | 2.06173 ± 0.0517484 (W 0.0296381) | 1.40239 ± 0.0133666 (W 0.00868196) | 🔵 colmat 2.01× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.04662 ± 0.00264859 (W 0.00492604) | 2.06498 ± 0.0284622 (W 0.0158778) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 18.1761 ± 0.0939399 (W 0.696015) | 41.1657 ± 0.213439 (W 1.67358) | 18.2106 ± 0.0731768 (W 0.902005) | 🔵 colmat 2.26× faster than `faer` | · |  |
| `svd_values/4096x256/b1 [api-inclusive]` | 18.1898 ± 0.0888014 (W 0.755874) | 40.9736 ± 0.297275 (W 1.94054) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 24.8054 ± 0.189303 (W 0.144043) | 47.3074 ± 2.85301 (W 1.84846) | 37.4434 ± 0.322886 (W 1.55414) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 24.9702 ± 0.102085 (W 0.751468) | 47.7768 ± 3.21337 (W 1.98738) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.04473 ± 0.00567914 (W 0.00331511) | 2.04298 ± 0.138667 (W 0.0264036) | 2.26813 ± 0.0366018 (W 0.0139595) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 2.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.04139 ± 0.00205831 (W 0.00225476) | 2.03939 ± 0.0192028 (W 0.0164494) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.124706 ± 0.000566598 (W 0.000382989) | 0.154425 ± 0.000609443 (W 0.000894432) | 0.191354 ± 0.00090945 (W 0.00161332) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.125556 ± 0.00115518 (W 0.000667817) | 0.153855 ± 0.00046774 (W 0.00108659) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.456906 ± 0.00399897 (W 0.00159253) | 0.799166 ± 0.00491676 (W 0.00392641) | 0.714218 ± 0.00145294 (W 0.00264705) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.455736 ± 0.000275136 (W 0.00209516) | 0.801514 ± 0.000693203 (W 0.00343078) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.94898 ± 0.0021936 (W 0.0022459) | 1.95115 ± 0.00944384 (W 0.00905932) | 1.75838 ± 0.00886903 (W 0.0111578) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 0.955201 ± 0.00125001 (W 0.00233596) | 1.96877 ± 0.0177009 (W 0.0186406) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.72415 ± 0.00275022 (W 0.00598593) | 2.98159 ± 0.00521817 (W 0.0476749) | 3.03306 ± 0.00426944 (W 0.010392) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` |  |
| `svd_thin/n128/b1 [api-inclusive]` | 1.72785 ± 0.00254168 (W 0.0042409) | 3.00426 ± 0.0148477 (W 0.0619746) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 6.65706 ± 0.216303 (W 0.0256468) | 16.5735 ± 0.0944222 (W 0.0729209) | 12.7039 ± 1.14267 (W 0.0945253) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 6.6805 ± 0.0171557 (W 0.0684805) | 16.8783 ± 0.214277 (W 0.511823) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 29.3417 ± 0.166471 (W 0.186955) | 54.7032 ± 0.659925 (W 0.936514) | 60.9571 ± 0.102984 (W 1.18553) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 29.5207 ± 0.168155 (W 0.60977) | 55.4295 ± 0.367164 (W 1.32555) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 1.43181 ± 0.00491832 (W 0.00807553) | 2.9137 ± 0.0344098 (W 0.0234869) | 2.98057 ± 0.0100019 (W 0.0190755) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 2.08× faster than `lapack-mkl` |  |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.45402 ± 0.0575807 (W 0.474121) | 2.92934 ± 0.0190573 (W 0.0672872) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 25.6938 ± 0.0244475 (W 0.214134) | 58.8236 ± 1.06485 (W 1.70903) | 41.2771 ± 0.073831 (W 1.47746) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` |  |
| `svd_thin/4096x256/b1 [api-inclusive]` | 25.8583 ± 0.0556433 (W 0.048793) | 61.0661 ± 1.00011 (W 1.72218) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 33.0429 ± 0.143181 (W 0.858404) | 66.1729 ± 0.934615 (W 1.51915) | 72.4176 ± 0.356187 (W 1.74459) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 33.2534 ± 0.112811 (W 0.5523) | 67.8722 ± 2.47624 (W 3.41794) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.44764 ± 0.00451502 (W 0.00693265) | 3.00387 ± 0.0657421 (W 0.0333849) | 4.36383 ± 0.0469233 (W 0.00885739) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` |  |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.46246 ± 0.00681573 (W 0.00704766) | 2.91347 ± 0.0912186 (W 0.0301561) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.055818 ± 0.00061441 (W 0.000449332) | 0.094277 ± 4.93288e-05 (W 0.000168018) | 0.109077 ± 0.000505817 (W 0.000989886) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.056529 ± 0.000161463 (W 0.0002675) | 0.094067 ± 0.000624526 (W 0.000267731) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.185854 ± 0.0929188 (W 0.0248879) | 0.409617 ± 0.00117364 (W 0.00216041) | 0.384648 ± 0.00518213 (W 0.00512898) | 🔵 colmat 2.20× faster than `faer` (marginal: spread 0.72 of the difference) | 🔵 colmat 2.07× faster than `lapack-mkl` (marginal: spread 0.81 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.186984 ± 0.000981478 (W 0.00151364) | 0.413677 ± 0.00307728 (W 0.00235012) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.360288 ± 0.000225027 (W 0.00203268) | 1.00844 ± 0.00496411 (W 0.0053062) | 0.907842 ± 0.106336 (W 0.110666) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n96/b1 [api-inclusive]` | 0.363818 ± 0.00125637 (W 0.00181766) | 1.01323 ± 0.00328092 (W 0.00754659) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.62355 ± 0.00311019 (W 0.00245604) | 1.9469 ± 0.0105503 (W 0.0115592) | 1.44747 ± 0.098865 (W 0.00935423) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n128/b1 [api-inclusive]` | 0.628451 ± 0.00257005 (W 0.00158224) | 1.96664 ± 0.0112227 (W 0.0108156) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 2.08057 ± 0.00829756 (W 0.00460511) | 7.46898 ± 0.0127143 (W 0.0392374) | 5.90246 ± 0.208732 (W 0.0809685) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 2.12133 ± 0.0106794 (W 0.00566009) | 7.55834 ± 0.168372 (W 0.0425976) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 8.22967 ± 0.0437526 (W 0.0758747) | 26.4609 ± 0.0211679 (W 0.807063) | 23.4601 ± 0.097077 (W 0.955712) | 🔵 colmat 3.22× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 8.43376 ± 0.0252079 (W 0.0894981) | 26.7367 ± 0.0517751 (W 0.794445) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>eig</code>: c64, f order</summary>

### eig, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n32/b1` | 0.421757 ± 0.000691795 (W 0.00178378) | - | 0.661189 ± 0.00128969 (W 0.00187568) | - | 🔵 colmat 1.57× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n64/b1` | 2.21825 ± 0.00289021 (W 0.00238821) | - | 3.63257 ± 0.0264743 (W 0.0105167) | - | 🔵 colmat 1.64× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n96/b1` | 6.06487 ± 0.0143098 (W 0.00459384) | - | 9.69646 ± 0.0160842 (W 0.00760815) | - | 🔵 colmat 1.60× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/32`, `eig/64`, `eig/96`.

### eig, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eig/n128/b1` | 11.1072 ± 0.199265 (W 0.204888) | - | 18.5 ± 0.00341756 (W 0.264319) | - | 🔵 colmat 1.67× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n256/b1` | 47.6111 ± 0.0699291 (W 0.0881061) | - | 72.1727 ± 0.524948 (W 1.43113) | - | 🔵 colmat 1.52× faster than `lapack-mkl` | `*` one row has no measurement here |
| `eig/n512/b1` | 200.744 ± 0.923052 (W 1.57771) | - | 440.87 ± 3.52252 (W 1.1278) | - | 🔵 colmat 2.20× faster than `lapack-mkl` | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eig/128`, `eig/256`, `eig/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c64, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00963 ± 4.50925e-05 (W 0.000108375) | 0.01429 ± 0.000568888 (W 0.000740069) | 0.015719 ± 0.000159478 (W 0.000226789) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.63× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.009579 ± 1.78979e-05 (W 0.000102827) | 0.014369 ± 9.02053e-05 (W 0.000524716) | 0.021309 ± 1e-05 (W 1.81989e-05) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 2.22× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.027059 ± 0.000136504 (W 0.000402218) | 0.052318 ± 0.00591701 (W 0.00592072) | 0.092537 ± 0.000678847 (W 0.00155432) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.027019 ± 9.86577e-05 (W 0.000383966) | 0.050898 ± 0.00100201 (W 0.00605817) | 0.044268 ± 0.000248818 (W 0.000468507) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.049688 ± 0.000491729 (W 0.00028636) | 0.086667 ± 0.0119798 (W 0.0131907) | 0.221763 ± 0.0013191 (W 0.00171357) | 🔵 colmat 1.74× faster than `faer` (marginal: spread 0.61 of the difference) | 🔵 colmat 4.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.050288 ± 0.000287286 (W 0.000398234) | 0.086138 ± 0.0115348 (W 0.0118826) | 0.112946 ± 0.00100729 (W 0.00152221) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.079088 ± 0.00125056 (W 0.00135284) | 0.171304 ± 0.00380181 (W 0.00833732) | 0.483555 ± 0.000297714 (W 0.00676523) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 6.11× faster than `lapack-mkl` |  |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.080047 ± 0.000679623 (W 0.00128586) | 0.169795 ± 0.00487452 (W 0.00389279) | 0.155966 ± 0.000619992 (W 0.00226216) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.373078 ± 0.00148473 (W 0.00307295) | 0.735667 ± 0.00445491 (W 0.0354168) | 2.26383 ± 0.02437 (W 0.00574887) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 6.07× faster than `lapack-mkl` |  |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.371338 ± 0.00151678 (W 0.00183226) | 0.729487 ± 0.0205894 (W 0.0438113) | 0.579371 ± 0.00616566 (W 0.00518341) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.22619 ± 0.116368 (W 0.126678) | 2.74871 ± 0.0441456 (W 0.0650976) | 10.7011 ± 0.0877014 (W 0.136282) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 4.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.21199 ± 0.0083901 (W 0.0504557) | 2.786 ± 0.0742189 (W 0.0937315) | 3.68054 ± 0.0576145 (W 0.0204368) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-mkl` |  |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.129456 ± 0.00272363 (W 0.00147874) | 0.233173 ± 0.00417978 (W 0.017447) | 0.380708 ± 0.00388666 (W 0.00552388) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.94× faster than `lapack-mkl` |  |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.139776 ± 0.256457 (W 0.380807) | 0.228433 ± 0.0131978 (W 0.00919656) | 0.591881 ± 1.96547 (W 0.00578296) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 4.55701 ± 0.048012 (W 0.0836739) | 5.94344 ± 0.139435 (W 0.345688) | 11.9835 ± 0.461737 (W 0.14442) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 4.53433 ± 0.0115207 (W 0.0251522) | 5.9265 ± 0.17726 (W 0.238038) | 11.9078 ± 0.0922727 (W 0.0230943) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00424 ± 2.64575e-05 (W 4.6219e-05) | 0.00509 ± 1.73205e-05 (W 3.20936e-05) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.0057 ± 9.70069e-05 (W 7.77316e-05) | 0.00484 ± 4.50925e-05 (W 5.59464e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01327 ± 0.000109302 (W 5.47841e-05) | 0.026749 ± 0.000653782 (W 0.00104242) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01745 ± 0.000111879 (W 0.000141726) | 0.02044 ± 0.00152491 (W 0.00248644) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.036059 ± 0.000489524 (W 0.000383856) | 0.072408 ± 0.00422045 (W 0.00561347) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.036679 ± 0.000289759 (W 0.000170186) | 0.055938 ± 0.00453196 (W 0.00475847) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.058089 ± 0.00201881 (W 0.00197337) | 0.151205 ± 0.00303067 (W 0.00741701) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.060708 ± 0.000398372 (W 0.000309386) | 0.117036 ± 0.00892696 (W 0.00809538) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.173155 ± 0.000151218 (W 0.00159236) | 1.14591 ± 0.00538124 (W 0.0203706) | - | 🔵 colmat 6.62× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1 [api-inclusive]` | 0.306121 ± 0.000458258 (W 0.00257967) | 0.534663 ± 0.0312942 (W 0.028613) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 0.670678 ± 0.0170667 (W 0.00303022) | 5.7219 ± 0.0182124 (W 0.105813) | - | 🔵 colmat 8.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 1.3179 ± 0.0113505 (W 0.00499856) | 2.83064 ± 0.221843 (W 0.145372) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.169045 ± 0.000980641 (W 0.00093636) | 0.62776 ± 0.0087914 (W 0.013374) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.161665 ± 0.000950018 (W 0.00104946) | 0.258362 ± 0.0124822 (W 0.00900972) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.99008 ± 0.0058162 (W 0.0184023) | 16.8376 ± 0.161046 (W 0.0645787) | - | 🔵 colmat 8.46× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 2.90679 ± 0.0162316 (W 0.0665395) | 5.34661 ± 0.000640453 (W 0.331931) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.692948 ± 0.00867872 (W 0.0122537) | 8.51398 ± 0.200903 (W 0.117058) | - | 🔵 colmat 12.29× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 2.79575 ± 0.0703865 (W 0.0411088) | 8.67921 ± 1.34823 (W 0.210257) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.055428 ± 0.00115626 (W 0.00136893) | 0.441367 ± 0.00506625 (W 0.0194775) | - | 🔵 colmat 7.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/64x1024/b1 [api-inclusive]` | 0.119157 ± 0.000848562 (W 0.00122428) | 0.239632 ± 0.00816909 (W 0.00712472) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00705 ± 0.000340059 (W 2.64991e-05) | 0.00548 ± 0.000101489 (W 5.93902e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.0087 ± 0.000163851 (W 9.72589e-05) | 0.00675 ± 5.85947e-05 (W 4.60456e-05) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.025729 ± 0.000154662 (W 4.32805e-05) | 0.02343 ± 0.000295731 (W 4.33036e-05) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.030429 ± 0.000191398 (W 8.27176e-05) | 0.026239 ± 0.000500899 (W 0.000174818) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.064778 ± 0.000840972 (W 0.000105594) | 0.056708 ± 0.000590949 (W 6.42651e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.072018 ± 0.000730041 (W 0.00035213) | 0.061748 ± 0.000936607 (W 0.000424405) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.143835 ± 0.00123881 (W 0.000313443) | 0.134226 ± 0.000517816 (W 0.00100381) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.162055 ± 0.0003995 (W 0.000646635) | 0.134275 ± 0.000903912 (W 0.00120393) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.585342 ± 0.00321635 (W 0.00241358) | 0.898152 ± 0.0137132 (W 0.0110049) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.706868 ± 0.000513264 (W 0.00303035) | 0.841893 ± 0.00511504 (W 0.00476334) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.98435 ± 0.00596678 (W 0.00651658) | 7.70945 ± 0.0161806 (W 0.122904) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.53744 ± 0.00747051 (W 0.00759574) | 7.30466 ± 0.157204 (W 0.168808) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.302351 ± 0.00188193 (W 0.00577393) | 0.589292 ± 0.00870156 (W 0.00540382) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.29242 ± 0.00128969 (W 0.00651839) | 0.33887 ± 0.00296354 (W 0.00405984) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 5.18803 ± 0.0291962 (W 0.089933) | 18.3658 ± 0.277195 (W 0.154607) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 6.30698 ± 0.594288 (W 0.0743364) | 8.47359 ± 0.0549109 (W 0.183464) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.24669 ± 0.0466807 (W 0.52804) | 6.31484 ± 0.163532 (W 1.35716) | - | 🔵 colmat 1.49× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.65279 ± 0.0476419 (W 0.0711983) | 16.7288 ± 0.340379 (W 0.0896185) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.190044 ± 0.00059 (W 0.00141066) | 0.30483 ± 0.000529434 (W 0.00142389) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.380448 ± 0.0361502 (W 0.00217786) | 0.697208 ± 0.00914722 (W 0.00165654) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.0022 ± 5.7735e-06 (W 1.52381e-05) | 0.00266 ± 2.3094e-05 (W 2.34521e-05) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.0018 ± 4.3589e-05 (W 0.000145602) | 0.00172 ± 5.7735e-06 (W 3e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00793 ± 0.000724015 (W 2.91599e-05) | 0.01917 ± 0.000112962 (W 0.000144946) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00678 ± 9.50438e-06 (W 5.36954e-05) | 0.00672 ± 5.19615e-06 (W 2.7335e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01702 ± 5.31068e-05 (W 0.000102388) | 0.037669 ± 0.00068792 (W 0.00150248) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.013479 ± 4.04145e-05 (W 0.000127794) | 0.024039 ± 0.00169447 (W 0.00212641) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.029169 ± 0.00103968 (W 0.000147377) | 0.073277 ± 0.00143759 (W 0.00377151) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.024949 ± 0.000870077 (W 0.000163998) | 0.047478 ± 0.00127755 (W 0.00291122) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.091847 ± 0.00074628 (W 0.000784812) | 0.30573 ± 0.03432 (W 0.0336487) | - | 🔵 colmat 3.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.106887 ± 0.00267129 (W 0.00231063) | 0.249262 ± 0.00480583 (W 0.0104129) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 0.366248 ± 0.00110238 (W 0.00285893) | 1.34377 ± 0.0171401 (W 0.0470905) | - | 🔵 colmat 3.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.416537 ± 0.00293239 (W 0.00217988) | 1.32554 ± 0.0379769 (W 0.094249) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00053 ± 5.7735e-06 (W 3.64692e-05) | 0.00046 ± 1.1547e-05 (W 1.41421e-05) | 0.00031 ± 0 (W 1.34164e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.71× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00109 ± 0.000285832 (W 0.000113666) | 0.00098 ± 1e-05 (W 1.34164e-05) | 0.0006 ± 5.7735e-06 (W 1.52381e-05) | · | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.001829 ± 1.70392e-05 (W 2.96007e-05) | 0.00167 ± 1.73205e-05 (W 1.30384e-05) | 0.00093 ± 5.7735e-06 (W 1.51658e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.97× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00244 ± 3.78594e-05 (W 9.04942e-05) | 0.00225 ± 1.09697e-05 (W 1.61617e-05) | 0.00132 ± 1e-05 (W 1.51658e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.85× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00607 ± 2.70247e-05 (W 0.000148665) | 0.00561 ± 7.63763e-05 (W 7.52874e-05) | 0.003379 ± 1.70392e-05 (W 1.33116e-05) | 🔴 colmat 1.08× slower than `faer` | 🔴 colmat 1.80× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.015719 ± 8.10987e-05 (W 0.000155487) | 0.01741 ± 0.000119459 (W 0.000444491) | 0.0104 ± 0.000117772 (W 6.17843e-05) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.51× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00484 ± 2.08167e-05 (W 4.14729e-05) | 0.00557 ± 5.19615e-06 (W 3.90666e-05) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.006849 ± 2.0664e-05 (W 0.000101947) | 0.00557 ± 2.08167e-05 (W 5.96674e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.01283 ± 6.51178e-05 (W 5.10323e-05) | 0.027649 ± 0.00053929 (W 0.000998359) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01862 ± 0.00012554 (W 0.000102388) | 0.020489 ± 0.00228238 (W 0.00202613) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.029159 ± 0.000571868 (W 0.000793618) | 0.069968 ± 0.000845715 (W 0.00320099) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.038219 ± 0.000155027 (W 0.000151437) | 0.053649 ± 0.00458851 (W 0.00351759) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.045829 ± 0.000710023 (W 0.00101099) | 0.135926 ± 0.000758129 (W 0.00332427) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.063218 ± 0.00011537 (W 0.000257055) | 0.108286 ± 0.00337166 (W 0.0106044) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.180144 ± 0.00111273 (W 0.00243294) | 0.839943 ± 0.00606034 (W 0.022306) | - | 🔵 colmat 4.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.230143 ± 0.000260832 (W 0.00270594) | 0.513613 ± 0.0156493 (W 0.0191068) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 0.605221 ± 0.00236911 (W 0.00331545) | 4.72086 ± 0.0231655 (W 0.0835176) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1 [api-inclusive]` | 0.918221 ± 0.00495853 (W 0.00313117) | 3.12674 ± 0.369726 (W 0.0917487) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.01278 ± 0.000106927 (W 0.000133264) | 0.050629 ± 0.000887938 (W 0.00159182) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.032829 ± 0.000232594 (W 0.000512523) | 0.288611 ± 0.00322156 (W 0.00539303) | - | 🔵 colmat 8.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n96/b1` | 0.064058 ± 0.000346987 (W 0.000859727) | 0.593901 ± 0.0121992 (W 0.00475013) | - | 🔵 colmat 9.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.105706 ± 0.00248223 (W 0.000761011) | 0.947581 ± 0.0023803 (W 0.00784244) | - | 🔵 colmat 8.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.399437 ± 0.00046599 (W 0.00200453) | 2.99159 ± 0.0796373 (W 0.0482421) | - | 🔵 colmat 7.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 1.1629 ± 0.00327276 (W 0.00426887) | 11.5516 ± 0.68974 (W 0.0944966) | - | 🔵 colmat 9.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.341809 ± 0.00105651 (W 0.00238421) | 2.33974 ± 0.0463038 (W 0.134139) | - | 🔵 colmat 6.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/4096x256/b1` | 3.48815 ± 0.0149379 (W 0.0191238) | 40.381 ± 0.372448 (W 0.928194) | - | 🔵 colmat 11.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.80342 ± 0.0215088 (W 0.0141553) | 6.01544 ± 0.640539 (W 0.107258) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.364688 ± 0.00350494 (W 0.00296247) | 0.656519 ± 0.00516243 (W 0.00653603) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.01956 ± 0.000132917 (W 9.2056e-05) | 0.058858 ± 0.00107342 (W 0.00106579) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.014099 ± 0.00036472 (W 0.000240309) | 0.056598 ± 0.00113896 (W 0.000962108) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.057638 ± 0.000211975 (W 0.000905018) | 0.32829 ± 0.00239149 (W 0.00846072) | - | 🔵 colmat 5.70× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.047909 ± 0.000202609 (W 0.000145583) | 0.3032 ± 0.0123401 (W 0.00631453) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.115147 ± 0.00029621 (W 0.00078025) | 0.715727 ± 0.00983935 (W 0.0156784) | - | 🔵 colmat 6.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.102556 ± 0.000450589 (W 0.000435291) | 0.62242 ± 0.0168493 (W 0.00895672) | - | 🔵 colmat 6.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.195803 ± 0.00139504 (W 0.000992331) | 1.24455 ± 0.013164 (W 0.0171174) | - | 🔵 colmat 6.36× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.191464 ± 0.00138553 (W 0.00147783) | 1.12525 ± 0.0129498 (W 0.0118728) | - | 🔵 colmat 5.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.565102 ± 0.0018446 (W 0.00329767) | 3.45091 ± 0.0225287 (W 0.0380878) | - | 🔵 colmat 6.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.740206 ± 0.000774661 (W 0.00391105) | 2.72919 ± 0.0653779 (W 0.0464777) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1` | 1.75793 ± 0.00882665 (W 0.0082053) | 13.3652 ± 0.285252 (W 0.136677) | - | 🔵 colmat 7.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 2.51316 ± 0.091649 (W 0.00505874) | 9.00874 ± 0.116594 (W 0.836215) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.64179 ± 0.014818 (W 0.0178446) | 2.48715 ± 0.0477023 (W 0.097118) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/1024x64/b1 [api-inclusive]` | 0.489925 ± 0.00329087 (W 0.00182932) | 1.32214 ± 0.155809 (W 0.23581) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 6.9046 ± 0.116445 (W 0.0736015) | 43.705 ± 0.498376 (W 1.86221) | - | 🔵 colmat 6.33× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 7.08776 ± 0.04626 (W 0.0135007) | 18.6499 ± 0.370824 (W 0.203146) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.88509 ± 0.0615962 (W 0.00879684) | 6.31015 ± 0.746885 (W 0.124695) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 3.53677 ± 0.023846 (W 0.189882) | 10.4631 ± 1.08488 (W 0.39086) | - | 🔵 colmat 2.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.377898 ± 0.00402496 (W 0.00346573) | 0.709898 ± 0.00773606 (W 0.0061451) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.241852 ± 0.00518105 (W 0.00497167) | 0.583481 ± 0.00733228 (W 0.0899664) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.032609 ± 0.000318957 (W 6.72309e-05) | 0.073288 ± 0.00047085 (W 0.000202968) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.032649 ± 0.00015885 (W 0.000166132) | 0.072807 ± 0.000361963 (W 0.000204688) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.115386 ± 0.000457952 (W 0.000361262) | 0.264552 ± 0.00149072 (W 0.0011008) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.116136 ± 0.000739211 (W 0.000317492) | 0.265411 ± 0.00171056 (W 0.001061) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.259902 ± 0.00114988 (W 0.000981442) | 0.587681 ± 0.000593745 (W 0.000898248) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.260501 ± 0.00188632 (W 0.00111069) | 0.583722 ± 0.000583787 (W 0.00107516) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.479325 ± 0.00292035 (W 0.00154664) | 0.95669 ± 0.00258083 (W 0.00374352) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.480754 ± 0.00361237 (W 0.000816872) | 0.96066 ± 0.00139687 (W 0.0040759) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.07671 ± 0.00514677 (W 0.00815521) | 4.89613 ± 0.00538484 (W 0.0119391) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.07615 ± 0.00513209 (W 0.00720218) | 4.98609 ± 0.0523813 (W 0.010814) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 9.07479 ± 0.0552702 (W 0.00786731) | 22.091 ± 0.137666 (W 0.726135) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 9.11021 ± 0.0153732 (W 0.0110098) | 21.9422 ± 0.239975 (W 0.696907) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.472966 ± 0.00273174 (W 0.00160553) | 1.43203 ± 0.00544327 (W 0.0946163) | - | 🔵 colmat 3.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.472925 ± 0.00160337 (W 0.00193655) | 1.42589 ± 0.00214596 (W 0.00842264) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1` | 8.37534 ± 0.0256886 (W 0.00956152) | 20.4994 ± 0.353644 (W 0.366044) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 8.39428 ± 0.105798 (W 0.015587) | 20.8543 ± 0.50186 (W 1.00429) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 6.52081 ± 0.138076 (W 0.00839039) | 18.3162 ± 0.0820088 (W 0.106283) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 6.5392 ± 0.0391255 (W 0.00585572) | 18.5626 ± 0.333656 (W 1.56252) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.439786 ± 0.000771751 (W 0.00143742) | 1.40493 ± 0.0279225 (W 0.0116733) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.442607 ± 0.00108995 (W 0.00132638) | 1.43399 ± 0.0712093 (W 0.015343) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.085017 ± 0.00234926 (W 0.000322719) | 0.091687 ± 0.00112167 (W 0.000158282) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1 [api-inclusive]` | 0.084487 ± 0.00284021 (W 0.000278638) | 0.091617 ± 0.00813629 (W 0.0016327) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.254232 ± 0.000665006 (W 0.00176003) | 0.398477 ± 0.00305669 (W 0.00214935) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.269761 ± 0.00197305 (W 0.00240049) | 0.395378 ± 0.00462991 (W 0.00237542) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.485335 ± 0.000619363 (W 0.001901) | 1.18751 ± 0.00478649 (W 0.00596231) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.487785 ± 0.000965971 (W 0.00155804) | 1.19235 ± 0.00932398 (W 0.00905573) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.827474 ± 0.00452544 (W 0.00401421) | 1.71687 ± 0.0296792 (W 0.0328561) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 0.831513 ± 0.00157134 (W 0.00240439) | 1.71498 ± 0.0213677 (W 0.0192699) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.9061 ± 0.0112352 (W 0.0053003) | 7.24903 ± 0.179384 (W 0.464883) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.91325 ± 0.0669969 (W 0.0101127) | 7.088 ± 0.028871 (W 0.0213448) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 11.4404 ± 0.284995 (W 0.0952248) | 28.2748 ± 0.19336 (W 0.274182) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.7545 ± 0.1154 (W 0.0402523) | 28.9091 ± 0.236416 (W 1.21124) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.662999 ± 0.00112903 (W 0.00279194) | 1.68535 ± 0.107765 (W 0.0138579) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.668789 ± 0.00222109 (W 0.0023401) | 1.69734 ± 0.0211648 (W 0.0280677) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 9.96629 ± 0.484085 (W 0.286016) | 25.7121 ± 0.0439666 (W 1.23143) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 9.55581 ± 0.0346168 (W 0.0319882) | 26.1548 ± 0.956687 (W 1.38274) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 7.57637 ± 0.0490633 (W 0.0112601) | 23.7933 ± 0.336197 (W 1.60166) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 7.72051 ± 0.0409407 (W 0.0169894) | 23.9773 ± 0.200839 (W 0.141746) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.637279 ± 0.00127435 (W 0.00242527) | 1.66649 ± 0.0378459 (W 0.0131244) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.646989 ± 0.00271606 (W 0.00359882) | 1.67209 ± 0.0415392 (W 0.0119923) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039488 ± 0.000221962 (W 0.000229382) | 0.058478 ± 0.000201329 (W 9.12979e-05) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.039718 ± 0.000460239 (W 0.00029956) | 0.058528 ± 9.81495e-05 (W 0.000175585) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.118287 ± 0.00133315 (W 0.000812129) | 0.233193 ± 0.00114663 (W 0.0045048) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.118606 ± 0.000358515 (W 0.000492382) | 0.239173 ± 0.00223024 (W 0.00183873) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.236893 ± 0.00107671 (W 0.00123209) | 0.600281 ± 0.00455521 (W 0.00934099) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.238702 ± 0.00105223 (W 0.00156963) | 0.595391 ± 0.00355635 (W 0.00728277) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.363598 ± 0.00272298 (W 0.0021764) | 1.17923 ± 0.00435126 (W 0.00788322) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.366518 ± 0.00129393 (W 0.00252099) | 1.1872 ± 0.00718527 (W 0.0119383) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.15488 ± 0.0407684 (W 0.00381683) | 3.45597 ± 0.174183 (W 0.103452) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 1.15086 ± 0.00817461 (W 0.00259393) | 3.3588 ± 0.0781091 (W 0.0839992) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 4.02843 ± 0.00724286 (W 0.00656776) | 12.6265 ± 0.110006 (W 0.151224) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 4.11123 ± 0.00467152 (W 0.00469345) | 12.7795 ± 0.0301984 (W 0.31864) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00437 ± 9.29157e-05 (W 0.000124097) | 0.0045 ± 0.000136504 (W 0.000330919) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00447 ± 0.000126623 (W 6.90652e-05) | 0.00437 ± 0.000187172 (W 0.000221466) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.01086 ± 0.000194679 (W 0.000375406) | 0.036979 ± 0.00193288 (W 0.00307778) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.010429 ± 0.000407885 (W 0.000309771) | 0.039189 ± 0.00270991 (W 0.0028962) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.028949 ± 0.000623915 (W 0.00102011) | 0.051739 ± 0.00215707 (W 0.00435899) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.027129 ± 0.000388887 (W 0.000736118) | 0.051348 ± 0.00159745 (W 0.00293879) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.039609 ± 0.000179862 (W 0.000988447) | 0.081707 ± 0.00195924 (W 0.00628323) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.039038 ± 0.000496196 (W 0.000947078) | 0.082257 ± 0.00266166 (W 0.00552596) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.091417 ± 0.000395011 (W 0.000834668) | 0.385338 ± 0.00516621 (W 0.0221783) | - | 🔵 colmat 4.22× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.091088 ± 0.000346021 (W 0.00125994) | 0.374158 ± 0.00793726 (W 0.012524) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.358698 ± 0.00575517 (W 0.00290486) | 1.31229 ± 0.0315981 (W 0.151317) | - | 🔵 colmat 3.66× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.361808 ± 0.00452672 (W 0.00375706) | 1.23831 ± 0.0300137 (W 0.0998909) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.100317 ± 0.0022671 (W 0.0036807) | 0.090617 ± 0.000133493 (W 0.00333252) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.099396 ± 0.00477788 (W 0.00445161) | 0.090307 ± 0.00159132 (W 0.00291446) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.07251 ± 0.036934 (W 0.199862) | 3.35544 ± 0.422571 (W 0.541251) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.07965 ± 0.00625846 (W 0.201497) | 3.75211 ± 0.485101 (W 0.335448) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: f32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00332 ± 5.2915e-05 (W 3.80789e-05) | 0.00365 ± 1.73205e-05 (W 1.51658e-05) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00426 ± 3.51188e-05 (W 8.42568e-05) | 0.00444 ± 0.000112694 (W 5.80534e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.01155 ± 2.95014e-05 (W 9.18929e-05) | 0.01747 ± 0.000210666 (W 0.00104486) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1 [api-inclusive]` | 0.01315 ± 8.32666e-05 (W 0.000133863) | 0.01935 ± 0.000353493 (W 0.00284453) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n96/b1` | 0.024079 ± 0.000301016 (W 0.00018703) | 0.053098 ± 0.00138264 (W 0.0041223) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.026869 ± 8.60252e-05 (W 0.000181599) | 0.056728 ± 0.00384736 (W 0.00455484) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.040269 ± 0.000185599 (W 0.000285551) | 0.097797 ± 0.00270021 (W 0.00676255) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.045129 ± 0.000241165 (W 0.000448119) | 0.098536 ± 0.00209579 (W 0.00891955) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n256/b1` | 0.138706 ± 0.00093 (W 0.000539616) | 0.454475 ± 0.0144335 (W 0.018168) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.250512 ± 0.000515493 (W 0.00163381) | 0.492064 ± 0.00379573 (W 0.0182109) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 0.560833 ± 0.00214135 (W 0.0171658) | 2.08881 ± 0.0238388 (W 0.0598) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 1.03709 ± 0.00356227 (W 0.00305274) | 2.19406 ± 0.037937 (W 0.0674679) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.087017 ± 0.000300721 (W 0.000693311) | 0.207383 ± 0.0049649 (W 0.00770856) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.096177 ± 0.000344287 (W 0.000879727) | 0.239493 ± 0.00864676 (W 0.00360589) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 1.38917 ± 0.00677874 (W 0.00354394) | 2.99878 ± 0.0214654 (W 0.0434248) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 1.92164 ± 0.00435745 (W 0.00552781) | 3.51457 ± 0.0190249 (W 0.0217402) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.401147 ± 0.000995374 (W 0.00260518) | 1.2784 ± 0.0428041 (W 0.0450085) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 0.63123 ± 0.00580237 (W 0.00472075) | 1.96504 ± 0.068878 (W 0.0466721) | - | 🔵 colmat 3.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.042138 ± 0.000321357 (W 0.00126456) | 0.090697 ± 0.00264966 (W 0.00631028) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.053098 ± 6.20511e-05 (W 0.000463865) | 0.110927 ± 0.00269357 (W 0.00408451) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00657 ± 0.000156558 (W 4.44545e-05) | 0.00558 ± 9.71253e-05 (W 3.88742e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.00739 ± 7.37111e-05 (W 3.75127e-05) | 0.006479 ± 0.000111312 (W 6.37903e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.024789 ± 0.00034356 (W 5.60821e-05) | 0.023389 ± 0.000292973 (W 6.1662e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.025839 ± 0.00043137 (W 8.02758e-05) | 0.025489 ± 0.000303793 (W 0.000190248) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.059748 ± 0.000834857 (W 0.000288959) | 0.057268 ± 0.000690724 (W 6.46784e-05) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.061378 ± 0.000572626 (W 0.000273551) | 0.060558 ± 0.000139715 (W 0.00127549) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.145026 ± 0.0224647 (W 0.00072827) | 0.131546 ± 0.000315273 (W 0.000472039) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.143495 ± 0.000737693 (W 0.00043101) | 0.129256 ± 0.000937922 (W 0.00111155) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.569202 ± 0.00117194 (W 0.00217391) | 0.837384 ± 0.00430475 (W 0.00331306) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.63765 ± 0.00222037 (W 0.00316947) | 0.774836 ± 0.00456193 (W 0.00354663) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 1.95043 ± 0.0224765 (W 0.00417797) | 6.74502 ± 0.0352586 (W 0.129876) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 2.26731 ± 0.0112927 (W 0.00643633) | 6.41416 ± 0.0465465 (W 0.149948) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.219003 ± 0.000535572 (W 0.00432597) | 0.31838 ± 0.00212113 (W 0.00202032) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.223603 ± 0.00963844 (W 0.00252072) | 0.30141 ± 0.0077192 (W 0.00112076) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 4.70952 ± 0.0917647 (W 0.0649062) | 6.33381 ± 0.205665 (W 0.642937) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 5.22841 ± 0.0402929 (W 0.0905079) | 6.51501 ± 0.141931 (W 0.013964) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 3.45029 ± 0.00948705 (W 0.00949522) | 11.4688 ± 0.059378 (W 0.123276) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 3.6343 ± 0.0140796 (W 0.0115035) | 11.5297 ± 0.143849 (W 0.0679649) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.31309 ± 0.00104002 (W 0.00263662) | 0.563482 ± 0.0113213 (W 0.00525595) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.30851 ± 0.00259485 (W 0.000758284) | 0.553023 ± 0.00919899 (W 0.00576591) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00133 ± 0.000132791 (W 1.34164e-05) | 0.00129 ± 5.7735e-06 (W 2.23607e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00176 ± 1e-05 (W 0.000141774) | 0.00166 ± 5.80259e-05 (W 2.44786e-05) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.00571 ± 4.16333e-05 (W 1.10544e-05) | 0.00564 ± 0.000742047 (W 1.80056e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.00675 ± 2.64575e-05 (W 7.06909e-05) | 0.00655 ± 3e-05 (W 3.79895e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.01103 ± 2.88675e-05 (W 3.50599e-05) | 0.021099 ± 0.000920875 (W 0.00171853) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1 [api-inclusive]` | 0.01329 ± 7.55447e-05 (W 6.48251e-05) | 0.02378 ± 0.00154486 (W 0.00142646) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.020459 ± 0.000904644 (W 0.000144956) | 0.038279 ± 0.000906381 (W 0.00249133) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.02448 ± 0.00118803 (W 9.98814e-05) | 0.046889 ± 0.00182717 (W 0.00311266) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.067418 ± 0.00221347 (W 0.000791562) | 0.205853 ± 0.00372554 (W 0.0128658) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.083028 ± 0.000326129 (W 0.000460729) | 0.227173 ± 0.00656803 (W 0.0224959) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.226013 ± 0.000700381 (W 0.00248674) | 0.906881 ± 0.0100822 (W 0.0191358) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1 [api-inclusive]` | 0.311481 ± 0.00422817 (W 0.00230625) | 1.02705 ± 0.0330649 (W 0.03193) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00056 ± 5.7735e-06 (W 4.02492e-05) | 0.00052 ± 5.7735e-06 (W 5.12835e-05) | 0.0003 ± 5.7735e-06 (W 0.00011811) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00124 ± 5.7735e-06 (W 2.77489e-05) | 0.00113 ± 1.73205e-05 (W 1.69765e-05) | 0.00057 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 2.18× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00205 ± 5.7735e-06 (W 3.23759e-05) | 0.00188 ± 1.52753e-05 (W 4.54973e-05) | 0.00087 ± 1.1547e-05 (W 2.60768e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.36× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00285 ± 2.88675e-05 (W 7.4162e-05) | 0.002619 ± 1.00167e-05 (W 1.79221e-05) | 0.00124 ± 1.52753e-05 (W 2.04255e-05) | 🔴 colmat 1.09× slower than `faer` | 🔴 colmat 2.30× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.00686 ± 5.45008e-05 (W 0.000145046) | 0.00652 ± 6.08276e-05 (W 5.0012e-05) | 0.0032 ± 5.7735e-06 (W 1.09545e-05) | 🔴 colmat 1.05× slower than `faer` | 🔴 colmat 2.14× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.01879 ± 0.000205468 (W 0.000187305) | 0.022659 ± 0.000524567 (W 0.000532544) | 0.01005 ± 0.000124231 (W 5.59035e-05) | 🔵 colmat 1.21× faster than `faer` | 🔴 colmat 1.87× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>solve</code>: f32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.004169 ± 1.53948e-05 (W 3.30787e-05) | 0.004159 ± 2.28108e-05 (W 2.82843e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00533 ± 1.0504e-05 (W 8.34865e-05) | 0.00494 ± 5.2915e-05 (W 2.51436e-05) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.0126 ± 8.63153e-05 (W 5.27286e-05) | 0.017659 ± 0.00218003 (W 0.00177812) | - | 🔵 colmat 1.40× faster than `faer` (marginal: spread 0.80 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1 [api-inclusive]` | 0.01392 ± 2.12211e-05 (W 0.000116087) | 0.019849 ± 0.00185462 (W 0.0018015) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n96/b1` | 0.02497 ± 9.32577e-05 (W 0.000172001) | 0.050319 ± 0.000897952 (W 0.00324261) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.028359 ± 0.0001249 (W 0.000211613) | 0.055298 ± 0.00184984 (W 0.00454633) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.041199 ± 0.000350186 (W 0.000340283) | 0.090727 ± 0.00482125 (W 0.00871303) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.045418 ± 0.00025865 (W 0.000342025) | 0.099996 ± 0.00233829 (W 0.00814904) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.139455 ± 0.000176163 (W 0.000825544) | 0.421286 ± 0.0108136 (W 0.0179374) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.253922 ± 0.00243582 (W 0.00133115) | 0.463895 ± 0.00882048 (W 0.0350769) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n512/b1` | 0.515804 ± 0.000782326 (W 0.00248437) | 1.93758 ± 0.0706331 (W 0.0359266) | - | 🔵 colmat 3.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.01462 ± 0.0042056 (W 0.00740258) | 2.14138 ± 0.0219259 (W 0.0560006) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00567 ± 8.17333e-05 (W 4.51243e-05) | 0.046898 ± 0.000578481 (W 0.00166461) | - | 🔵 colmat 8.27× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.01865 ± 0.000248771 (W 0.000135592) | 0.258102 ± 0.00993526 (W 0.00392946) | - | 🔵 colmat 13.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n96/b1` | 0.042138 ± 0.000453762 (W 0.000191265) | 0.487504 ± 0.00615307 (W 0.0101675) | - | 🔵 colmat 11.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.079198 ± 0.000361078 (W 0.000255073) | 0.782066 ± 0.0181362 (W 0.0120352) | - | 🔵 colmat 9.87× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.355609 ± 0.000629688 (W 0.000802879) | 2.0463 ± 0.0176015 (W 0.015729) | - | 🔵 colmat 5.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.01966 ± 0.01051 (W 0.00293369) | 5.81918 ± 0.464841 (W 0.0490436) | - | 🔵 colmat 5.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.252212 ± 0.00125703 (W 0.00165504) | 1.04783 ± 0.0367563 (W 0.0125891) | - | 🔵 colmat 4.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 3.01989 ± 0.00747693 (W 0.00847226) | 13.0058 ± 0.252633 (W 1.26909) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 1.02029 ± 0.000742316 (W 0.00594841) | 3.90339 ± 0.0286211 (W 0.053523) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.096957 ± 0.000381357 (W 0.00124925) | 0.377539 ± 0.00439554 (W 0.00501122) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: f32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.011239 ± 8.90524e-05 (W 6.14353e-05) | 0.053688 ± 0.00131095 (W 0.00155347) | - | 🔵 colmat 4.78× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n32/b1 [api-inclusive]` | 0.01272 ± 6.96443e-05 (W 9.85358e-05) | 0.056348 ± 0.000621603 (W 0.00218342) | - | 🔵 colmat 4.43× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `qr/n64/b1` | 0.040659 ± 0.000271036 (W 0.000273401) | 0.283021 ± 0.00626843 (W 0.00718062) | - | 🔵 colmat 6.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.043449 ± 0.000200749 (W 0.000247458) | 0.290761 ± 0.0040005 (W 0.00442422) | - | 🔵 colmat 6.69× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.087937 ± 0.000100947 (W 0.000367734) | 0.611951 ± 0.00593243 (W 0.0122232) | - | 🔵 colmat 6.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.092197 ± 0.000278747 (W 0.000404274) | 0.62463 ± 0.00137369 (W 0.00780004) | - | 🔵 colmat 6.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.150755 ± 0.0002498 (W 0.000405006) | 1.06313 ± 0.0308515 (W 0.014477) | - | 🔵 colmat 7.05× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.175985 ± 0.0009943 (W 0.00128575) | 1.11191 ± 0.120488 (W 0.0260919) | - | 🔵 colmat 6.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 0.484834 ± 0.00159744 (W 0.00205008) | 2.63246 ± 0.0318587 (W 0.0190953) | - | 🔵 colmat 5.43× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 0.687468 ± 0.00102103 (W 0.00414421) | 2.71911 ± 0.0939653 (W 0.449756) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 1.4383 ± 0.0023902 (W 0.00428599) | 7.74451 ± 0.278148 (W 1.28044) | - | 🔵 colmat 5.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 2.26145 ± 0.00942304 (W 0.0086739) | 8.08356 ± 0.0562528 (W 0.0528002) | - | 🔵 colmat 3.57× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.314011 ± 0.00204286 (W 0.00103326) | 1.22869 ± 0.0721726 (W 0.687521) | - | 🔵 colmat 3.91× faster than `faer` (marginal: spread 0.75 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.434436 ± 0.000359212 (W 0.00165617) | 1.22618 ± 0.0106995 (W 0.0107903) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1` | 4.00087 ± 0.0337862 (W 0.0192352) | 15.9905 ± 0.147515 (W 0.334979) | - | 🔵 colmat 4.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 6.00935 ± 0.00456711 (W 0.00741098) | 16.5747 ± 0.156626 (W 1.56399) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 1.12789 ± 0.00778172 (W 0.00571346) | 4.43874 ± 0.016851 (W 0.060079) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 1.46148 ± 0.00356427 (W 0.00631922) | 4.92568 ± 0.0782255 (W 0.06212) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.107587 ± 0.000792698 (W 0.00143384) | 0.420577 ± 0.0116073 (W 0.0072814) | - | 🔵 colmat 3.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.184734 ± 0.0024418 (W 0.00692985) | 0.447386 ± 0.0082699 (W 0.00738502) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.033219 ± 7.54983e-05 (W 4.03733e-05) | 0.072308 ± 0.000329697 (W 0.000730383) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.033488 ± 0.00021185 (W 9.62808e-05) | 0.072747 ± 0.000448765 (W 0.000106701) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.118096 ± 0.000694766 (W 0.00015183) | 0.265621 ± 0.000129114 (W 0.00135885) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.117936 ± 0.000532948 (W 0.000485441) | 0.263442 ± 0.00105671 (W 0.00195857) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.261121 ± 0.000653001 (W 0.00100415) | 0.576492 ± 0.000644624 (W 0.000769988) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.261361 ± 0.00148763 (W 0.000781715) | 0.573632 ± 0.00235108 (W 0.00122981) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.477175 ± 0.00300562 (W 0.0011944) | 0.937291 ± 0.00248878 (W 0.00321417) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.478355 ± 0.00588172 (W 0.00109787) | 0.93631 ± 0.00143598 (W 0.00359198) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 2.00248 ± 0.00449156 (W 0.00400341) | 4.79607 ± 0.00934019 (W 0.00653942) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 2.00154 ± 0.00210351 (W 0.0056154) | 4.80913 ± 0.0347245 (W 0.00492516) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 8.54153 ± 0.048747 (W 0.198271) | 21.1386 ± 0.464385 (W 0.693804) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 8.55963 ± 0.0189519 (W 0.0167493) | 21.3539 ± 0.362347 (W 0.287811) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.442106 ± 0.00145909 (W 0.00179191) | 1.42185 ± 0.0880026 (W 0.0138966) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.443616 ± 0.000260576 (W 0.0013269) | 1.42292 ± 3.79929 (W 0.0113322) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 6.45613 ± 0.0451889 (W 0.0118284) | 18.2068 ± 0.130231 (W 0.97608) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 6.47036 ± 0.0486328 (W 0.0370897) | 18.3982 ± 0.0806465 (W 0.976349) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 8.31337 ± 0.029837 (W 0.00991146) | 20.763 ± 0.393614 (W 1.06751) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 8.3123 ± 0.0172034 (W 0.157387) | 20.5518 ± 0.655765 (W 0.346293) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.472115 ± 0.000351046 (W 0.00173199) | 1.43573 ± 0.019076 (W 0.0132892) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.474275 ± 0.00145552 (W 0.00135165) | 1.42989 ± 0.0282056 (W 0.00792164) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.086387 ± 0.000551779 (W 0.000417356) | 0.097257 ± 0.000971665 (W 0.00105287) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.086477 ± 0.00232316 (W 0.000447808) | 0.096867 ± 0.000880587 (W 0.000644539) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n64/b1` | 0.250743 ± 0.000211653 (W 0.00162106) | 0.402697 ± 0.00466527 (W 0.00325406) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.264961 ± 0.00167996 (W 0.00611462) | 0.401237 ± 0.00235054 (W 0.00238868) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.492375 ± 0.00122587 (W 0.00194827) | 1.18186 ± 0.00939262 (W 0.00815049) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.491734 ± 0.00221874 (W 0.00202401) | 1.1864 ± 0.00543584 (W 0.00427802) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 0.826833 ± 0.000984014 (W 0.00274078) | 1.75845 ± 0.103638 (W 0.109202) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 0.829484 ± 0.00161109 (W 0.00267007) | 1.72776 ± 0.016104 (W 0.0313379) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 2.86082 ± 0.00413201 (W 0.00684276) | 7.08119 ± 0.0486191 (W 0.365698) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 2.8711 ± 0.00234169 (W 0.00376103) | 7.06384 ± 0.0170775 (W 0.0432469) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 10.9469 ± 0.0257744 (W 0.202442) | 28.5128 ± 0.231746 (W 0.839219) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 11.0014 ± 0.0416108 (W 0.0188355) | 28.3462 ± 0.173442 (W 0.264939) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.64512 ± 0.00256925 (W 0.00255387) | 1.67376 ± 0.0252243 (W 0.00686386) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.652519 ± 0.00229867 (W 0.00163265) | 1.68414 ± 0.0244592 (W 0.0164769) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 7.59683 ± 3.49558 (W 0.144986) | 23.9076 ± 0.283758 (W 0.300596) | - | 🔵 colmat 3.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 7.77447 ± 0.0438206 (W 0.0207851) | 24.3069 ± 0.127003 (W 1.01814) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 9.36006 ± 0.596745 (W 0.0267521) | 25.6625 ± 0.0753998 (W 0.783678) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 9.53318 ± 3.69857 (W 0.590476) | 25.6369 ± 0.190111 (W 0.440421) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 0.659339 ± 0.00303475 (W 0.00289356) | 1.67991 ± 0.0880565 (W 0.0206133) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.668589 ± 0.00210832 (W 0.0052991) | 1.69575 ± 0.00785912 (W 0.0188439) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.039559 ± 0.000268955 (W 0.000167524) | 0.057938 ± 0.000283608 (W 0.0001475) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.039969 ± 0.00038029 (W 0.000233861) | 0.058348 ± 0.000343245 (W 0.000138925) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.117426 ± 0.000616523 (W 0.000502589) | 0.233673 ± 0.00154342 (W 0.00225828) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.119657 ± 0.000949898 (W 0.000882388) | 0.236402 ± 0.00184336 (W 0.00295851) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.233493 ± 0.00144351 (W 0.00163649) | 0.594801 ± 0.00174152 (W 0.00413554) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.236312 ± 0.000650231 (W 0.00156567) | 0.590221 ± 0.00126066 (W 0.00663131) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.365088 ± 0.00121674 (W 0.00199013) | 1.18285 ± 0.00526798 (W 0.00498046) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.366408 ± 0.000325039 (W 0.00171833) | 1.19114 ± 0.0083128 (W 0.00811803) | - | 🔵 colmat 3.25× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.13625 ± 0.00456513 (W 0.00504407) | 3.29992 ± 0.00830377 (W 0.0750828) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.13724 ± 0.00643569 (W 0.00165973) | 3.3313 ± 0.0195303 (W 0.0837243) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 3.6614 ± 0.102164 (W 0.00710599) | 12.4238 ± 0.117698 (W 0.524987) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 3.78189 ± 0.0932528 (W 0.00438905) | 12.5267 ± 0.0822768 (W 0.123668) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: f32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00438 ± 1.73205e-05 (W 0.000110589) | 0.00459 ± 0.000192873 (W 0.000353774) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00442 ± 6e-05 (W 9.78024e-05) | 0.00467 ± 0.000373225 (W 0.000447829) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.008999 ± 6.95006e-05 (W 0.000109263) | 0.039028 ± 0.00175235 (W 0.00336044) | - | 🔵 colmat 4.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.00897 ± 0.000144742 (W 0.00026234) | 0.038079 ± 0.00140632 (W 0.00151021) | - | 🔵 colmat 4.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.021719 ± 6.02522e-05 (W 0.000595951) | 0.048428 ± 0.00126466 (W 0.00332985) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.02193 ± 0.000308983 (W 0.000354997) | 0.048129 ± 0.00121806 (W 0.00328629) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.027579 ± 0.000145717 (W 0.000389897) | 0.075697 ± 0.0022951 (W 0.00519624) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.027779 ± 0.000351611 (W 0.000362432) | 0.080297 ± 0.00176352 (W 0.00439433) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.084037 ± 0.000384079 (W 0.000733218) | 0.383058 ± 0.0223351 (W 0.0237477) | - | 🔵 colmat 4.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.084638 ± 0.00115209 (W 0.00176296) | 0.354489 ± 0.00628608 (W 0.0237348) | - | 🔵 colmat 4.19× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 0.363958 ± 0.00337194 (W 0.00394531) | 1.26831 ± 0.0537753 (W 0.0816736) | - | 🔵 colmat 3.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 0.364189 ± 0.00216823 (W 0.00334378) | 1.28633 ± 0.0239765 (W 0.0823984) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.040499 ± 0.000440038 (W 0.00117802) | 0.092967 ± 0.00160581 (W 0.00329967) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.039879 ± 0.000173926 (W 0.00104592) | 0.093247 ± 0.00143712 (W 0.00387837) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 1.09489 ± 0.019147 (W 0.0299966) | 3.24677 ± 0.174375 (W 0.423258) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 1.13928 ± 0.0332321 (W 0.0446778) | 3.32818 ± 0.626407 (W 0.596241) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, c order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.00696 ± 4.20357e-05 (W 5.77339e-05) | 0.00658 ± 4.16333e-05 (W 2.2698e-05) | - | 🔴 colmat 1.06× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.00854 ± 2.52389e-05 (W 4.78989e-05) | 0.00625 ± 3.50761e-05 (W 6.20339e-05) | - | 🔴 colmat 1.37× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.029409 ± 0.000390683 (W 0.000502982) | 0.032879 ± 0.000562257 (W 0.00167714) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.029159 ± 0.000120554 (W 0.000140784) | 0.036249 ± 0.100889 (W 0.00420135) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.059878 ± 0.00112566 (W 0.000877969) | 0.089187 ± 0.00874081 (W 0.00599231) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.066658 ± 0.000697639 (W 0.00160207) | 0.076048 ± 0.00346549 (W 0.00868329) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.92 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.099627 ± 0.000580164 (W 0.00131711) | 0.210743 ± 0.00687957 (W 0.00553256) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.128816 ± 0.000895786 (W 0.000321372) | 0.142576 ± 0.00891543 (W 0.0144036) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.388438 ± 0.00210232 (W 0.00282242) | 1.60401 ± 0.152714 (W 0.0234627) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.612081 ± 0.0030231 (W 0.00238954) | 0.711128 ± 0.00385667 (W 0.0281482) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1` | 1.38776 ± 0.0123412 (W 0.00634863) | 8.6284 ± 0.00876181 (W 0.0924338) | - | 🔵 colmat 6.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 2.55961 ± 0.0675432 (W 0.0121257) | 4.82635 ± 0.113185 (W 0.0837635) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.341339 ± 0.0014026 (W 0.00221561) | 0.745486 ± 0.00292219 (W 0.00886347) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.33878 ± 0.00103016 (W 0.00182238) | 0.390048 ± 0.00613524 (W 0.00547312) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 4.72768 ± 0.0786889 (W 0.105037) | 22.2612 ± 0.0570426 (W 0.152006) | - | 🔵 colmat 4.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 6.0902 ± 0.0725047 (W 0.0480731) | 9.1595 ± 0.160652 (W 0.110867) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 1.37171 ± 0.012187 (W 0.0886702) | 10.9296 ± 0.589472 (W 0.384184) | - | 🔵 colmat 7.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 3.97989 ± 0.0177668 (W 0.0411375) | 8.91085 ± 0.729095 (W 0.419404) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.087668 ± 0.0014575 (W 0.00161771) | 0.475355 ± 0.0124294 (W 0.00972385) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.162845 ± 0.000690869 (W 0.00131249) | 0.292021 ± 0.0181069 (W 0.00610558) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, c order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.008449 ± 0.00011739 (W 2.91582e-05) | 0.00715 ± 6e-05 (W 4.60456e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.01102 ± 0.000238607 (W 0.00018581) | 0.00821 ± 1.0504e-05 (W 6.6447e-05) | - | 🔴 colmat 1.34× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038049 ± 0.000159239 (W 6.40804e-05) | 0.034799 ± 0.000150921 (W 2.17302e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.045878 ± 0.000225345 (W 0.000700424) | 0.037598 ± 0.00026119 (W 4.98317e-05) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.118956 ± 0.00102909 (W 0.000580806) | 0.100027 ± 0.000809523 (W 8.64477e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.142396 ± 0.000755725 (W 0.00157832) | 0.108726 ± 0.000349681 (W 0.00147599) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.211823 ± 0.00678842 (W 0.00132638) | 0.239042 ± 0.00164163 (W 0.000807127) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.265141 ± 0.011726 (W 0.00185893) | 0.253132 ± 0.000969141 (W 0.00197124) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n256/b1` | 0.860783 ± 0.0025537 (W 0.00316041) | 2.28871 ± 0.00779555 (W 0.00667905) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 1.03668 ± 0.00765201 (W 0.00259506) | 2.16854 ± 0.012856 (W 0.00480445) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.76505 ± 0.007997 (W 0.00834787) | 13.3732 ± 0.086833 (W 0.105888) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.75588 ± 0.0346981 (W 0.0102917) | 13.3819 ± 0.0445819 (W 0.130551) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.433396 ± 0.00158822 (W 0.0026148) | 0.892582 ± 0.00606923 (W 0.00713998) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.433557 ± 0.00633037 (W 0.00193476) | 0.673798 ± 0.00967586 (W 0.00418664) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 8.42107 ± 6.51782 (W 0.700155) | 28.7488 ± 35.9703 (W 0.93058) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 8.8607 ± 0.0897572 (W 0.111652) | 12.9505 ± 8.50657 (W 0.416635) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 5.92604 ± 0.00886919 (W 0.0087478) | 7.97097 ± 0.137643 (W 0.122058) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 7.60148 ± 0.0206333 (W 0.0668058) | 25.1856 ± 37.1767 (W 1.21701) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.260001 ± 0.00117012 (W 0.000810315) | 0.575342 ± 0.00237643 (W 0.00179572) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.410687 ± 0.00505502 (W 0.00233826) | 0.95323 ± 0.00240461 (W 0.00333232) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, c order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00856 ± 5.7735e-07 (W 3.16733e-05) | 0.00604 ± 1.1547e-05 (W 0.000738048) | - | 🔴 colmat 1.42× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00817 ± 1.18462e-05 (W 0.00014314) | 0.00809 ± 1.95021e-05 (W 7.05138e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.047379 ± 0.000138023 (W 0.000164555) | 0.046089 ± 0.000176154 (W 4.34891e-05) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044829 ± 0.000134537 (W 0.000238808) | 0.044789 ± 0.000211519 (W 0.000140706) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.070968 ± 3.51188e-05 (W 0.000666515) | 0.075498 ± 0.002443 (W 0.00294408) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.95 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.068768 ± 0.000118462 (W 0.000201013) | 0.080228 ± 0.00376124 (W 0.00348624) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.123476 ± 0.000323161 (W 0.000384148) | 0.144645 ± 0.00596218 (W 0.00274194) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.122436 ± 7e-05 (W 0.000272764) | 0.139896 ± 0.00290666 (W 0.00268936) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.396668 ± 0.00504454 (W 0.00235246) | 0.727757 ± 0.103656 (W 0.17739) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.379758 ± 0.00133877 (W 0.00313747) | 0.503994 ± 0.00753504 (W 0.0207767) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n512/b1` | 1.02652 ± 0.569604 (W 0.00453303) | 2.11987 ± 3.88459 (W 0.108651) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.09199 ± 0.0100286 (W 0.0045585) | 2.26413 ± 3.08037 (W 0.0234329) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, c order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.00078 ± 5.7735e-06 (W 3.39116e-05) | 0.00065 ± 1.1547e-05 (W 1.14018e-05) | 0.00068 ± 5.7735e-06 (W 2.16795e-05) | 🔴 colmat 1.20× slower than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00171 ± 0 (W 4.3359e-05) | 0.00145 ± 0 (W 2.78783e-05) | 0.00151 ± 1.52753e-05 (W 1.78885e-05) | 🔴 colmat 1.18× slower than `faer` | 🔴 colmat 1.13× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00296 ± 9.50438e-06 (W 5.41295e-05) | 0.00258 ± 1e-05 (W 2.53417e-05) | 0.00255 ± 1e-05 (W 2.16795e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.00419 ± 2.94449e-05 (W 0.000136708) | 0.00367 ± 1.18462e-05 (W 1.54984e-05) | 0.00384 ± 1.21244e-05 (W 1.66193e-05) | 🔴 colmat 1.14× slower than `faer` | 🔴 colmat 1.09× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01087 ± 1.52753e-05 (W 0.00010047) | 0.01006 ± 0.000112947 (W 3.67328e-05) | 0.01117 ± 7.68136e-05 (W 4.40829e-05) | 🔴 colmat 1.08× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.026909 ± 0.000162112 (W 0.000133027) | 0.027999 ± 0.000144222 (W 0.000375408) | 0.037378 ± 2.25167e-05 (W 0.00019795) | · | 🔵 colmat 1.39× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, c order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.007729 ± 5.74485e-05 (W 9.58707e-05) | 0.00721 ± 1e-05 (W 3.7514e-05) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.009669 ± 3.21455e-05 (W 8.04755e-05) | 0.00711 ± 3.66106e-05 (W 1.9139e-05) | - | 🔴 colmat 1.36× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.026799 ± 0.000149366 (W 0.000378928) | 0.033809 ± 0.00264685 (W 0.00209941) | - | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.71 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.030719 ± 6.08276e-05 (W 0.000114324) | 0.028289 ± 0.000425793 (W 0.00481387) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.053589 ± 0.000544225 (W 0.000833202) | 0.077497 ± 0.00632912 (W 0.00746961) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.068637 ± 0.000151163 (W 0.000430689) | 0.074487 ± 0.00676987 (W 0.00783772) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.086337 ± 0.00143643 (W 0.000406346) | 0.175694 ± 0.00167264 (W 0.00851813) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.101866 ± 0.000668865 (W 0.000550625) | 0.148576 ± 0.00168806 (W 0.0116091) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 0.371318 ± 0.00135226 (W 0.00249918) | 1.20313 ± 0.0515119 (W 0.0139606) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.433776 ± 0.00043589 (W 0.00242706) | 0.63173 ± 0.0168386 (W 0.00963659) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.27022 ± 0.00373205 (W 0.00699593) | 7.60621 ± 0.296215 (W 0.0637409) | - | 🔵 colmat 5.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 1.66328 ± 0.0419342 (W 0.00597524) | 4.52417 ± 0.127758 (W 0.0407099) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, c order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.02019 ± 0.000190684 (W 7.59427e-05) | 0.058099 ± 0.00215058 (W 0.00191778) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.061868 ± 0.00464783 (W 0.00238126) | 0.31551 ± 0.000746481 (W 0.0109802) | - | 🔵 colmat 5.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.152365 ± 0.00115676 (W 0.000852027) | 0.6419 ± 0.0105234 (W 0.00752679) | - | 🔵 colmat 4.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.226123 ± 0.0011407 (W 0.00179339) | 0.97176 ± 0.0182684 (W 0.0107577) | - | 🔵 colmat 4.30× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.697068 ± 0.14029 (W 0.00251685) | 3.36928 ± 0.0393223 (W 0.0206712) | - | 🔵 colmat 4.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 2.09482 ± 0.00538818 (W 0.00591422) | 15.2636 ± 0.373391 (W 1.05637) | - | 🔵 colmat 7.29× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.555263 ± 0.0018064 (W 0.00341625) | 2.92364 ± 4.84425 (W 0.61295) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 7.35931 ± 5.85846 (W 0.676405) | 53.3559 ± 5.67561 (W 3.28677) | - | 🔵 colmat 7.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 3.41911 ± 0.169694 (W 0.0104481) | 7.64021 ± 0.405562 (W 0.0652867) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.358498 ± 0.00267884 (W 0.00450515) | 0.65852 ± 0.00842012 (W 0.00645987) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, c order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.034808 ± 0.000165258 (W 9.36707e-05) | 0.072528 ± 0.00109657 (W 0.00231212) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.024269 ± 1.76163e-05 (W 7.34527e-05) | 0.067698 ± 0.000504044 (W 0.00177519) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.095687 ± 3.4641e-05 (W 0.000420274) | 0.379178 ± 0.00439045 (W 0.00496216) | - | 🔵 colmat 3.96× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.083758 ± 0.000399546 (W 0.00019677) | 0.326629 ± 0.00477307 (W 0.00472549) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.222373 ± 0.0012963 (W 0.00135981) | 0.761246 ± 0.0106859 (W 0.00853718) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1 [api-inclusive]` | 0.230893 ± 0.00084949 (W 0.00140067) | 0.688628 ± 0.0261717 (W 0.00797684) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.343549 ± 0.00109103 (W 0.00104228) | 1.19115 ± 0.0256964 (W 0.0124427) | - | 🔵 colmat 3.47× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.384898 ± 0.00112451 (W 0.00163498) | 1.04407 ± 0.0172625 (W 0.00584933) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.924421 ± 0.00321999 (W 0.00390938) | 3.97966 ± 0.032402 (W 0.0247466) | - | 🔵 colmat 4.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.32474 ± 0.00962755 (W 0.00593352) | 3.34099 ± 0.197178 (W 0.0285866) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.02173 ± 0.0282004 (W 0.0378246) | 18.4334 ± 0.211477 (W 1.02105) | - | 🔵 colmat 6.10× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.54816 ± 0.00326549 (W 0.0117293) | 12.7771 ± 0.545747 (W 0.253741) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.825804 ± 1.19213 (W 0.00911462) | 3.08277 ± 2.94865 (W 0.113117) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.860333 ± 0.745337 (W 0.00392745) | 1.76634 ± 1.82872 (W 3.34546) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 12.1794 ± 0.356038 (W 0.842242) | 63.8609 ± 3.36376 (W 2.00296) | - | 🔵 colmat 5.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 14.8745 ± 0.0882492 (W 0.0639091) | 35.5768 ± 2.85322 (W 1.43438) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 4.09511 ± 0.336522 (W 0.0154212) | 8.23329 ± 0.417078 (W 0.0477012) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 5.40708 ± 0.00708257 (W 0.0237211) | 12.5089 ± 0.308678 (W 0.333789) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.378308 ± 0.00364769 (W 0.00300857) | 0.672779 ± 0.00586048 (W 0.00726829) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.279561 ± 0.00199752 (W 0.0018581) | 0.65436 ± 0.0114526 (W 0.0134659) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, c order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040069 ± 0.000200083 (W 7.61984e-05) | 0.078327 ± 0.000322274 (W 0.00012279) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040309 ± 0.000170392 (W 0.000216044) | 0.079697 ± 6.28517e-05 (W 0.000146025) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150465 ± 0.000964084 (W 0.000349586) | 0.298841 ± 0.000180103 (W 0.000977408) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.151825 ± 0.000876888 (W 0.000318464) | 0.299101 ± 0.00019468 (W 0.000804399) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.368369 ± 0.00140116 (W 0.00147129) | 0.682029 ± 0.000776222 (W 0.000944676) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.372279 ± 0.00154617 (W 0.00119409) | 0.685268 ± 0.00452012 (W 0.0013431) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.706828 ± 0.00200375 (W 0.00389497) | 1.21139 ± 0.00427405 (W 0.00423422) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.711008 ± 0.000778229 (W 0.00193149) | 1.22831 ± 0.00883287 (W 0.00329756) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.19777 ± 0.0697 (W 0.0526139) | 7.35264 ± 0.0163474 (W 0.00715924) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1 [api-inclusive]` | 3.25453 ± 0.054249 (W 0.0931983) | 7.46409 ± 0.0958004 (W 0.00625905) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 16.1893 ± 0.056009 (W 0.129004) | 33.1679 ± 0.590671 (W 1.03574) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 16.2598 ± 0.187756 (W 0.209148) | 32.1215 ± 0.217495 (W 0.789579) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.734297 ± 0.0035526 (W 0.00260807) | 1.73389 ± 0.0435485 (W 0.0136749) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.736047 ± 0.00335093 (W 0.00455436) | 1.76037 ± 0.14471 (W 0.0263951) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 14.8077 ± 0.0502075 (W 0.13581) | 32.0504 ± 0.431788 (W 1.00166) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 14.8636 ± 0.0631777 (W 0.274531) | 31.9664 ± 5.76086 (W 1.12613) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 11.7827 ± 0.0901321 (W 0.176445) | 28.1396 ± 0.131093 (W 0.435394) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 11.7841 ± 0.0497463 (W 0.038336) | 28.7218 ± 0.36446 (W 0.503825) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 0.705828 ± 0.0010404 (W 0.00157201) | 1.72308 ± 0.251341 (W 0.166241) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.707767 ± 0.00146763 (W 0.0018983) | 1.69892 ± 0.0232656 (W 0.0109647) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, c order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.101706 ± 0.000675766 (W 9.13356e-05) | 0.111877 ± 0.000109119 (W 0.000700232) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.103696 ± 0.00245538 (W 0.000177066) | 0.113007 ± 0.00174487 (W 0.00019963) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31903 ± 0.00082809 (W 0.0020026) | 0.438876 ± 0.000995339 (W 0.00409156) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31925 ± 0.00210918 (W 0.0015057) | 0.440806 ± 0.00231357 (W 0.0025893) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.6492 ± 0.00563219 (W 0.00256952) | 1.30849 ± 0.00320538 (W 0.00853676) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.6545 ± 0.000591343 (W 0.0018874) | 1.30374 ± 0.13901 (W 0.0305626) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.14019 ± 0.00170345 (W 0.00260612) | 1.85138 ± 0.014253 (W 0.0128411) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13955 ± 0.00287836 (W 0.00404474) | 1.87007 ± 0.00713229 (W 0.0207585) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.35836 ± 0.0403609 (W 0.0500622) | 9.74482 ± 0.671594 (W 0.0619516) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 4.41162 ± 0.0418907 (W 0.0575154) | 10.1003 ± 0.081667 (W 0.234251) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 20.0953 ± 0.235025 (W 0.297077) | 42.1146 ± 0.226056 (W 1.03767) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 19.9711 ± 0.161896 (W 0.445176) | 43.0117 ± 0.482973 (W 2.67722) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.984319 ± 0.0118856 (W 0.00728894) | 2.45086 ± 0.245205 (W 0.216813) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 1.00461 ± 0.00405113 (W 0.00346244) | 2.09243 ± 0.144412 (W 0.0424012) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 18.3338 ± 0.675621 (W 0.209116) | 42.9021 ± 0.604403 (W 1.57322) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 18.785 ± 1.54879 (W 0.896043) | 43.4931 ± 0.278355 (W 2.27767) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 15.6093 ± 0.537461 (W 0.269202) | 40.0008 ± 0.819165 (W 2.25473) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 15.701 ± 0.115855 (W 0.0937322) | 41.3576 ± 0.797802 (W 3.08677) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 0.976229 ± 0.00852864 (W 0.00263276) | 2.07833 ± 0.0183825 (W 0.0140383) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 0.998058 ± 0.00500092 (W 0.00442118) | 2.08856 ± 0.0201178 (W 0.0316974) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, c order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050628 ± 0.000185176 (W 0.000192214) | 0.068438 ± 0.00025923 (W 0.000123338) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050869 ± 6.08276e-05 (W 0.000177672) | 0.069448 ± 0.00014 (W 0.000108564) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.151545 ± 0.000418609 (W 0.000536507) | 0.267872 ± 0.00138965 (W 0.000977582) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.151776 ± 0.000530977 (W 0.000862447) | 0.266472 ± 0.00141076 (W 0.00185804) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31607 ± 0.00233018 (W 0.00123957) | 0.63317 ± 0.00172606 (W 0.0036953) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.31634 ± 0.00116027 (W 0.0018059) | 0.63856 ± 0.00514245 (W 0.0038612) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.509694 ± 0.00133935 (W 0.00177983) | 1.25092 ± 0.0108347 (W 0.00864547) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.512664 ± 0.00101648 (W 0.00238569) | 1.26325 ± 0.0106331 (W 0.010036) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.72158 ± 0.00684459 (W 0.00998738) | 4.64952 ± 0.0404653 (W 0.119684) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.73303 ± 0.00694229 (W 0.00425265) | 4.84249 ± 0.113414 (W 0.061291) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.51669 ± 0.0351754 (W 0.0170324) | 18.204 ± 0.285421 (W 0.509165) | - | 🔵 colmat 2.79× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1 [api-inclusive]` | 6.61292 ± 0.107126 (W 0.107012) | 18.0219 ± 0.541656 (W 0.426697) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, c order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00698 ± 3.60555e-05 (W 0.00017367) | 0.0097 ± 7.59627e-05 (W 0.000392213) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.00702 ± 2.04206e-05 (W 0.000142773) | 0.010249 ± 0.000423388 (W 0.000393402) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.020789 ± 0.000352184 (W 0.00036605) | 0.029949 ± 0.00331374 (W 0.00481978) | - | 🔵 colmat 1.44× faster than `faer` (marginal: spread 0.69 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.020699 ± 0.00050362 (W 0.000507005) | 0.027799 ± 0.00266008 (W 0.00433667) | - | 🔵 colmat 1.34× faster than `faer` (marginal: spread 0.67 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.037578 ± 0.000431347 (W 0.000397266) | 0.082667 ± 0.00448107 (W 0.00510173) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.037429 ± 0.00038 (W 0.000693347) | 0.075797 ± 0.00448658 (W 0.00594435) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.054698 ± 0.000546717 (W 0.00125663) | 0.116516 ± 0.00585054 (W 0.00608318) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.054529 ± 0.000197569 (W 0.000330789) | 0.124936 ± 0.00185031 (W 0.00902887) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.202373 ± 0.0021346 (W 0.00215523) | 0.593482 ± 0.0275194 (W 0.0342511) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.202014 ± 0.00170471 (W 0.00158386) | 0.570472 ± 0.0302448 (W 0.0273072) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.36637 ± 0.00685067 (W 0.0107609) | 1.84234 ± 0.00495502 (W 0.0722791) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.36935 ± 0.185628 (W 0.148684) | 1.84612 ± 0.0366416 (W 0.112476) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.126526 ± 0.000867929 (W 0.0044513) | 0.128146 ± 0.00233945 (W 0.00848336) | - | · | - | `*` one row has no measurement here |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.126696 ± 0.00296409 (W 0.002893) | 0.128376 ± 0.00112468 (W 0.00394085) | - | · | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.51189 ± 0.0450063 (W 0.160958) | 4.64468 ± 0.245175 (W 0.307535) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.51016 ± 0.0154425 (W 0.0627373) | 4.37471 ± 0.0280655 (W 0.338259) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/1024x64`, `householder_apply/4096x256`.

</details>

<details markdown="1">
<summary><code>lu</code>: c32, f order</summary>

### lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n32/b1` | 0.006029 ± 3.80832e-05 (W 3.50314e-05) | 0.00529 ± 3.5171e-05 (W 3.36155e-05) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.007129 ± 3.61985e-05 (W 0.000164634) | 0.006099 ± 3.23574e-05 (W 5.83541e-05) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.021379 ± 0.000122517 (W 0.000221888) | 0.024079 ± 0.00354543 (W 0.00348732) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.023889 ± 0.000147649 (W 0.000115131) | 0.027589 ± 0.00476192 (W 0.00477757) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.044528 ± 0.00040906 (W 0.000308847) | 0.061688 ± 0.00512117 (W 0.0072171) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.055518 ± 0.000683847 (W 0.00140858) | 0.077447 ± 0.00178936 (W 0.010961) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/32`, `lu/64`, `lu/96`.

### lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n128/b1` | 0.074067 ± 0.000256957 (W 0.000339404) | 0.116086 ± 0.00371691 (W 0.0117352) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.108787 ± 0.000801029 (W 0.0003199) | 0.111936 ± 0.0145368 (W 0.0144499) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.30936 ± 0.000633193 (W 0.0019146) | 0.573112 ± 0.019755 (W 0.028531) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 0.546353 ± 0.00337287 (W 0.00186675) | 0.610071 ± 0.0646684 (W 0.0283537) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 1.2238 ± 0.0322944 (W 0.00632464) | 2.62882 ± 0.131785 (W 0.0762315) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 2.2548 ± 0.0146643 (W 0.00621422) | 3.05199 ± 0.259147 (W 0.133388) | - | 🔵 colmat 1.35× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/128`, `lu/256`, `lu/512`.

### lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/1024x64/b1` | 0.247652 ± 0.000656836 (W 0.0017696) | 0.31023 ± 0.00357246 (W 0.00376374) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/1024x64/b1 [api-inclusive]` | 0.276462 ± 0.000825341 (W 0.00151409) | 0.366969 ± 0.00656317 (W 0.00552295) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 3.98285 ± 0.0141874 (W 0.00804182) | 4.6915 ± 0.0727033 (W 0.0616339) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 4.86795 ± 0.0039504 (W 0.00722397) | 5.65722 ± 0.0190671 (W 0.0355187) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024x64`, `lu/4096x256`.

### lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/256x4096/b1` | 0.985969 ± 0.00235424 (W 0.00646732) | 1.9712 ± 0.0425914 (W 0.0806075) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `lu/256x4096/b1 [api-inclusive]` | 1.42731 ± 0.0143383 (W 0.0092425) | 2.77706 ± 0.110302 (W 0.124643) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.066378 ± 0.00037899 (W 0.00037851) | 0.113467 ± 0.00363913 (W 0.00515894) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.104337 ± 0.000660908 (W 0.000792849) | 0.161695 ± 0.00114343 (W 0.00574586) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/256x4096`, `lu/64x1024`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c32, f order</summary>

### full_piv_lu, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n32/b1` | 0.00839 ± 3.21455e-05 (W 2.92609e-05) | 0.00711 ± 3e-05 (W 3.6169e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.009469 ± 1.52753e-05 (W 6.40336e-05) | 0.008029 ± 5.47449e-05 (W 3.65964e-05) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.038409 ± 0.000237136 (W 5.7239e-05) | 0.034959 ± 7.63763e-05 (W 0.000683488) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.040489 ± 9.53939e-05 (W 6.73662e-05) | 0.037088 ± 0.000177643 (W 5.09333e-05) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.121856 ± 0.00122983 (W 0.000439309) | 0.099327 ± 0.000197536 (W 8.33667e-05) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.133116 ± 0.000577437 (W 0.00144972) | 0.107427 ± 0.000247407 (W 0.00123027) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`.

### full_piv_lu, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n128/b1` | 0.217033 ± 0.00113518 (W 0.000969463) | 0.237812 ± 0.00174365 (W 0.00201509) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.244112 ± 0.000592622 (W 0.000943786) | 0.236183 ± 0.00121726 (W 0.000876634) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 0.781525 ± 0.00280539 (W 0.00291745) | 2.10507 ± 0.00356017 (W 0.00679219) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 0.95135 ± 0.00148816 (W 0.00183474) | 2.07112 ± 0.00606025 (W 0.00727134) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 3.62662 ± 0.0157183 (W 0.0111385) | 11.9287 ± 8.12049 (W 0.914841) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 4.4223 ± 0.0692219 (W 0.0105425) | 11.5425 ± 4.63298 (W 0.112494) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`.

### full_piv_lu, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.324779 ± 0.00249958 (W 0.00220572) | 0.606291 ± 0.00194896 (W 0.001653) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 0.347629 ± 0.00101869 (W 0.00211176) | 0.613131 ± 0.00163323 (W 0.002585) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 7.53328 ± 10.7356 (W 0.706384) | 8.92533 ± 17.9965 (W 0.994878) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 7.90555 ± 9.02774 (W 0.0372918) | 9.00142 ± 14.5763 (W 0.357424) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024x64`, `full_piv_lu/4096x256`.

### full_piv_lu, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 4.97858 ± 0.545032 (W 0.0138751) | 19.6831 ± 0.0858251 (W 0.160109) | - | 🔵 colmat 3.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 5.36321 ± 0.0232764 (W 0.0126501) | 18.9244 ± 0.160653 (W 0.13186) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 0.334989 ± 0.00677158 (W 0.00169513) | 0.817615 ± 0.0031398 (W 0.0039984) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 0.334969 ± 0.000999617 (W 0.00155189) | 0.801885 ± 0.000517333 (W 0.00410618) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/256x4096`, `full_piv_lu/64x1024`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c32, f order</summary>

### cholesky, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00764 ± 6.08276e-06 (W 2.81993e-05) | 0.007649 ± 1.67432e-05 (W 2.44377e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00816 ± 1.52753e-05 (W 5.22991e-05) | 0.00801 ± 5.50757e-06 (W 6.04996e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.043379 ± 5.03322e-05 (W 0.000143109) | 0.043449 ± 0.000119304 (W 0.000116427) | - | · | - | `*` one row has no measurement here |
| `cholesky/n64/b1 [api-inclusive]` | 0.044898 ± 5.7735e-06 (W 0.000130806) | 0.044689 ± 6.245e-05 (W 0.00014431) | - | · | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.064898 ± 4.16333e-05 (W 0.000188537) | 0.072927 ± 0.00136209 (W 0.00260197) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.068978 ± 0.000226053 (W 0.000257358) | 0.082727 ± 0.00162621 (W 0.00358473) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`.

### cholesky, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.113686 ± 0.000269506 (W 0.000350216) | 0.128926 ± 0.00409443 (W 0.00481346) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.118897 ± 0.000110546 (W 0.000169733) | 0.134646 ± 0.00173053 (W 0.00555185) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.31769 ± 0.000448367 (W 0.00157631) | 0.395207 ± 0.00755786 (W 0.016987) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 0.347229 ± 0.00234028 (W 0.00238765) | 0.451745 ± 0.014462 (W 0.148316) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 0.811984 ± 0.000760022 (W 0.00177829) | 1.31564 ± 2.57227 (W 0.0237703) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 0.967479 ± 0.375564 (W 0.00280877) | 1.48709 ± 0.0203981 (W 0.153097) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c32, f order</summary>

### triangular_solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n32/b1` | 0.0008 ± 2.08167e-05 (W 3.08221e-05) | 0.00075 ± 0 (W 1.22474e-05) | 0.00064 ± 5.7735e-06 (W 2.07364e-05) | 🔴 colmat 1.07× slower than `faer` (marginal: spread 0.80 of the difference) | 🔴 colmat 1.25× slower than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.001779 ± 1.00167e-05 (W 0.000129326) | 0.00168 ± 1.52753e-05 (W 2.82843e-05) | 0.00141 ± 5.7735e-06 (W 2.07364e-05) | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | 🔴 colmat 1.26× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00304 ± 6.60328e-05 (W 3.70135e-05) | 0.002879 ± 1.70392e-05 (W 1.747e-05) | 0.00241 ± 5.19615e-06 (W 1.30384e-05) | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.80 of the difference) | 🔴 colmat 1.26× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### triangular_solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n128/b1` | 0.004189 ± 4.38216e-05 (W 0.000180223) | 0.00399 ± 0 (W 2e-05) | 0.00365 ± 2.3094e-05 (W 1.10544e-05) | · | 🔴 colmat 1.15× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.01161 ± 0.000224796 (W 8.19408e-05) | 0.011329 ± 8.53834e-05 (W 0.000319131) | 0.010909 ± 1.48436e-05 (W 1.96545e-05) | · | 🔴 colmat 1.06× slower than `lapack-mkl` (marginal: spread 0.63 of the difference) | dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.032269 ± 0.00110014 (W 0.000753107) | 0.035499 ± 0.00049681 (W 0.000583742) | 0.037619 ± 0.000211346 (W 9.98959e-05) | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.67 of the difference) | 🔵 colmat 1.17× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c32, f order</summary>

### solve, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n32/b1` | 0.00702 ± 2.08167e-05 (W 3.05647e-05) | 0.00583 ± 2.08167e-05 (W 3.06627e-05) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.00813 ± 2.70247e-05 (W 9.30876e-05) | 0.006829 ± 4.20357e-05 (W 2.89344e-05) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.022589 ± 0.000137078 (W 9.64427e-05) | 0.028629 ± 0.00229817 (W 0.00255211) | - | 🔵 colmat 1.27× faster than `faer` (marginal: spread 0.66 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.024909 ± 0.000153948 (W 9.55364e-05) | 0.027639 ± 0.000522714 (W 0.00462169) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.045348 ± 0.000187705 (W 0.000187188) | 0.061838 ± 0.00547318 (W 0.00539938) | - | 🔵 colmat 1.36× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.059588 ± 0.00155931 (W 0.000233206) | 0.075947 ± 0.00465971 (W 0.00868932) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/32`, `solve/64`, `solve/96`.

### solve, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n128/b1` | 0.075718 ± 0.000521996 (W 0.000537462) | 0.116777 ± 0.00597245 (W 0.008482) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.083018 ± 0.0003295 (W 0.000920643) | 0.132325 ± 0.00460633 (W 0.00951189) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.305531 ± 0.00188728 (W 0.00619088) | 0.509184 ± 0.00469322 (W 0.0213042) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 0.536373 ± 0.00180552 (W 0.00435848) | 0.551632 ± 0.0158215 (W 0.0267684) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 1.09487 ± 0.00523308 (W 0.00586097) | 2.27483 ± 0.141416 (W 0.0645159) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.11223 ± 0.00518162 (W 0.00939403) | 2.67431 ± 0.0924315 (W 0.0348245) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/128`, `solve/256`, `solve/512`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c32, f order</summary>

### qr_factor, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n32/b1` | 0.00921 ± 7.54983e-05 (W 2.68738e-05) | 0.049939 ± 0.00278173 (W 0.00183224) | - | 🔵 colmat 5.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `qr_factor/n64/b1` | 0.042328 ± 0.00105782 (W 7.25203e-05) | 0.265812 ± 0.0374592 (W 0.00334742) | - | 🔵 colmat 6.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.127396 ± 0.000110151 (W 0.000203642) | 0.529643 ± 0.0124865 (W 0.00803837) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/32`, `qr_factor/64`, `qr_factor/96`.

### qr_factor, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n128/b1` | 0.193694 ± 0.000495581 (W 0.00107045) | 0.777645 ± 0.00669804 (W 0.00558479) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n256/b1` | 0.626329 ± 0.00289572 (W 0.00302403) | 2.32646 ± 0.0495092 (W 0.0803476) | - | 🔵 colmat 3.71× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n512/b1` | 1.89014 ± 0.00521413 (W 0.0066074) | 6.68055 ± 0.297515 (W 0.146498) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/128`, `qr_factor/256`, `qr_factor/512`.

### qr_factor, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/1024x64/b1` | 0.439986 ± 0.00406158 (W 0.00258216) | 1.33837 ± 1.69148 (W 0.230729) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 6.56617 ± 4.6627 (W 0.00866446) | 19.9109 ± 51.3995 (W 0.308866) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024x64`, `qr_factor/4096x256`.

### qr_factor, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/256x4096/b1` | 2.18321 ± 0.00480218 (W 0.00407162) | 5.39189 ± 0.518355 (W 0.0843758) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 0.152286 ± 0.00386562 (W 0.000731867) | 0.469315 ± 0.00878977 (W 0.0124897) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/256x4096`, `qr_factor/64x1024`.

</details>

<details markdown="1">
<summary><code>qr</code>: c32, f order</summary>

### qr, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n32/b1` | 0.021419 ± 0.000257935 (W 1.94499e-05) | 0.065898 ± 0.00132163 (W 0.00197335) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.023749 ± 0.0006695 (W 4.98317e-05) | 0.067797 ± 0.000949321 (W 0.00132821) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.076318 ± 0.00142454 (W 0.000220962) | 0.31885 ± 0.00187232 (W 0.00482145) | - | 🔵 colmat 4.18× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.080918 ± 0.00181762 (W 0.000207092) | 0.324259 ± 0.00443512 (W 0.00499169) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n96/b1` | 0.189145 ± 0.000465206 (W 0.00134267) | 0.642349 ± 0.0253323 (W 0.00671965) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.219593 ± 0.000604842 (W 0.00205091) | 0.693319 ± 0.0223867 (W 0.00776979) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/32`, `qr/64`, `qr/96`.

### qr, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n128/b1` | 0.290801 ± 0.000647148 (W 0.00107902) | 0.972159 ± 0.0235541 (W 0.00965777) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 0.362539 ± 0.00149621 (W 0.00226861) | 1.02978 ± 0.0222875 (W 0.0170206) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1` | 0.837494 ± 0.00191129 (W 0.00218759) | 2.88731 ± 0.053187 (W 0.041675) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 1.25959 ± 0.31709 (W 0.00580942) | 3.27192 ± 0.109684 (W 0.117971) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 2.72757 ± 0.0248055 (W 0.0064114) | 9.84874 ± 0.24814 (W 1.39266) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 4.23769 ± 0.00552868 (W 0.0048472) | 10.1041 ± 0.517641 (W 0.299187) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/128`, `qr/256`, `qr/512`.

### qr, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/1024x64/b1` | 0.528503 ± 0.324252 (W 0.0424142) | 1.48768 ± 0.0455983 (W 0.0507708) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 0.789565 ± 1.35016 (W 0.0038265) | 1.57887 ± 0.101874 (W 0.0822214) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 9.43815 ± 0.373206 (W 0.0926687) | 27.3708 ± 2.47287 (W 1.90373) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 13.3649 ± 0.374092 (W 0.633355) | 31.51 ± 2.28734 (W 2.53891) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024x64`, `qr/4096x256`.

### qr, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/256x4096/b1` | 2.37523 ± 0.00652247 (W 0.00961389) | 6.18346 ± 0.0604495 (W 0.0815737) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `qr/256x4096/b1 [api-inclusive]` | 3.04274 ± 0.0130136 (W 0.00985754) | 7.14522 ± 0.519323 (W 0.382527) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.174345 ± 0.00195935 (W 0.00207442) | 0.504934 ± 0.00798267 (W 0.0148108) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/64x1024/b1 [api-inclusive]` | 0.225173 ± 0.0009755 (W 0.0021262) | 0.562752 ± 0.00917341 (W 0.0124952) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/256x4096`, `qr/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c32, f order</summary>

### svd_values, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n32/b1` | 0.040359 ± 0.000550727 (W 6.02188e-05) | 0.078477 ± 0.000409598 (W 0.000129805) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.040879 ± 0.000421778 (W 0.000194844) | 0.078718 ± 0.000719484 (W 8.01767e-05) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.150525 ± 0.000985038 (W 0.000195533) | 0.295121 ± 0.000508655 (W 0.000876445) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.151125 ± 0.000263357 (W 0.00138609) | 0.29547 ± 0.000193132 (W 0.000856658) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.369989 ± 0.00271324 (W 0.00123053) | 0.681488 ± 0.000504193 (W 0.000914297) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.376789 ± 0.00051449 (W 0.0015553) | 0.681128 ± 0.00243716 (W 0.00114163) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/32`, `svd_values/64`, `svd_values/96`.

### svd_values, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n128/b1` | 0.694789 ± 0.00401773 (W 0.00247717) | 1.19906 ± 0.0115535 (W 0.0164727) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 0.694748 ± 0.00121072 (W 0.00189329) | 1.21018 ± 0.00726025 (W 0.00268161) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n256/b1` | 3.10793 ± 0.0214894 (W 0.0726059) | 7.2385 ± 2.80144 (W 0.612938) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 3.10387 ± 0.0176358 (W 0.0192023) | 7.43722 ± 0.128725 (W 0.00817722) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 14.3524 ± 0.00689475 (W 0.213969) | 30.5923 ± 0.431952 (W 1.74333) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n512/b1 [api-inclusive]` | 14.2166 ± 0.136243 (W 0.268775) | 30.4795 ± 0.198854 (W 0.740514) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/128`, `svd_values/256`, `svd_values/512`.

### svd_values, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/1024x64/b1` | 0.712418 ± 0.0796876 (W 0.00625029) | 1.75189 ± 0.0673739 (W 0.029203) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 0.711428 ± 0.00209668 (W 0.00246499) | 1.70268 ± 0.16165 (W 0.00715059) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 11.8009 ± 0.0814173 (W 0.0782051) | 28.7007 ± 1.28757 (W 0.998789) | - | 🔵 colmat 2.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 11.7703 ± 0.140735 (W 0.669157) | 29.0238 ± 1.14031 (W 0.788824) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024x64`, `svd_values/4096x256`.

### svd_values, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/256x4096/b1` | 14.9631 ± 0.0304592 (W 0.364101) | 31.8375 ± 0.153175 (W 0.343391) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 15.0275 ± 1.54683 (W 0.133495) | 32.0835 ± 0.624798 (W 0.49365) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 0.738097 ± 0.00305799 (W 0.00316608) | 1.72998 ± 0.035443 (W 0.0167926) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1 [api-inclusive]` | 0.742037 ± 0.00108744 (W 0.00260815) | 1.73998 ± 0.10008 (W 0.046725) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/256x4096`, `svd_values/64x1024`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c32, f order</summary>

### svd_thin, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n32/b1` | 0.099767 ± 0.000246847 (W 0.000132363) | 0.114467 ± 0.00104616 (W 0.000738117) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.100427 ± 0.000761256 (W 0.0001656) | 0.114766 ± 0.000366397 (W 0.000145727) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.31813 ± 0.00116323 (W 0.00349482) | 0.448846 ± 0.00433004 (W 0.00408952) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.31952 ± 0.0013927 (W 0.00130336) | 0.450136 ± 0.0013102 (W 0.00356344) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 0.653059 ± 0.000520913 (W 0.0020817) | 1.31696 ± 0.00965528 (W 0.00652527) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 0.65412 ± 0.00237905 (W 0.00271003) | 1.31878 ± 0.00867158 (W 0.0107301) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/32`, `svd_thin/64`, `svd_thin/96`.

### svd_thin, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n128/b1` | 1.12585 ± 0.00201756 (W 0.00249487) | 1.83899 ± 0.011177 (W 0.0209005) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1 [api-inclusive]` | 1.13088 ± 0.00253442 (W 0.00328297) | 1.89148 ± 0.0445046 (W 0.036222) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 4.35173 ± 0.0202049 (W 0.0491202) | 9.77136 ± 0.0112256 (W 0.0722318) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1 [api-inclusive]` | 4.49106 ± 0.0461832 (W 0.076575) | 9.87911 ± 0.0518576 (W 0.0719998) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 18.0631 ± 0.0665759 (W 0.326002) | 40.3887 ± 0.512344 (W 1.38392) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 18.1471 ± 0.134122 (W 0.354818) | 41.204 ± 0.525089 (W 1.44553) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/128`, `svd_thin/256`, `svd_thin/512`.

### svd_thin, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/1024x64/b1` | 0.96254 ± 0.0131895 (W 0.00337346) | 2.1138 ± 0.0466979 (W 0.0214979) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1 [api-inclusive]` | 0.984749 ± 0.00650745 (W 0.0059685) | 2.09416 ± 0.043892 (W 0.0222367) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1` | 15.5208 ± 0.32518 (W 0.585315) | 39.9356 ± 0.567483 (W 0.83606) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 15.2611 ± 0.473373 (W 0.0882733) | 41.2727 ± 0.503661 (W 2.15331) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024x64`, `svd_thin/4096x256`.

### svd_thin, linalg-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/256x4096/b1` | 18.8533 ± 0.0603497 (W 0.169211) | 42.966 ± 0.187892 (W 1.30636) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 19.0887 ± 0.0612674 (W 0.155893) | 44.6293 ± 1.43049 (W 2.56382) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 1.00212 ± 0.00365872 (W 0.00774688) | 2.11801 ± 0.0340216 (W 0.00899584) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1 [api-inclusive]` | 1.02381 ± 0.00124985 (W 0.00484033) | 2.11283 ± 0.024312 (W 0.0150958) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/256x4096`, `svd_thin/64x1024`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c32, f order</summary>

### eigh, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n32/b1` | 0.050338 ± 0.000200101 (W 0.000256736) | 0.069178 ± 0.000556687 (W 0.000147817) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.050948 ± 0.000224515 (W 0.000123884) | 0.069417 ± 0.000114936 (W 0.000184676) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.151416 ± 0.000328075 (W 0.000455632) | 0.264932 ± 0.00282152 (W 0.00168105) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.152635 ± 0.0010243 (W 0.000910498) | 0.267001 ± 0.00089912 (W 0.00172972) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.31433 ± 0.000925851 (W 0.00194581) | 0.62969 ± 0.00472196 (W 0.00507706) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.3173 ± 0.000882495 (W 0.00109003) | 0.631961 ± 0.00319361 (W 0.00393032) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/32`, `eigh/64`, `eigh/96`.

### eigh, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n128/b1` | 0.507444 ± 0.00074501 (W 0.00163586) | 1.25631 ± 0.0067838 (W 0.00801773) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 0.507804 ± 0.0049451 (W 0.00169908) | 1.26054 ± 0.00923504 (W 0.0074705) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 1.63243 ± 0.00550843 (W 0.0042724) | 4.76455 ± 0.12245 (W 0.0910698) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 1.6511 ± 0.00140259 (W 0.00389626) | 4.79355 ± 0.122086 (W 0.102445) | - | 🔵 colmat 2.90× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 6.26131 ± 0.629096 (W 0.0534237) | 17.0283 ± 0.332256 (W 0.862149) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 6.26922 ± 0.0114386 (W 0.0082478) | 17.218 ± 0.0611929 (W 0.100785) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/128`, `eigh/256`, `eigh/512`.

</details>

<details markdown="1">
<summary><code>householder_apply</code>: c32, f order</summary>

### householder_apply, linalg-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.00704 ± 2.88675e-05 (W 9.58123e-05) | 0.009839 ± 9.32577e-05 (W 0.000427654) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.007099 ± 7.01926e-05 (W 0.000140961) | 0.0101 ± 0.000460145 (W 0.000448141) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.019659 ± 0.000572742 (W 0.000359497) | 0.031629 ± 0.000848076 (W 0.00386569) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.019909 ± 0.000337501 (W 0.000272291) | 0.029809 ± 0.00159258 (W 0.00302286) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.034618 ± 0.000571656 (W 0.00111415) | 0.079597 ± 0.00524159 (W 0.00380874) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.033639 ± 0.000342199 (W 0.000512865) | 0.076708 ± 0.00441979 (W 0.00263046) | - | 🔵 colmat 2.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `householder_apply/32`, `householder_apply/64`, `householder_apply/96`.

### householder_apply, linalg-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.049499 ± 0.000223451 (W 0.000761442) | 0.126576 ± 0.00328215 (W 0.00887071) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.049709 ± 0.000202724 (W 0.00121319) | 0.124836 ± 0.00738411 (W 0.00757307) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.190064 ± 0.00187855 (W 0.00113988) | 0.577441 ± 0.0154158 (W 0.0402414) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.189734 ± 0.00155734 (W 0.146688) | 0.567622 ± 0.0109604 (W 0.0265499) | - | 🔵 colmat 2.99× faster than `faer` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.23211 ± 0.212696 (W 0.24344) | 1.71737 ± 0.0650759 (W 0.0650074) | - | 🔵 colmat 1.39× faster than `faer` (marginal: spread 0.87 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.38907 ± 0.00180325 (W 0.118898) | 1.74567 ± 0.0149002 (W 0.0502471) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `householder_apply/128`, `householder_apply/256`, `householder_apply/512`.

### householder_apply, linalg-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.082378 ± 0.00842402 (W 0.00958481) | 0.143536 ± 0.0039538 (W 0.00466054) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.079277 ± 0.00700945 (W 0.00090432) | 0.141596 ± 0.00237015 (W 0.00372234) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 2.39279 ± 0.0513404 (W 0.22739) | 4.34692 ± 0.10908 (W 0.365528) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 2.39304 ± 0.105701 (W 0.149097) | 4.26577 ± 0.0396211 (W 0.543257) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- harness commit: `3efdd4cd1643c3cd96100d71d8921a7d98877744`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `f7dbd45eadc05dc09be24f07822ecbabe7c2cc40b28f87a52c5adda6ce350c5c`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/small-mkl/extern/upstream-faer --label evo2-small-mkl-j8572 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-small,linalg-mid,gemm-small,linalg-tall,linalg-wide,gemm-mid,gemm-tall,gemm-wide --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261228T041806Z-evo2-small-mkl-j8572/`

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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 32 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2948063.55 kHz, median 2971020.0 kHz; max 56.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (24 cell(s), 13372 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-wide-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (702 sample(s) across 18 cell(s); recorded; run kept).**
</details>

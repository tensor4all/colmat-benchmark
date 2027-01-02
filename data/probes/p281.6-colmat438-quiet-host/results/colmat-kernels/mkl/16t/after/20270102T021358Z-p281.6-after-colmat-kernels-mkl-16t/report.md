# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2027-01-02T02:20:07.650375Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.97%, worst 369.27% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 73 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 1.77%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 2.64575e-05 (W 1.67332e-05) | 0.005249 ± 0.000380036 (W 0.00030469) | 0.00526 ± 0.000300721 (W 0.000264064) | 🔵 colmat 3.72× faster than `faer` | 🔵 colmat 3.73× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00313 ± 0.000144684 (W 0.000257591) | 0.00667 ± 0.000141892 (W 0.000554477) | 0.00775 ± 0.000442982 (W 0.000314713) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00578 ± 1.1547e-05 (W 9.20228e-05) | 0.010249 ± 0.000811258 (W 0.000432464) | 0.00932 ± 0.000140962 (W 0.00029225) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00801 ± 4.50925e-05 (W 0.000251733) | 0.014739 ± 0.000374032 (W 0.000567079) | 0.017839 ± 0.000147309 (W 0.000320342) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.015559 ± 0.000204769 (W 0.000285514) | 0.021259 ± 8.96679e-05 (W 0.000323809) | 0.032529 ± 0.000448367 (W 0.000373805) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030369 ± 0.000144684 (W 0.000228626) | 0.349169 ± 0.00347823 (W 0.00408055) | 0.070857 ± 0.000352392 (W 0.00102708) | 🔵 colmat 11.50× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.089137 ± 0.000265016 (W 0.000363359) | 0.491364 ± 0.00286076 (W 0.00424217) | 0.189264 ± 0.000475009 (W 0.00129914) | 🔵 colmat 5.51× faster than `faer` | 🔵 colmat 2.12× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.487024 ± 0.00134602 (W 0.005127) | 0.794335 ± 0.00949965 (W 0.0152968) | 0.542772 ± 0.00227873 (W 0.0034273) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.32353 ± 0.0338403 (W 0.0359158) | 1.93751 ± 0.00489785 (W 0.0586849) | 1.35963 ± 0.116065 (W 0.00397613) | 🔵 colmat 1.46× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.037399 ± 0.000674117 (W 0.000531761) | 0.208424 ± 0.0111973 (W 0.00580527) | 0.127906 ± 0.000125033 (W 0.00156283) | 🔵 colmat 5.57× faster than `faer` | 🔵 colmat 3.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.071888 ± 0.00141865 (W 0.00117366) | 0.150045 ± 0.00221929 (W 0.00314043) | 0.129106 ± 0.00626629 (W 0.00128064) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.037788 ± 0.000433198 (W 0.000699331) | 0.159645 ± 0.00404206 (W 0.0166419) | 0.094167 ± 0.00062426 (W 0.000231409) | 🔵 colmat 4.22× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.035459 ± 0.00203757 (W 0.00178946) | 0.049368 ± 0.00185001 (W 0.00195023) | 0.086607 ± 0.0017486 (W 0.00113888) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00141 ± 1.73205e-05 (W 1.58114e-05) | 0.00498 ± 0.00012434 (W 0.00031562) | 0.005689 ± 0.000211204 (W 0.00027589) | 🔵 colmat 3.53× faster than `faer` | 🔵 colmat 4.03× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00314 ± 2.88675e-05 (W 6.1247e-05) | 0.00675 ± 0.000221886 (W 0.000758044) | 0.007929 ± 0.000344756 (W 0.000408613) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 2.53× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00579 ± 0.00016792 (W 0.00014469) | 0.012029 ± 0.00017407 (W 0.000622367) | 0.0095 ± 0.000314325 (W 0.000294914) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007919 ± 0.000138264 (W 0.000101249) | 0.01531 ± 0.000196977 (W 0.000592387) | 0.01774 ± 0.000227156 (W 0.000406409) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 2.24× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.01494 ± 0.000141799 (W 0.000154946) | 0.021939 ± 0.000240438 (W 0.000523595) | 0.032619 ± 0.000173877 (W 0.000266983) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.030239 ± 0.000314696 (W 0.000102323) | 0.344689 ± 0.000799937 (W 0.00635285) | 0.071958 ± 0.000205183 (W 0.000335889) | 🔵 colmat 11.40× faster than `faer` | 🔵 colmat 2.38× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.087107 ± 8.88819e-05 (W 0.000342763) | 0.491684 ± 0.0303374 (W 0.0107171) | 0.189754 ± 0.00031241 (W 0.00135187) | 🔵 colmat 5.64× faster than `faer` | 🔵 colmat 2.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.486755 ± 0.000799937 (W 0.0030255) | 0.784936 ± 0.0137662 (W 0.0297286) | 0.525893 ± 0.00837016 (W 0.00182971) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.35406 ± 0.041053 (W 0.0277888) | 1.93889 ± 0.00731221 (W 0.00755258) | 1.36172 ± 0.000719093 (W 0.00249163) | 🔵 colmat 1.43× faster than `faer` | · | `!` between-start range over 5% |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.028589 ± 0.000230072 (W 0.000272085) | 0.081847 ± 0.00195155 (W 0.0028861) | 0.128326 ± 0.000384231 (W 0.001833) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 4.49× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.077088 ± 0.00108006 (W 0.00224921) | 0.196134 ± 0.00348485 (W 0.0139853) | 0.126536 ± 0.00131154 (W 0.00287148) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.036029 ± 0.000520513 (W 0.000380749) | 0.048698 ± 0.00119836 (W 0.00127288) | 0.087037 ± 0.000253246 (W 0.00109864) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.037479 ± 0.000309246 (W 0.00229285) | 0.160085 ± 0.0030675 (W 0.0126446) | 0.094437 ± 0.000527352 (W 0.000898415) | 🔵 colmat 4.27× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00223 ± 8.14453e-05 (W 4.469e-05) | 0.0033 ± 2.08167e-05 (W 3.11448e-05) | 0.01153 ± 0.000475079 (W 0.000643317) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 5.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00581 ± 0 (W 8.03194e-05) | 0.013 ± 0.000249754 (W 0.000786404) | 0.012049 ± 0.000361387 (W 0.000358404) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00956 ± 0.000159145 (W 0.000219215) | 0.01743 ± 0.000389744 (W 0.000491581) | 0.02185 ± 0.000265419 (W 0.000379903) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.016369 ± 0.000208567 (W 0.000178035) | 0.02209 ± 0.000307523 (W 0.000788577) | 0.045238 ± 0.000651639 (W 0.0011082) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.045469 ± 0.000247049 (W 0.000251238) | 0.057488 ± 0.000386355 (W 0.000502563) | 0.121027 ± 0.000281479 (W 0.00145233) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 2.66× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.101567 ± 0.000523298 (W 0.00027365) | 0.401957 ± 0.000404904 (W 0.00347741) | 0.283361 ± 0.00236373 (W 0.00151475) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.660749 ± 0.0248548 (W 0.00422657) | 0.931821 ± 0.00733608 (W 0.00629516) | 0.869113 ± 0.00088231 (W 0.0020403) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 1.16562 ± 0.00231341 (W 0.00725737) | 1.35038 ± 0.118899 (W 0.0906043) | 1.98462 ± 0.00935975 (W 0.00676404) | · | 🔵 colmat 1.70× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.20766 ± 0.0676462 (W 0.0245436) | 3.10626 ± 0.0168195 (W 0.0623935) | 6.5716 ± 0.00944494 (W 0.0256359) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.110896 ± 0.000670099 (W 0.000417811) | 0.31376 ± 0.0032247 (W 0.00377572) | 0.468285 ± 0.00102137 (W 0.00272093) | 🔵 colmat 2.83× faster than `faer` | 🔵 colmat 4.22× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.138896 ± 0.000655284 (W 0.00251293) | 0.269962 ± 0.00241573 (W 0.00161139) | 0.428077 ± 0.00279054 (W 0.00340373) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 3.08× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.099527 ± 0.000639062 (W 0.00107171) | 0.256422 ± 0.00545055 (W 0.00941126) | 0.365829 ± 0.000224916 (W 0.00141017) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 3.68× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.101027 ± 0.000220303 (W 0.00116129) | 0.117026 ± 0.00117205 (W 0.00177563) | 0.454925 ± 0.00298838 (W 0.00485734) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 4.50× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00225 ± 7.37111e-05 (W 4.91935e-05) | 0.00331 ± 1e-05 (W 2.70037e-05) | 0.01227 ± 0.000571664 (W 0.000960935) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 5.45× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00606 ± 5.2915e-05 (W 0.000137968) | 0.0128 ± 0.000764221 (W 0.000459212) | 0.01244 ± 0.000204598 (W 0.00199011) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 2.05× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00902 ± 0.000224796 (W 0.000164239) | 0.01683 ± 0.000455785 (W 0.000939573) | 0.022229 ± 5.0797e-05 (W 0.000555582) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01637 ± 0.000106819 (W 0.000130925) | 0.021949 ± 0.000221428 (W 0.000337461) | 0.044488 ± 0.00021251 (W 0.000693374) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.043898 ± 0.000184636 (W 0.000231934) | 0.057138 ± 0.000812794 (W 0.0018965) | 0.120626 ± 0.00082803 (W 0.000545271) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.099627 ± 0.000614945 (W 0.000332623) | 0.401077 ± 0.00739367 (W 0.0168721) | 0.29384 ± 0.000724831 (W 0.00175159) | 🔵 colmat 4.03× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.660159 ± 0.00707231 (W 0.0203136) | 0.93512 ± 0.00536051 (W 0.0159688) | 0.872453 ± 0.00191093 (W 0.00357322) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.16297 ± 0.00582482 (W 0.0320349) | 1.29317 ± 0.112893 (W 0.106792) | 2.05588 ± 0.00544681 (W 0.0128443) | · | 🔵 colmat 1.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.22454 ± 0.0845435 (W 0.0662988) | 3.1738 ± 0.00720342 (W 0.0617558) | 6.6165 ± 0.130392 (W 0.14918) | · | 🔵 colmat 2.05× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.102547 ± 0.00130988 (W 0.000735618) | 1.85364 ± 0.0452751 (W 0.0784737) | 1.59917 ± 0.0824954 (W 0.130344) | 🔵 colmat 18.08× faster than `faer` | 🔵 colmat 15.59× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.149415 ± 0.00177925 (W 0.00284844) | 0.333129 ± 0.000269964 (W 0.00805595) | 0.513594 ± 0.0143586 (W 0.00704412) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.100857 ± 0.000225019 (W 0.00131606) | 0.117826 ± 0.0016087 (W 0.00209683) | 0.457306 ± 0.00500833 (W 0.0125647) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.53× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099387 ± 0.00019 (W 0.000999252) | 0.253372 ± 0.00739957 (W 0.00680093) | 0.366249 ± 0.0019443 (W 0.00167333) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00063 ± 0 (W 3.78153e-05) | 0.00541 ± 0.000482473 (W 0.00136325) | 0.005039 ± 0.000262355 (W 0.000188245) | 🔵 colmat 8.59× faster than `faer` | 🔵 colmat 8.00× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00261 ± 0.000112398 (W 0.000162696) | 0.00527 ± 0.000378197 (W 0.000546449) | 0.00587 ± 0.000423805 (W 0.000248208) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.004529 ± 3.59212e-05 (W 4.74046e-05) | 0.007409 ± 0.000129384 (W 0.000384284) | 0.00856 ± 0.000248697 (W 0.000389088) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.89× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00721 ± 0.000229129 (W 0.000171852) | 0.0094 ± 0.0003177 (W 0.00038222) | 0.012219 ± 8.55005e-05 (W 0.00047404) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.69× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.009239 ± 0.000270519 (W 0.00021154) | 0.02023 ± 0.000974827 (W 0.000743121) | 0.025849 ± 0.000533135 (W 0.000679881) | 🔵 colmat 2.19× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.018419 ± 0.000437295 (W 0.000251391) | 0.394857 ± 0.00125731 (W 0.00511483) | 0.050408 ± 4.59021e-05 (W 0.000758201) | 🔵 colmat 21.44× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.045968 ± 0.000180777 (W 0.000114792) | 0.644219 ± 0.00614092 (W 0.0373441) | 0.124876 ± 0.00143959 (W 0.0109558) | 🔵 colmat 14.01× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105317 ± 0.000359073 (W 0.00025186) | 0.740236 ± 0.121563 (W 0.162374) | 0.29481 ± 0.00311837 (W 0.00429865) | 🔵 colmat 7.03× faster than `faer` | 🔵 colmat 2.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.674668 ± 0.00168455 (W 0.00502595) | 1.1528 ± 0.00193478 (W 0.0108786) | 0.886432 ± 0.00335831 (W 0.0052837) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.031619 ± 0.00011547 (W 0.000438497) | 0.197744 ± 0.00458782 (W 0.00281645) | 0.080887 ± 0.000751066 (W 0.00103863) | 🔵 colmat 6.25× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.053389 ± 0.000312698 (W 0.000126911) | 0.084197 ± 0.0192656 (W 0.0026123) | 0.092837 ± 0.00057709 (W 0.00367051) | · | 🔵 colmat 1.74× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.019849 ± 0.000129988 (W 0.000521122) | 0.083678 ± 0.000325065 (W 0.00172466) | 0.079827 ± 0.169515 (W 0.00597017) | 🔵 colmat 4.22× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.023309 ± 0.000155886 (W 0.000219386) | 0.027749 ± 0.000320364 (W 0.00179313) | 0.095427 ± 0.00306014 (W 0.00217055) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 4.09× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00065 ± 1e-05 (W 3.39116e-05) | 0.00489 ± 0.000309892 (W 0.000574691) | 0.00531 ± 0.000233103 (W 0.000279857) | 🔵 colmat 7.52× faster than `faer` | 🔵 colmat 8.17× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00241 ± 5.50757e-05 (W 7.53658e-05) | 0.00534 ± 0.000275712 (W 0.000567051) | 0.00581 ± 0.000477214 (W 0.000271288) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00329 ± 2.13776e-05 (W 4.76445e-05) | 0.00711 ± 0.000304631 (W 0.000473097) | 0.00873 ± 3.17857e-05 (W 0.000264455) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00582 ± 0.000287112 (W 0.000223913) | 0.010559 ± 0.000452832 (W 0.0005344) | 0.01203 ± 0.000231128 (W 0.00029989) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.07× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.008999 ± 0.0001006 (W 6.24924e-05) | 0.019999 ± 0.000711962 (W 0.000714813) | 0.025509 ± 0.00109515 (W 0.000400624) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.016939 ± 0.000231042 (W 0.000272803) | 0.395637 ± 0.0033736 (W 0.0297831) | 0.050878 ± 0.000605426 (W 0.00175402) | 🔵 colmat 23.36× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/384x384x384/b1` | 0.044639 ± 0.000241951 (W 0.000336801) | 0.64189 ± 0.00733569 (W 0.0340514) | 0.124156 ± 0.000772679 (W 0.00131485) | 🔵 colmat 14.38× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.105267 ± 7.50555e-05 (W 0.000359096) | 0.801544 ± 0.154948 (W 0.0919382) | 0.29795 ± 0.00106703 (W 0.00161369) | 🔵 colmat 7.61× faster than `faer` | 🔵 colmat 2.83× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.673699 ± 0.00155194 (W 0.00280865) | 1.1596 ± 0.024927 (W 0.0727912) | 0.888762 ± 0.00162211 (W 0.00606169) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.027189 ± 5.03322e-05 (W 0.000224874) | 0.478154 ± 0.0314985 (W 0.016948) | 0.175154 ± 0.001576 (W 0.0013328) | 🔵 colmat 17.59× faster than `faer` | 🔵 colmat 6.44× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.057618 ± 0.00321653 (W 0.000648374) | 0.071018 ± 0.003672 (W 0.00363475) | 0.164315 ± 0.00790729 (W 0.00731765) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.02349 ± 2.28108e-05 (W 0.000342935) | 0.027659 ± 0.000536731 (W 0.00141098) | 0.093477 ± 0.00491817 (W 0.00174303) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 3.98× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.01937 ± 0.00102242 (W 0.000404173) | 0.082417 ± 0.000904231 (W 0.00159976) | 0.076087 ± 0.00152084 (W 0.00305581) | 🔵 colmat 4.25× faster than `faer` | 🔵 colmat 3.93× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00203 ± 2e-05 (W 1.48324e-05) | 0.00527 ± 0.000260576 (W 0.000548614) | 0.005379 ± 0.000274567 (W 0.000275723) | 🔵 colmat 2.60× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00477 ± 3.25115e-05 (W 3.78153e-05) | 0.00945 ± 0.000261534 (W 0.000410597) | 0.008579 ± 0.000216773 (W 0.000268189) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00976 ± 0.000180362 (W 0.000170673) | 0.017129 ± 0.000345558 (W 0.00066489) | 0.015269 ± 0.000472102 (W 0.000406322) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01037 ± 0.000116762 (W 0.000119872) | 0.021499 ± 0.000375016 (W 0.00044733) | 0.027289 ± 0.000221353 (W 0.000545508) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 2.63× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.024539 ± 0.000177858 (W 9.2358e-05) | 0.030579 ± 0.000146936 (W 0.000447973) | 0.062968 ± 0.000117189 (W 0.00120948) | 🔵 colmat 1.25× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052058 ± 0.000121985 (W 0.000241185) | 0.353179 ± 0.00260292 (W 0.0058045) | 0.147696 ± 0.000385396 (W 0.00148849) | 🔵 colmat 6.78× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.161175 ± 0.000465439 (W 0.000938973) | 0.553582 ± 0.000955528 (W 0.00412326) | 0.435995 ± 0.0012155 (W 0.00315991) | 🔵 colmat 3.43× faster than `faer` | 🔵 colmat 2.71× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.668608 ± 0.00220264 (W 0.00561973) | 0.968529 ± 0.00165929 (W 0.00497861) | 1.00637 ± 0.0020867 (W 0.00266571) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94408 ± 0.00468126 (W 0.0357345) | 2.51438 ± 0.00543811 (W 0.00738375) | 3.32598 ± 0.00762124 (W 0.0114754) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.064078 ± 0.000138564 (W 0.000320827) | 0.3071 ± 0.0190039 (W 0.0047727) | 0.231263 ± 0.00169738 (W 0.00152653) | 🔵 colmat 4.79× faster than `faer` | 🔵 colmat 3.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.072197 ± 0.000644435 (W 0.00112157) | 0.153846 ± 0.00137607 (W 0.00374104) | 0.199074 ± 0.00729513 (W 0.00772666) | 🔵 colmat 2.13× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.053869 ± 0.000235394 (W 0.000197267) | 0.177455 ± 0.000347535 (W 0.0134333) | 0.185165 ± 0.000739297 (W 0.00124535) | 🔵 colmat 3.29× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052899 ± 0.000200276 (W 0.000256627) | 0.063918 ± 0.00191126 (W 0.00189291) | 0.238993 ± 0.00140434 (W 0.00352756) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 4.52× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00175 ± 5.7735e-06 (W 7.04642e-05) | 0.00509 ± 0.000369098 (W 0.000360442) | 0.00567 ± 0.000165227 (W 0.000195021) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 3.24× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.003659 ± 4.03361e-05 (W 2.72617e-05) | 0.009759 ± 0.000324916 (W 0.000547131) | 0.008279 ± 0.000115052 (W 0.000274011) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.006939 ± 0.000142339 (W 0.000146257) | 0.017269 ± 0.000274287 (W 0.00054658) | 0.015279 ± 0.00020656 (W 0.000343215) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 2.20× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01012 ± 0.00012108 (W 0.000109445) | 0.020739 ± 0.000570117 (W 0.000837664) | 0.027219 ± 0.000468081 (W 0.00059399) | 🔵 colmat 2.05× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02383 ± 0.000198578 (W 0.000105694) | 0.030949 ± 0.000228108 (W 0.000327536) | 0.062938 ± 0.000575007 (W 0.000606201) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052118 ± 8.5049e-05 (W 0.000210998) | 0.353709 ± 0.00229602 (W 0.00509411) | 0.148046 ± 0.000357039 (W 0.0011836) | 🔵 colmat 6.79× faster than `faer` | 🔵 colmat 2.84× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.158265 ± 0.000219621 (W 0.00153736) | 0.552892 ± 0.000754546 (W 0.00515204) | 0.435836 ± 0.00151117 (W 0.0045063) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.672159 ± 0.000922724 (W 0.0312827) | 0.968029 ± 0.00563898 (W 0.0175936) | 1.02976 ± 0.000759228 (W 0.00173957) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.94799 ± 0.00806944 (W 0.00946672) | 2.51265 ± 0.00757017 (W 0.0379065) | 3.32863 ± 0.00596344 (W 0.011913) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.71× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.059918 ± 0.000130193 (W 0.000490561) | 0.977119 ± 0.031504 (W 0.0771466) | 0.342889 ± 0.000810987 (W 0.0016888) | 🔵 colmat 16.31× faster than `faer` | 🔵 colmat 5.72× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.075688 ± 0.000652712 (W 0.00242518) | 0.192334 ± 0.0026382 (W 0.00723568) | 0.290481 ± 0.00269121 (W 0.0104483) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.052748 ± 0.000137588 (W 0.000253492) | 0.061528 ± 0.00225492 (W 0.000637058) | 0.239532 ± 0.00758634 (W 0.00954442) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 4.54× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.053978 ± 0.000357957 (W 0.0002705) | 0.177205 ± 0.000450533 (W 0.0131084) | 0.185834 ± 0.000471487 (W 0.00108456) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 3.44× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `b03651e2f9b310bfa3c4a0ea453de544ad9d5ce18c7f91307d22650c80f7e781`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout ~/work/p281.6/after --upstream ~/work/p281.6/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 16 --reps 5 --aa 3 --prime-ms 250 --label p281.6-after-colmat-kernels-mkl-16t --job-id 10949 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20270102T021358Z-p281.6-after-colmat-kernels-mkl-16t/`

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
  - 16T: min 2000000 kHz, mean 2933620.879 kHz, median 2971615.5 kHz; max 55.875 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (12 cell(s), 1160 sample(s))  **WARNING: run0-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-tall-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (88 sample(s) across 7 cell(s); recorded; run kept).**
</details>

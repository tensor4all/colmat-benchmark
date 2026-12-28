# `colmat-kernels` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T17:12:51.622280Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.02%, worst 98.78% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 43 of 312 engine cells exceed 5% and carry `!`; median within-process relative SD 0.84%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0009 ± 2.64575e-05 (W 1.48324e-05) | 0.00225 ± 2.64575e-05 (W 0.000145842) | 0.00332 ± 2.08167e-05 (W 9.25743e-05) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00171 ± 3.60555e-05 (W 4.28859e-05) | 0.0047 ± 6.80686e-05 (W 0.000196856) | 0.006439 ± 0.00018523 (W 9.15052e-05) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00354 ± 6.4291e-05 (W 5.33029e-05) | 0.00949 ± 0.000108721 (W 0.00012775) | 0.009519 ± 4.90951e-05 (W 0.000100121) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.69× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00748 ± 0.000136504 (W 6.11817e-05) | 0.069808 ± 0.0149672 (W 0.0121757) | 0.02056 ± 5.5109e-05 (W 0.000104972) | 🔵 colmat 9.33× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.02097 ± 2.62742e-05 (W 5.02812e-05) | 0.121626 ± 0.00301957 (W 0.00511118) | 0.049368 ± 0.000243859 (W 0.000128671) | 🔵 colmat 5.80× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.052538 ± 0.000545069 (W 0.00113023) | 0.151185 ± 0.00216892 (W 0.0306638) | 0.121596 ± 0.000214554 (W 0.000644577) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 2.31× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.160825 ± 0.000444672 (W 0.00106535) | 0.242172 ± 0.00235211 (W 0.00367892) | 0.344779 ± 0.000326548 (W 0.00112046) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.419347 ± 0.000864079 (W 0.0036939) | 0.468715 ± 0.00403692 (W 0.00670337) | 1.23592 ± 0.0338996 (W 0.0220311) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.95× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.34058 ± 0.00486688 (W 0.00365411) | 1.34635 ± 0.00173667 (W 0.00863059) | 2.67792 ± 0.00390507 (W 0.0269303) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.068828 ± 0.00021 (W 0.000549287) | 0.188514 ± 0.000297714 (W 0.00129001) | 0.154925 ± 0.000400375 (W 0.000992184) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.137796 ± 0.000133593 (W 0.0134286) | 0.141456 ± 0.000316118 (W 0.00141807) | 0.245252 ± 0.000216564 (W 0.0253933) | · | 🔵 colmat 1.78× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.049818 ± 8.77895e-05 (W 0.000112198) | 0.094617 ± 0.00184301 (W 0.0055807) | 0.138505 ± 0.000210832 (W 0.000757664) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.78× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.052768 ± 0.000453321 (W 0.000180317) | 0.075528 ± 0.00019099 (W 0.000378682) | 0.120696 ± 0.00080699 (W 0.000983117) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00092 ± 3.60555e-05 (W 2.28035e-05) | 0.00235 ± 0.000141539 (W 0.000133915) | 0.003299 ± 4.20357e-05 (W 0.000108325) | 🔵 colmat 2.55× faster than `faer` | 🔵 colmat 3.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00176 ± 2.64575e-05 (W 2.58844e-05) | 0.00451 ± 0.000155885 (W 9.28181e-05) | 0.00663 ± 0.000187705 (W 0.000113407) | 🔵 colmat 2.56× faster than `faer` | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00347 ± 2.3094e-05 (W 6.09852e-05) | 0.0096 ± 0.000155597 (W 0.000116779) | 0.00953 ± 4.45758e-05 (W 6.76557e-05) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.75× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.007939 ± 4.09919e-05 (W 3.46309e-05) | 0.041588 ± 0.0168845 (W 0.0168879) | 0.02059 ± 6.71342e-05 (W 0.000113513) | 🔵 colmat 5.24× faster than `faer` (marginal: spread 0.90 of the difference) | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.022559 ± 9.16515e-05 (W 5.89602e-05) | 0.120576 ± 0.0015478 (W 0.0208581) | 0.049448 ± 0.000129732 (W 6.47094e-05) | 🔵 colmat 5.34× faster than `faer` | 🔵 colmat 2.19× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.051568 ± 0.000307896 (W 0.000316443) | 0.149255 ± 0.0363198 (W 0.00734162) | 0.122306 ± 0.000658483 (W 0.000711182) | 🔵 colmat 2.89× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 2.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.167905 ± 0.00272409 (W 0.00082211) | 0.244202 ± 0.000740444 (W 0.00521587) | 0.346109 ± 0.000470142 (W 0.00172165) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.06× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.418106 ± 0.0014556 (W 0.00507998) | 0.475355 ± 0.00645387 (W 0.0101364) | 1.2611 ± 0.0156977 (W 0.00288243) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.02× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 1.34316 ± 0.00355534 (W 0.00795693) | 1.33988 ± 0.00582999 (W 0.00965533) | 2.6878 ± 0.000925576 (W 0.00254197) | · | 🔵 colmat 2.00× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.052318 ± 0.000151725 (W 0.000116612) | 0.740556 ± 0.00710985 (W 0.0146123) | 0.222323 ± 0.00212754 (W 0.00107069) | 🔵 colmat 14.15× faster than `faer` | 🔵 colmat 4.25× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.139036 ± 0.00564099 (W 0.00174673) | 0.146315 ± 0.0122903 (W 0.00117578) | 0.248402 ± 0.000295014 (W 0.0034631) | · | 🔵 colmat 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.052858 ± 1.52753e-05 (W 0.000121775) | 0.075487 ± 0.000210072 (W 0.000652664) | 0.120646 ± 0.000811873 (W 0.00162488) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.049999 ± 6.18897e-05 (W 0.000154516) | 0.095297 ± 0.00149891 (W 0.00161987) | 0.138476 ± 0.000130577 (W 0.000646389) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 2.77× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.0014 ± 1.52753e-05 (W 4.01522e-05) | 0.00326 ± 1.48436e-05 (W 3.04171e-05) | 0.010049 ± 0.000384231 (W 0.000538347) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 7.18× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00433 ± 2.64575e-05 (W 5.11097e-05) | 0.01042 ± 0.000101195 (W 0.000162773) | 0.010699 ± 4.33628e-05 (W 0.000639356) | 🔵 colmat 2.41× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.010999 ± 1.12694e-05 (W 3.93611e-05) | 0.01488 ± 6.55769e-05 (W 7.05642e-05) | 0.028609 ± 5.85947e-05 (W 0.000316038) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.025229 ± 3.78594e-05 (W 9.74679e-05) | 0.065778 ± 0.00747926 (W 0.00621974) | 0.063348 ± 0.00043465 (W 0.000565995) | 🔵 colmat 2.61× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.077888 ± 0.000390257 (W 0.00012955) | 0.115577 ± 0.000552114 (W 0.00155348) | 0.197703 ± 0.000477787 (W 0.00181478) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.187214 ± 0.000753193 (W 0.000805748) | 0.218473 ± 0.00302674 (W 0.00525228) | 0.470145 ± 0.00243006 (W 0.0014209) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63327 ± 0.0033258 (W 0.00224638) | 0.63089 ± 0.00443688 (W 0.00633394) | 1.48977 ± 0.0044627 (W 0.00324756) | · | 🔵 colmat 2.35× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.50023 ± 0.00177896 (W 0.00375204) | 1.49489 ± 0.00147196 (W 0.00338286) | 3.47699 ± 0.0032299 (W 0.0110392) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.02767 ± 0.00194892 (W 0.00598454) | 5.02391 ± 0.00270484 (W 0.00853336) | 11.8765 ± 0.00959039 (W 0.0279009) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.222393 ± 0.00340576 (W 0.00059534) | 0.290681 ± 0.00106981 (W 0.00168432) | 0.538522 ± 0.00845693 (W 0.00179057) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31341 ± 0.0231002 (W 0.0182693) | 0.288661 ± 0.0122113 (W 0.00213461) | 0.706198 ± 0.00015695 (W 0.00120564) | · | 🔵 colmat 2.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.188194 ± 0.000967178 (W 0.000982609) | 0.230993 ± 0.0163601 (W 0.00901868) | 0.483775 ± 0.00160178 (W 0.00148206) | 🔵 colmat 1.23× faster than `faer` (marginal: spread 0.76 of the difference) | 🔵 colmat 2.57× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.197793 ± 0.00104847 (W 0.00105625) | 0.201473 ± 0.00092957 (W 0.00117627) | 0.533083 ± 0.00367494 (W 0.0064417) | · | 🔵 colmat 2.70× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00132 ± 3.4641e-05 (W 3.11448e-05) | 0.00326 ± 2.08167e-05 (W 2.28035e-05) | 0.00976 ± 0.000341174 (W 0.000366702) | 🔵 colmat 2.47× faster than `faer` | 🔵 colmat 7.39× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00416 ± 4.6188e-05 (W 4.15933e-05) | 0.01049 ± 8.5049e-05 (W 0.00017795) | 0.01057 ± 7.02377e-05 (W 0.000160307) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.01116 ± 4.10731e-05 (W 5.3873e-05) | 0.01494 ± 0.000144084 (W 0.000222929) | 0.028559 ± 4.93288e-05 (W 0.000297153) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.02463 ± 0.000119528 (W 6.65297e-05) | 0.063518 ± 0.00287889 (W 0.00743654) | 0.064187 ± 0.000155597 (W 0.000576168) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.080377 ± 0.000319954 (W 0.000226672) | 0.116966 ± 0.00130179 (W 0.00334394) | 0.196903 ± 0.000881344 (W 0.00231315) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/256x256x256/b1` | 0.198204 ± 0.00113006 (W 0.000961366) | 0.221783 ± 0.00359113 (W 0.00401376) | 0.486474 ± 0.000841659 (W 0.00167734) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` |  |
| `gemm/384x384x384/b1` | 0.63214 ± 0.00134815 (W 0.00288774) | 0.63133 ± 0.000518813 (W 0.00467615) | 1.49812 ± 0.00303457 (W 0.00685942) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 1.4986 ± 0.00268817 (W 0.00299459) | 1.49427 ± 0.00369265 (W 0.004745) | 3.58056 ± 0.00452016 (W 0.0122372) | · | 🔵 colmat 2.39× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 5.02574 ± 0.00918875 (W 0.00589165) | 5.02077 ± 0.00934676 (W 0.00650961) | 11.8817 ± 0.031539 (W 0.0114103) | · | 🔵 colmat 2.36× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.187954 ± 0.000285365 (W 0.000961442) | 1.58882 ± 0.00689657 (W 0.0220708) | 6.664 ± 0.00695576 (W 0.0110582) | 🔵 colmat 8.45× faster than `faer` | 🔵 colmat 35.46× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.31649 ± 0.000976298 (W 0.0029435) | 0.323659 ± 0.000750355 (W 0.00317586) | 0.697828 ± 0.013546 (W 0.00868944) | · | 🔵 colmat 2.20× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.196324 ± 0.000457967 (W 0.00107572) | 0.200713 ± 0.000750822 (W 0.000841605) | 0.567082 ± 0.00546889 (W 0.00617023) | · | 🔵 colmat 2.89× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.188114 ± 0.00068413 (W 0.000883261) | 0.241342 ± 0.00520682 (W 0.015207) | 0.480785 ± 0.000630006 (W 0.00171227) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00062 ± 1.52753e-05 (W 4.08656e-05) | 0.00207 ± 3.21455e-05 (W 0.000163156) | 0.00266 ± 0.000155027 (W 5.67908e-05) | 🔵 colmat 3.34× faster than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00157 ± 5.85947e-05 (W 4.72673e-05) | 0.00298 ± 4.16333e-05 (W 0.000217071) | 0.00367 ± 2.3094e-05 (W 0.000126243) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00299 ± 3.56417e-05 (W 8.20256e-05) | 0.00492 ± 0.000198578 (W 0.000102089) | 0.00688 ± 2.64575e-05 (W 4.9982e-05) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 2.30× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.004869 ± 0.000189078 (W 8.19524e-05) | 0.045039 ± 0.000864408 (W 0.00731077) | 0.010489 ± 6.55744e-05 (W 9.71149e-05) | 🔵 colmat 9.25× faster than `faer` | 🔵 colmat 2.15× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011379 ± 5.13842e-05 (W 4.25594e-05) | 0.155746 ± 0.0401266 (W 0.0400241) | 0.028659 ± 0.000232057 (W 0.000446173) | 🔵 colmat 13.69× faster than `faer` | 🔵 colmat 2.52× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.025309 ± 0.000132288 (W 7.14507e-05) | 0.104536 ± 0.0555276 (W 0.0445444) | 0.062108 ± 0.000245153 (W 0.000355992) | · | 🔵 colmat 2.45× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.079977 ± 0.000224982 (W 0.0001325) | 0.275021 ± 0.00253674 (W 0.058383) | 0.196814 ± 0.00051329 (W 0.00149939) | 🔵 colmat 3.44× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.198083 ± 0.000601033 (W 0.00111527) | 0.395177 ± 0.0055102 (W 0.0682806) | 0.461215 ± 0.000846542 (W 0.00132134) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 2.33× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 0.686138 ± 0.00174334 (W 0.00179944) | 0.807484 ± 0.00250144 (W 0.00491654) | 1.48362 ± 0.00354482 (W 0.00282144) | 🔵 colmat 1.18× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.036069 ± 0.000310859 (W 0.000166142) | 0.179915 ± 0.000928772 (W 0.00164415) | 0.082267 ± 0.000320219 (W 0.00103616) | 🔵 colmat 4.99× faster than `faer` | 🔵 colmat 2.28× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.026589 ± 0.000308923 (W 0.000143824) | 0.058428 ± 0.000372872 (W 0.00253953) | 0.074728 ± 0.000425793 (W 0.00112816) | 🔵 colmat 2.20× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.024399 ± 0.000239653 (W 8.49718e-05) | 0.047848 ± 0.000681733 (W 0.00153181) | 0.080098 ± 8.02517e-05 (W 0.000337535) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.027509 ± 0.000234592 (W 7.75384e-05) | 0.038658 ± 0.00033121 (W 0.000219828) | 0.096497 ± 0.00272405 (W 0.000918348) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 3.51× faster than `lapack-mkl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: f32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.000609 ± 3.06649e-05 (W 2.70185e-05) | 0.00212 ± 0.0001 (W 0.000211305) | 0.00261 ± 4.04145e-05 (W 0.000108555) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 4.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00137 ± 1.73205e-05 (W 2.41081e-05) | 0.00306 ± 4.3589e-05 (W 9.35414e-05) | 0.00373 ± 5.68624e-05 (W 0.000115621) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 2.72× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0023 ± 4.10731e-05 (W 2.76442e-05) | 0.005 ± 7.26659e-05 (W 0.000132681) | 0.006929 ± 6.45006e-05 (W 6.21627e-05) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 3.01× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.00402 ± 5.50757e-05 (W 2.88097e-05) | 0.043678 ± 0.000943992 (W 0.00483541) | 0.01065 ± 6.55769e-05 (W 7.98517e-05) | 🔵 colmat 10.87× faster than `faer` | 🔵 colmat 2.65× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.011449 ± 3.78594e-05 (W 4.73308e-05) | 0.157385 ± 0.000136504 (W 0.0322202) | 0.028789 ± 0.00020108 (W 0.000235943) | 🔵 colmat 13.75× faster than `faer` | 🔵 colmat 2.51× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/256x256x256/b1` | 0.026829 ± 2.51661e-05 (W 0.000102127) | 0.117896 ± 0.0625302 (W 0.0601802) | 0.062228 ± 4.16333e-05 (W 0.000331542) | · | 🔵 colmat 2.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.081997 ± 0.000489817 (W 0.000780509) | 0.272971 ± 0.0206428 (W 0.0134196) | 0.196014 ± 0.00049363 (W 0.00106877) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.193504 ± 0.000565066 (W 0.00087956) | 0.383887 ± 0.0496862 (W 0.0564699) | 0.466745 ± 0.00118675 (W 0.00172958) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 0.689778 ± 0.00277218 (W 0.00408239) | 0.801925 ± 0.00656503 (W 0.00458597) | 1.48803 ± 0.00197632 (W 0.00367865) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.045658 ± 0.000542024 (W 4.61768e-05) | 0.385518 ± 0.00482656 (W 0.00787487) | 0.256672 ± 0.00463701 (W 0.00260604) | 🔵 colmat 8.44× faster than `faer` | 🔵 colmat 5.62× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.029249 ± 0.000626475 (W 0.000734659) | 0.047269 ± 0.0002071 (W 0.000980938) | 0.160925 ± 0.00201894 (W 0.00180487) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 5.50× faster than `lapack-mkl` |  |
| `gemm/4096x64x64/b1` | 0.027439 ± 0.000529182 (W 0.000113957) | 0.038109 ± 3.60555e-05 (W 0.000238833) | 0.093657 ± 0.00165944 (W 0.00137887) | 🔵 colmat 1.39× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-mkl` |  |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.024889 ± 0.000327465 (W 0.000128293) | 0.049078 ± 5.85947e-05 (W 0.00114997) | 0.079928 ± 2.02567e-05 (W 0.000408494) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 3.21× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, c order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00126 ± 2.88675e-05 (W 2.44949e-05) | 0.00296 ± 2.02567e-05 (W 0.000106533) | 0.0031 ± 4.72582e-05 (W 8.33667e-05) | 🔵 colmat 2.35× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.00267 ± 2.82902e-05 (W 5.93296e-05) | 0.00766 ± 9.06661e-05 (W 0.000133294) | 0.006259 ± 0.000140962 (W 8.04189e-05) | 🔵 colmat 2.87× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.0058 ± 2.91605e-05 (W 4.04376e-05) | 0.014699 ± 2.08167e-05 (W 0.000123131) | 0.015189 ± 0.000240188 (W 5.43259e-05) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.012619 ± 2.52389e-05 (W 6.6583e-05) | 0.071687 ± 0.0151846 (W 0.0150842) | 0.032099 ± 0.000137477 (W 0.000405771) | 🔵 colmat 5.68× faster than `faer` | 🔵 colmat 2.54× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039739 ± 9.16515e-05 (W 3.8629e-05) | 0.128336 ± 0.00401612 (W 0.0165498) | 0.099477 ± 0.000761599 (W 0.000870263) | 🔵 colmat 3.23× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.097077 ± 0.000105987 (W 0.000179861) | 0.159055 ± 0.0157364 (W 0.0143131) | 0.228393 ± 0.00117739 (W 0.00196382) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.30748 ± 0.000274287 (W 0.00116544) | 0.379098 ± 0.00158184 (W 0.00183304) | 0.747996 ± 0.0028156 (W 0.00595757) | 🔵 colmat 1.23× faster than `faer` | 🔵 colmat 2.43× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.762276 ± 0.000468722 (W 0.00270315) | 0.789465 ± 0.00193525 (W 0.0046269) | 1.75512 ± 0.00316109 (W 0.00304589) | · | 🔵 colmat 2.30× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.49663 ± 0.00101946 (W 0.00469471) | 2.50752 ± 0.00275316 (W 0.00554823) | 5.82265 ± 0.00461264 (W 0.00874608) | · | 🔵 colmat 2.33× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.101897 ± 0.000612675 (W 0.000161323) | 0.285081 ± 0.00067159 (W 0.0014058) | 0.269041 ± 0.000556175 (W 0.00112643) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.64× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.163754 ± 0.000345934 (W 0.0048871) | 0.172114 ± 0.000105025 (W 0.00128781) | 0.348549 ± 0.0108702 (W 0.0119111) | · | 🔵 colmat 2.13× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.097976 ± 0.00048621 (W 9.43679e-05) | 0.138586 ± 0.00419458 (W 0.00468849) | 0.253892 ± 0.000706588 (W 0.00151118) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.096417 ± 0.000940567 (W 0.000159906) | 0.109246 ± 0.000471357 (W 0.000812162) | 0.31581 ± 0.0203096 (W 0.00138432) | 🔵 colmat 1.13× faster than `faer` | 🔵 colmat 3.28× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c32, f order</summary>

### gemm, gemm-small

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00116 ± 5.1316e-05 (W 3.53723e-05) | 0.00295 ± 8.14453e-05 (W 0.000172734) | 0.00301 ± 6e-05 (W 7.12545e-05) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 2.59× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.002509 ± 5.83981e-05 (W 2.73861e-05) | 0.00769 ± 0.000126623 (W 0.00016297) | 0.00614 ± 0.000124231 (W 0.000144583) | 🔵 colmat 3.06× faster than `faer` | 🔵 colmat 2.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.00601 ± 1.73205e-05 (W 3.21434e-05) | 0.01472 ± 0.000108167 (W 0.000128122) | 0.0154 ± 0.000160126 (W 0.000220917) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |

### gemm, gemm-mid

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.01314 ± 1.1547e-05 (W 4.89714e-05) | 0.049559 ± 0.0132376 (W 0.0155322) | 0.032569 ± 2.08167e-05 (W 0.000290517) | 🔵 colmat 3.77× faster than `faer` (marginal: spread 0.66 of the difference) | 🔵 colmat 2.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.039859 ± 0.000181934 (W 5.21757e-05) | 0.138836 ± 0.00441252 (W 0.0104853) | 0.099617 ± 0.00121162 (W 0.000749246) | 🔵 colmat 3.48× faster than `faer` | 🔵 colmat 2.50× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.093217 ± 0.000335609 (W 0.000108074) | 0.164434 ± 0.0129 (W 0.018837) | 0.230163 ± 0.000425088 (W 0.00193366) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 2.47× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.31286 ± 0.00316443 (W 0.00114234) | 0.378758 ± 0.00166025 (W 0.00192387) | 0.750366 ± 0.00184186 (W 0.00536342) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 2.40× faster than `lapack-mkl` |  |
| `gemm/512x512x512/b1` | 0.763855 ± 0.00102605 (W 0.0030569) | 0.781275 ± 0.0061913 (W 0.00859393) | 1.81052 ± 0.00407113 (W 0.00307013) | · | 🔵 colmat 2.37× faster than `lapack-mkl` |  |
| `gemm/768x768x768/b1` | 2.51097 ± 0.0031104 (W 0.00687425) | 2.50851 ± 0.00255031 (W 0.00588051) | 5.82445 ± 0.00529771 (W 0.0141248) | · | 🔵 colmat 2.32× faster than `lapack-mkl` |  |

### gemm, gemm-tall

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.108977 ± 4.7085e-05 (W 0.000291057) | 0.783285 ± 0.00671422 (W 0.015851) | 0.500364 ± 0.00230516 (W 0.00207775) | 🔵 colmat 7.19× faster than `faer` | 🔵 colmat 4.59× faster than `lapack-mkl` |  |
| `gemm/4096x16x240/b1` | 0.140436 ± 0.000428113 (W 0.00241218) | 0.167725 ± 0.000881155 (W 0.00156932) | 0.3355 ± 0.0144959 (W 0.016157) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 2.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x64x64/b1` | 0.096696 ± 0.000794362 (W 0.000140208) | 0.109917 ± 0.000388931 (W 0.00119331) | 0.32456 ± 0.0220172 (W 0.00203811) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 3.36× faster than `lapack-mkl` | `!` between-start range over 5% |

### gemm, gemm-wide

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.098497 ± 0.000455448 (W 0.000813093) | 0.140926 ± 0.000762745 (W 0.00556711) | 0.253092 ± 0.000109697 (W 0.00124963) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 2.57× faster than `lapack-mkl` |  |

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
- measured binary SHA-256: `1166c6dced27fa15db123f562fd23525e73c5839f7b584e224ad1c79b0ad18f7`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels --vendor mkl --checkout /home/shinaoka/work/p281.5/before --upstream /home/shinaoka/work/p281.5/upstream --families gemm --regimes gemm-small,gemm-mid,gemm-tall,gemm-wide --dtypes f64,c64,f32,c32 --threads 8 --reps 5 --aa 3 --prime-ms 250 --label p281.5-before-colmat-kernels-mkl-8t --job-id 4611 --no-publish --allow-local-commits`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261226T170644Z-p281.5-before-colmat-kernels-mkl-8t/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 16 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input
  - 8T: min 2000000 kHz, mean 2954703.373 kHz, median 2967643.5 kHz; max 52.625 °C; observer `8-15`; min_freq_khz 2850000 (12 cell(s), 1174 sample(s))  **WARNING: run0-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-small-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-mid-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (24 sample(s) across 6 cell(s); recorded; run kept).**
</details>

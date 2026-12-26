# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T18:12:25.971270Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.64%, worst 257.64% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 134 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 1.07%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33668 ± 0.0514918 (W 0.00751954) | 2.60357 ± 0.0125453 (W 0.146803) | 3.15111 ± 0.449123 (W 0.085913) | 🔵 colmat 1.11× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.54806 ± 0.0800052 (W 0.128961) | 6.6412 ± 0.0261145 (W 0.0612841) | 9.63312 ± 0.725495 (W 0.136628) | · | 🔵 colmat 1.47× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33823 ± 0.00552892 (W 0.291928) | 2.75194 ± 0.127338 (W 0.132529) | 2.38596 ± 0.421164 (W 0.0365039) | 🔵 colmat 1.18× faster than `faer` (marginal: spread 0.71 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.66245 ± 0.0778669 (W 0.367524) | 6.65832 ± 0.172096 (W 0.0990734) | 10.7054 ± 0.369768 (W 0.239784) | · | 🔵 colmat 1.61× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.13496 ± 0.158597 (W 0.0583805) | 7.11407 ± 0.0329695 (W 0.0445244) | 8.08296 ± 0.26484 (W 0.0536464) | · | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 22.617 ± 0.199993 (W 0.249323) | 22.5293 ± 0.0398205 (W 0.214924) | 21.8854 ± 0.327609 (W 0.854546) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.11288 ± 0.0127629 (W 0.0208224) | 7.17645 ± 0.109846 (W 0.188063) | 8.20748 ± 0.0738138 (W 0.182682) | · | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 22.5851 ± 0.291011 (W 0.49264) | 22.7326 ± 0.226298 (W 0.322671) | 21.8519 ± 0.038983 (W 0.0878784) | · | · |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.418457 ± 0.00360538 (W 0.00714183) | 0.729696 ± 0.0208214 (W 0.0124497) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.542193 ± 0.00332884 (W 0.0034616) | 0.575762 ± 0.0398988 (W 0.0450757) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.321219 ± 0.00116633 (W 0.002399) | 0.755966 ± 0.0245113 (W 0.0145107) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.542533 ± 0.00236768 (W 0.00283552) | 0.557812 ± 0.0210715 (W 0.0186056) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.0066 ± 0.00546927 (W 0.0083596) | 3.44746 ± 0.349963 (W 0.0582416) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 2.08817 ± 0.00816858 (W 0.00849617) | 2.88018 ± 0.0646368 (W 0.0425832) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.08043 ± 0.00239018 (W 0.0035648) | 3.45937 ± 0.00137037 (W 0.0584083) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 2.09954 ± 0.0248856 (W 0.00936547) | 2.44925 ± 3.04192 (W 0.0632705) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.17336 ± 0.012081 (W 0.00885778) | 1.3034 ± 0.00923298 (W 0.00192038) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.32701 ± 0.0125445 (W 0.01423) | 1.76846 ± 0.00797575 (W 0.0323911) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.18719 ± 0.00776075 (W 0.00961834) | 1.34878 ± 0.007151 (W 0.00373007) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.37829 ± 0.695818 (W 0.00470926) | 1.25921 ± 0.000494901 (W 0.00541703) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.79417 ± 0.0378531 (W 0.0452322) | 7.13423 ± 0.104681 (W 0.101847) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.69464 ± 0.0316632 (W 0.0145616) | 10.6469 ± 0.152151 (W 0.492183) | - | 🔵 colmat 2.27× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.92203 ± 0.236572 (W 0.0171695) | 7.17805 ± 0.0426169 (W 0.172968) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.66287 ± 0.0427543 (W 0.0160372) | 6.79512 ± 0.0641686 (W 0.0800998) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.119877 ± 0.000665505 (W 0.0010498) | 0.356519 ± 0.0147653 (W 0.0416128) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.146185 ± 0.00132966 (W 0.00108196) | 0.262522 ± 0.00710344 (W 0.0105386) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.110717 ± 0.000736354 (W 0.00144219) | 0.361969 ± 0.0397342 (W 0.0341962) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.143856 ± 0.000522619 (W 0.00187368) | 0.233023 ± 0.00415173 (W 0.00891239) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.381049 ± 0.00234805 (W 0.00386825) | 1.1938 ± 0.0468537 (W 0.0410587) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.539743 ± 0.0173534 (W 0.00273083) | 1.11342 ± 0.00608548 (W 0.0395179) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.362649 ± 0.00254005 (W 0.00260463) | 1.24844 ± 0.044624 (W 0.0898389) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.573562 ± 0.00163009 (W 0.00220475) | 1.04805 ± 0.00374318 (W 0.0274821) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00791 ± 2e-05 (W 9.35853e-05) | 0.00822 ± 2.5697e-05 (W 6.26594e-05) | 0.005409 ± 2.52389e-05 (W 1.58177e-05) | · | 🔴 colmat 1.46× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00744 ± 0.00013653 (W 7.34861e-05) | 0.00767 ± 2.5632e-05 (W 5.81911e-05) | 0.00543 ± 7.76745e-05 (W 3.61137e-05) | · | 🔴 colmat 1.37× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.022989 ± 0.000253687 (W 0.000185578) | 0.032699 ± 0.00249881 (W 0.000274462) | 0.01821 ± 0.000155725 (W 0.000106936) | 🔵 colmat 1.42× faster than `faer` | 🔴 colmat 1.26× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.021929 ± 0.000196554 (W 0.000222998) | 0.024509 ± 0.000641421 (W 0.000366716) | 0.01967 ± 0.00116658 (W 0.000182891) | 🔵 colmat 1.12× faster than `faer` | · | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.303291 ± 0.0025704 (W 0.00258572) | 0.747777 ± 0.0272388 (W 0.0434889) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.340879 ± 0.00953801 (W 0.00338455) | 0.514544 ± 0.0207765 (W 0.0319622) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.296231 ± 0.000772425 (W 0.00201953) | 0.714118 ± 0.0303409 (W 0.0274713) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.524944 ± 0.00197091 (W 0.00190562) | 0.506254 ± 0.00300387 (W 0.0139143) | - | · | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.895982 ± 0.00599162 (W 0.00495527) | 3.17627 ± 0.184183 (W 0.0868202) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 2.06664 ± 0.00965509 (W 0.0040829) | 2.53448 ± 0.0427318 (W 0.0494062) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.962091 ± 0.00273142 (W 0.0238809) | 3.24615 ± 0.0410324 (W 0.038724) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 2.04792 ± 0.0393885 (W 0.00519036) | 2.33406 ± 0.120087 (W 0.0416521) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.77 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.531623 ± 0.00145499 (W 0.00241138) | 2.79965 ± 0.0380774 (W 0.47133) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.547502 ± 0.000987451 (W 0.00461979) | 2.90595 ± 0.227323 (W 0.0884309) | - | 🔵 colmat 5.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n511/b1` | 1.61776 ± 0.178118 (W 0.00636788) | 9.82328 ± 0.281127 (W 0.11478) | - | 🔵 colmat 6.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n513/b1` | 1.60865 ± 0.00260813 (W 0.0035399) | 8.61386 ± 0.0754702 (W 0.114355) | - | 🔵 colmat 5.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.65186 ± 0.00887451 (W 0.00358402) | 3.19566 ± 0.00900293 (W 0.0313336) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 1.05911 ± 0.00153846 (W 0.00635863) | 2.90318 ± 0.522416 (W 0.0221718) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.685428 ± 0.00778621 (W 0.00448375) | 3.35882 ± 0.0711846 (W 0.0730375) | - | 🔵 colmat 4.90× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.07092 ± 0.0060035 (W 0.00677301) | 3.04464 ± 0.15968 (W 0.0374101) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 2.18497 ± 0.0144586 (W 0.0726423) | 12.493 ± 0.0461238 (W 0.103341) | - | 🔵 colmat 5.72× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.66314 ± 0.018053 (W 0.0070999) | 10.1577 ± 0.677763 (W 0.982241) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 2.17528 ± 0.0106443 (W 0.00309885) | 11.0053 ± 0.0821609 (W 0.134303) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.7176 ± 5.52685 (W 0.309826) | 8.03647 ± 0.103009 (W 0.174336) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.5835 ± 0.00513525 (W 0.00725617) | 8.08199 ± 0.102375 (W 0.168698) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.58744 ± 0.0135312 (W 0.00834951) | 8.27925 ± 0.0970319 (W 0.107959) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.57757 ± 0.0717315 (W 0.0156814) | 6.54235 ± 0.0454576 (W 0.0300411) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.55833 ± 0.0183952 (W 0.00627354) | 6.61223 ± 3.71075 (W 0.175237) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1` | 12.9568 ± 0.20014 (W 0.0705964) | 31.8015 ± 2.10577 (W 1.02479) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1 [api-inclusive]` | 13.0739 ± 0.323503 (W 0.026643) | 32.1036 ± 0.435497 (W 1.06395) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 12.9368 ± 0.0754582 (W 0.402304) | 22.6176 ± 0.48614 (W 0.0609495) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 12.8485 ± 0.138022 (W 0.094625) | 23.2842 ± 0.280235 (W 0.3388) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.17782 ± 0.0230569 (W 0.0150343) | 10.7483 ± 0.186482 (W 0.20699) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.19864 ± 0.167964 (W 0.0297247) | 10.9831 ± 0.116465 (W 0.202766) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.12825 ± 0.0283544 (W 0.016266) | 8.65018 ± 0.0505261 (W 0.0404821) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.17766 ± 0.14349 (W 0.0180782) | 8.83659 ± 0.23608 (W 0.0601143) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 21.6313 ± 0.0924812 (W 0.113474) | 43.0194 ± 0.245874 (W 0.794179) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 21.7159 ± 0.297374 (W 0.117161) | 43.0707 ± 0.735998 (W 1.09064) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 21.8145 ± 0.289096 (W 0.0929345) | 31.487 ± 0.238344 (W 1.01584) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 21.8915 ± 0.0457752 (W 0.0923084) | 31.6599 ± 0.403192 (W 0.767916) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.93163 ± 0.00525141 (W 0.0051786) | 5.43935 ± 0.0234726 (W 0.1703) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.9227 ± 0.012896 (W 0.00573296) | 5.47033 ± 0.606311 (W 0.16783) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 1.96267 ± 0.0103435 (W 0.00943542) | 5.23571 ± 0.0313589 (W 0.514445) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.99289 ± 0.870787 (W 0.0165863) | 5.28259 ± 0.0185982 (W 0.0728588) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n511/b1` | 6.52112 ± 0.212968 (W 0.0450951) | 18.6381 ± 0.0320684 (W 0.169127) | - | 🔵 colmat 2.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 6.53724 ± 0.0120947 (W 0.0104828) | 18.8727 ± 0.126526 (W 0.602547) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 7.07438 ± 0.829489 (W 0.144726) | 18.3491 ± 0.146409 (W 0.899022) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1 [api-inclusive]` | 7.13311 ± 0.0635382 (W 0.0128347) | 18.8825 ± 0.128622 (W 0.13893) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.246572 ± 0.000416213 (W 0.00122023) | 0.468425 ± 0.00781145 (W 0.0307485) | 0.329619 ± 0.00134827 (W 0.00522951) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.486835 ± 0.00129742 (W 0.00260498) | 0.552013 ± 0.0151344 (W 0.0391345) | - | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.261492 ± 0.00132912 (W 0.00312701) | 0.515393 ± 0.0111615 (W 0.023154) | 0.343489 ± 0.00181672 (W 0.00614488) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.496234 ± 0.0160376 (W 0.00323205) | 0.580521 ± 0.0158112 (W 0.0711545) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.84 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.866422 ± 0.00911402 (W 0.0038012) | 2.13381 ± 0.00398225 (W 0.07899) | 1.05359 ± 0.000703205 (W 0.0108843) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.86267 ± 0.0230643 (W 0.00773317) | 2.81336 ± 0.0398515 (W 0.0543268) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.911721 ± 0.111365 (W 0.0292048) | 2.1699 ± 0.0189904 (W 0.0781081) | 1.05877 ± 0.00471091 (W 0.00835822) | 🔵 colmat 2.38× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.84239 ± 0.00281284 (W 0.0304575) | 2.42442 ± 0.159149 (W 0.0647102) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.07037 ± 0.00738987 (W 0.00784661) | 1.30536 ± 0.0180848 (W 0.00117901) | 9.11159 ± 0.0201771 (W 0.00505917) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 8.51× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.25498 ± 0.00202351 (W 0.00863391) | 1.74922 ± 0.014989 (W 0.00389963) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.08811 ± 0.407641 (W 1.66641) | 1.34258 ± 0.00253075 (W 0.00278786) | 9.32468 ± 0.027858 (W 0.0248778) | · | 🔵 colmat 8.57× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.30944 ± 0.0501556 (W 0.0146774) | 1.24534 ± 0.00659728 (W 0.00194228) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1` | 3.76945 ± 0.0282687 (W 0.0154404) | 7.17488 ± 0.0973408 (W 0.0943998) | 73.7737 ± 0.121847 (W 0.0371576) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 19.57× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.37065 ± 0.0937974 (W 0.0250797) | 10.5359 ± 0.0467108 (W 0.0762538) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.66948 ± 0.0147077 (W 0.0139216) | 7.24026 ± 0.0637553 (W 0.0831326) | 73.882 ± 0.256182 (W 0.0267913) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 20.13× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.44642 ± 0.317891 (W 0.0236629) | 6.81429 ± 6.31164 (W 0.30158) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.109517 ± 0.000865698 (W 0.00221042) | 0.186455 ± 0.000601529 (W 0.0110011) | 0.485085 ± 0.0139968 (W 0.0146796) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 4.43× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.145596 ± 0.00079043 (W 0.00134664) | 0.241983 ± 0.0107296 (W 0.0116211) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.104556 ± 0.000799642 (W 0.00149124) | 0.195544 ± 0.0102055 (W 0.0122653) | 0.109137 ± 0.000503766 (W 0.00172406) | 🔵 colmat 1.87× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.143465 ± 0.00225348 (W 0.00167171) | 0.243802 ± 0.00647481 (W 0.0110847) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.346309 ± 0.00367452 (W 0.0026894) | 0.864673 ± 0.00684082 (W 0.0236976) | 0.358199 ± 0.00252133 (W 0.00231358) | 🔵 colmat 2.50× faster than `faer` | · |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.516333 ± 0.00205829 (W 0.00456204) | 1.10688 ± 0.023787 (W 0.0281142) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.350639 ± 0.00298781 (W 0.00277131) | 0.829164 ± 0.0374734 (W 0.0135253) | 0.374258 ± 0.000285132 (W 0.00382976) | 🔵 colmat 2.36× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.483115 ± 0.00308549 (W 0.00204307) | 1.05463 ± 0.016903 (W 0.033087) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01 ± 6.45781e-05 (W 0.000153099) | 0.009569 ± 0.000247023 (W 6.84639e-05) | 0.004359 ± 1.09697e-05 (W 1.63156e-05) | · | 🔴 colmat 2.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00921 ± 0.000153948 (W 0.000176746) | 0.00828 ± 3.60555e-05 (W 4.70776e-05) | 0.00447 ± 1.18462e-05 (W 1.90053e-05) | 🔴 colmat 1.11× slower than `faer` | 🔴 colmat 2.06× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.029649 ± 0.000295635 (W 0.000310186) | 0.033009 ± 0.000414287 (W 0.000175585) | 0.01847 ± 9.07377e-05 (W 0.000213926) | 🔵 colmat 1.11× faster than `faer` | 🔴 colmat 1.61× slower than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.027519 ± 0.00015885 (W 0.000356819) | 0.028949 ± 0.00028006 (W 0.000388053) | 0.01804 ± 0.000450888 (W 0.000259369) | 🔵 colmat 1.05× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.224323 ± 0.00103942 (W 0.00125298) | 0.389558 ± 0.017297 (W 0.0109804) | 0.302811 ± 0.162942 (W 0.200695) | 🔵 colmat 1.74× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.30058 ± 0.00184765 (W 0.00239371) | 0.483036 ± 0.0175589 (W 0.0217309) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.236123 ± 0.0204332 (W 0.00290731) | 0.433677 ± 0.0109766 (W 0.0139607) | 0.302371 ± 0.00550792 (W 0.00885726) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.472506 ± 0.0025721 (W 0.00332048) | 0.486465 ± 0.0275995 (W 0.0200606) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.753207 ± 0.00781767 (W 0.0032111) | 1.90824 ± 0.0254435 (W 0.0540178) | 0.872533 ± 0.00904642 (W 0.0137508) | 🔵 colmat 2.53× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 1.77267 ± 0.000509472 (W 0.0832918) | 2.51791 ± 0.0402139 (W 0.0487854) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.776676 ± 0.00366661 (W 0.00362167) | 1.95105 ± 0.0752706 (W 0.0684971) | 0.883382 ± 0.0209121 (W 0.0184572) | 🔵 colmat 2.51× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.74913 ± 0.00776619 (W 0.00506306) | 2.31855 ± 0.0573355 (W 0.0685048) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.463636 ± 0.00771245 (W 0.0026501) | 2.02655 ± 0.00566321 (W 0.0181038) | 0.509885 ± 0.00414623 (W 0.00688088) | 🔵 colmat 4.37× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.472625 ± 0.00466 (W 0.00287641) | 2.08508 ± 0.0346048 (W 0.0185911) | 0.544433 ± 0.00878336 (W 0.00972236) | 🔵 colmat 4.41× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.4032 ± 0.00201002 (W 0.00402376) | 6.60269 ± 0.603309 (W 0.789016) | 1.86923 ± 0.0190255 (W 0.022837) | 🔵 colmat 4.71× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n513/b1` | 1.40821 ± 0.00679568 (W 0.00881217) | 5.20093 ± 0.268789 (W 0.907793) | 1.93308 ± 0.00867125 (W 0.0121976) | 🔵 colmat 3.69× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.604011 ± 0.00405581 (W 0.00226683) | 2.49057 ± 0.00422819 (W 0.0268221) | 2.03328 ± 0.0191668 (W 0.0202127) | 🔵 colmat 4.12× faster than `faer` | 🔵 colmat 3.37× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.01269 ± 0.00871388 (W 0.00672565) | 2.85181 ± 0.167183 (W 1.04246) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.622521 ± 0.00631046 (W 0.00382972) | 2.70351 ± 0.0520608 (W 0.163839) | 2.38203 ± 0.021171 (W 0.00992658) | 🔵 colmat 4.34× faster than `faer` | 🔵 colmat 3.83× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 1.03365 ± 0.00475353 (W 0.00685145) | 3.04563 ± 0.0185887 (W 0.0686818) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.92655 ± 0.0277096 (W 0.00390081) | 8.58578 ± 0.0552588 (W 0.0800711) | 10.7982 ± 0.125436 (W 0.958592) | 🔵 colmat 4.46× faster than `faer` | 🔵 colmat 5.60× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.47645 ± 0.00139478 (W 0.0161408) | 9.17329 ± 0.533209 (W 0.21163) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.90588 ± 0.00544166 (W 0.0022906) | 7.87302 ± 0.403104 (W 0.183095) | 10.9831 ± 1.41658 (W 0.0585429) | 🔵 colmat 4.13× faster than `faer` | 🔵 colmat 5.76× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n513/b1 [api-inclusive]` | 3.49364 ± 0.0179533 (W 0.0117606) | 8.09178 ± 0.0505671 (W 0.331179) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.57326 ± 0.00650095 (W 0.0109191) | 8.09148 ± 0.0103181 (W 0.113834) | 3.38664 ± 0.0182524 (W 0.00889699) | 🔵 colmat 2.26× faster than `faer` | 🔴 colmat 1.06× slower than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.57688 ± 0.0306677 (W 0.0425014) | 8.27667 ± 0.157758 (W 0.471012) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.59587 ± 0.0147859 (W 0.00995857) | 6.53877 ± 0.034862 (W 0.0168127) | 3.46545 ± 0.0630165 (W 0.00535463) | 🔵 colmat 1.82× faster than `faer` | · |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.57383 ± 0.124697 (W 0.00960898) | 6.58106 ± 0.0182705 (W 0.0152773) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1` | 12.8703 ± 0.131692 (W 0.0597379) | 32.055 ± 0.584668 (W 1.06304) | 21.4167 ± 0.0885723 (W 0.0425971) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.66× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 12.9525 ± 0.337436 (W 0.0997866) | 31.7668 ± 0.238273 (W 0.518594) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 12.7695 ± 0.0943396 (W 0.118389) | 22.6364 ± 0.111099 (W 0.283052) | 21.4227 ± 0.085993 (W 0.0207817) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 12.9192 ± 0.10998 (W 0.726906) | 23.3468 ± 0.0716197 (W 0.587394) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.17942 ± 0.0585407 (W 0.0342258) | 10.6228 ± 0.233814 (W 0.283501) | 7.1568 ± 0.0377318 (W 0.040466) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 6.16345 ± 0.0638027 (W 0.0394533) | 10.7528 ± 0.0754219 (W 0.14716) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.15408 ± 0.0324558 (W 0.00993404) | 8.69782 ± 0.0203126 (W 0.0712547) | 7.41219 ± 0.0747014 (W 0.0884242) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 6.17309 ± 0.0851425 (W 0.0116682) | 8.77029 ± 0.0982803 (W 0.0503716) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 21.7715 ± 0.0553995 (W 1.04115) | 41.8008 ± 1.00922 (W 1.79974) | 33.8785 ± 0.138246 (W 0.861986) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.56× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 21.8601 ± 0.177102 (W 0.526574) | 42.5296 ± 0.170399 (W 1.15868) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 21.9939 ± 0.210728 (W 0.829124) | 31.1527 ± 0.0558028 (W 0.119044) | 34.5 ± 0.0503876 (W 0.0590084) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 22.0811 ± 0.312915 (W 0.560996) | 31.898 ± 0.504405 (W 1.07153) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.91494 ± 0.00325357 (W 0.00631884) | 5.34507 ± 0.104497 (W 0.469469) | 5.01268 ± 0.041978 (W 0.0273636) | 🔵 colmat 2.79× faster than `faer` | 🔵 colmat 2.62× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 1.90971 ± 0.0279017 (W 0.0120385) | 5.37559 ± 0.156114 (W 0.0488914) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 1.97027 ± 0.0135748 (W 0.0124987) | 5.28885 ± 0.0491871 (W 0.163294) | 5.32412 ± 0.0182551 (W 0.0264949) | 🔵 colmat 2.68× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.98462 ± 0.0052362 (W 0.0107907) | 5.26666 ± 0.0290974 (W 0.036226) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.98203 ± 0.296268 (W 0.295576) | 18.7779 ± 0.236646 (W 0.353581) | 24.3553 ± 0.0915795 (W 1.04301) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 3.49× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 6.53717 ± 0.0347197 (W 0.00669907) | 19.0833 ± 0.0966437 (W 1.01413) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.76324 ± 0.0251953 (W 0.99692) | 18.6429 ± 0.186402 (W 0.612737) | 24.1872 ± 0.0767034 (W 0.862391) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.78189 ± 0.0494888 (W 0.017843) | 18.909 ± 4.37026 (W 0.648243) | - | 🔵 colmat 2.79× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.636041 ± 0.00417376 (W 0.00464832) | 1.0088 ± 0.0292913 (W 0.0572782) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 1.04995 ± 0.00340236 (W 0.00295652) | 1.13332 ± 0.0144662 (W 0.216842) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.615582 ± 0.0017378 (W 0.00358311) | 0.96613 ± 0.0327323 (W 0.0416925) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 1.0618 ± 0.117768 (W 0.00421759) | 0.915012 ± 0.00542131 (W 0.0286973) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.94179 ± 0.00285413 (W 0.00399773) | 4.2619 ± 0.0571312 (W 0.0872238) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.83329 ± 0.0386372 (W 0.00832927) | 4.28273 ± 0.161296 (W 0.0908689) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.64 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 2.00417 ± 0.00590683 (W 0.00457451) | 4.24808 ± 0.0131464 (W 0.0623508) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.96132 ± 0.0194613 (W 0.00798127) | 4.02031 ± 0.302802 (W 0.660558) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.56001 ± 0.0197758 (W 0.0101935) | 2.80648 ± 0.0211485 (W 0.00665446) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.95469 ± 0.118852 (W 0.0093059) | 3.895 ± 0.025234 (W 0.00734962) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1` | 1.59961 ± 0.0095421 (W 0.126203) | 2.88868 ± 0.00347118 (W 0.00235437) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.98949 ± 0.0137791 (W 0.0916224) | 2.88769 ± 0.0219587 (W 0.00677922) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.50962 ± 0.0208568 (W 0.00993473) | 12.1002 ± 0.0489535 (W 0.0908946) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 6.92508 ± 0.149028 (W 0.0983698) | 15.8992 ± 0.0956329 (W 0.215437) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.52505 ± 0.0294909 (W 0.0134184) | 12.2682 ± 0.099835 (W 0.0677219) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.0707 ± 0.275543 (W 0.0230858) | 12.038 ± 0.1159 (W 0.0322824) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.269711 ± 0.000436402 (W 0.0014563) | 0.847633 ± 0.0833626 (W 0.114693) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.330919 ± 0.00106826 (W 0.00213021) | 0.483315 ± 0.00798008 (W 0.00892636) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.238083 ± 0.000459953 (W 0.00146235) | 0.852243 ± 0.0927438 (W 0.147162) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.3111 ± 0.00415675 (W 0.0497027) | 0.451636 ± 0.0133752 (W 0.0139917) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.777885 ± 0.00125788 (W 0.00357592) | 2.38079 ± 0.0487281 (W 0.103764) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.17861 ± 0.0141807 (W 0.00943217) | 1.76844 ± 0.0565883 (W 0.031282) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.738646 ± 0.00621861 (W 0.00290849) | 2.42096 ± 0.113722 (W 0.130876) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.2793 ± 0.0137829 (W 0.0507318) | 1.62881 ± 0.0300543 (W 0.040137) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.016219 ± 0.000393684 (W 0.000372555) | 0.015809 ± 0.000320052 (W 9.4442e-05) | 0.01272 ± 0.000121355 (W 8.58796e-05) | · | 🔴 colmat 1.28× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.015949 ± 0.000153157 (W 0.000211287) | 0.015299 ± 0.000126361 (W 5.16556e-05) | 0.012349 ± 9.31504e-05 (W 2.58515e-05) | · | 🔴 colmat 1.29× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.041648 ± 0.0020907 (W 0.000439565) | 0.058908 ± 0.000221435 (W 0.00105145) | 0.042479 ± 0.000452368 (W 0.000162777) | 🔵 colmat 1.41× faster than `faer` | · | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.039499 ± 8.96289e-05 (W 0.000236517) | 0.042479 ± 0.00086176 (W 0.000444009) | 0.046779 ± 0.00172585 (W 0.000338166) | 🔵 colmat 1.08× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.513614 ± 0.000805316 (W 0.00321232) | 0.93169 ± 0.00483314 (W 0.0267141) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 1.05141 ± 0.00488957 (W 0.00493382) | 0.905151 ± 0.0253347 (W 0.0375538) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.564132 ± 0.00332076 (W 0.00199575) | 0.917931 ± 0.0286531 (W 0.0394586) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 1.05664 ± 0.117314 (W 0.00515121) | 0.911941 ± 0.0240226 (W 0.0237378) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 1.72918 ± 2.30811 (W 0.0080593) | 4.10346 ± 0.0211654 (W 0.0574063) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.75486 ± 0.0434756 (W 0.0117799) | 3.79994 ± 0.0125958 (W 0.0821298) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.76815 ± 0.00663657 (W 0.00321494) | 4.05036 ± 0.0380711 (W 0.0843267) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.86062 ± 0.0136631 (W 0.011915) | 5.5032 ± 0.10006 (W 0.0449603) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.974019 ± 0.00358393 (W 0.00323719) | 3.33442 ± 0.0300012 (W 0.0278565) | - | 🔵 colmat 3.42× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.98441 ± 0.00537015 (W 0.00164042) | 3.59174 ± 0.0372295 (W 0.651766) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.94627 ± 0.00550685 (W 0.00652321) | 11.9782 ± 0.114687 (W 0.684946) | - | 🔵 colmat 4.07× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.96495 ± 0.00984044 (W 0.0380944) | 11.6915 ± 0.16878 (W 0.164435) | - | 🔵 colmat 3.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.32744 ± 0.00102583 (W 0.00367354) | 4.23748 ± 0.0390005 (W 0.0462948) | - | 🔵 colmat 3.19× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.01908 ± 0.0115732 (W 0.00855559) | 4.31606 ± 0.0404661 (W 0.0592395) | - | 🔵 colmat 2.14× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.35003 ± 0.0233238 (W 0.00505561) | 4.37076 ± 0.557713 (W 0.0557185) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 2.06134 ± 0.0212553 (W 0.00672784) | 4.39109 ± 0.0231886 (W 0.0574503) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.40336 ± 0.00494881 (W 0.0157101) | 16.8578 ± 0.416215 (W 1.64639) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.24181 ± 0.0620631 (W 0.0160599) | 13.9046 ± 0.154196 (W 0.245869) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 4.40181 ± 0.15045 (W 0.00999247) | 16.9798 ± 0.321425 (W 0.278732) | - | 🔵 colmat 3.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1 [api-inclusive]` | 7.22068 ± 0.0650107 (W 0.0195604) | 13.2655 ± 1.58282 (W 0.345737) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.2442 ± 0.358751 (W 0.047832) | 12.6645 ± 0.0755393 (W 0.164729) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n255/b1 [api-inclusive]` | 5.19322 ± 0.066167 (W 0.188284) | 12.9027 ± 0.0665645 (W 0.045386) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.29598 ± 0.0823001 (W 0.031014) | 10.5556 ± 0.0932591 (W 0.17802) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 5.29941 ± 0.11924 (W 0.0361477) | 10.5309 ± 0.0505521 (W 0.0732032) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 19.7256 ± 0.753585 (W 0.828775) | 38.6056 ± 0.151653 (W 1.35847) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1 [api-inclusive]` | 19.6915 ± 0.316527 (W 0.634441) | 39.6343 ± 0.422983 (W 0.615925) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 19.9585 ± 0.136011 (W 1.16682) | 31.1694 ± 0.187341 (W 0.735759) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 20.0033 ± 0.0997292 (W 1.01671) | 31.2179 ± 0.279383 (W 0.963264) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 8.58054 ± 0.00933495 (W 0.0342538) | 16.2103 ± 0.0880375 (W 0.220233) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 8.58289 ± 0.0400367 (W 0.015517) | 16.6032 ± 0.0467966 (W 0.188327) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 8.75829 ± 0.0200024 (W 0.0134569) | 13.8046 ± 0.191193 (W 0.479965) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 9.21346 ± 0.336875 (W 0.804224) | 13.794 ± 0.0989278 (W 0.467818) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 31.2848 ± 0.141694 (W 0.959371) | 54.2713 ± 0.614628 (W 0.678446) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 31.3664 ± 0.156909 (W 1.0673) | 55.287 ± 0.303218 (W 1.03228) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 31.4453 ± 0.231371 (W 1.52027) | 45.8529 ± 0.488001 (W 1.34185) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 31.4111 ± 0.238008 (W 2.04687) | 47.0806 ± 0.0784722 (W 1.09768) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.73567 ± 0.225265 (W 0.569244) | 7.54545 ± 0.0311933 (W 0.0660461) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 2.74538 ± 0.00382522 (W 0.0104533) | 7.62996 ± 0.214794 (W 0.09784) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 2.90099 ± 0.126122 (W 0.616749) | 7.63836 ± 0.0155682 (W 0.0669462) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1 [api-inclusive]` | 2.76077 ± 0.0137634 (W 0.00762563) | 7.74272 ± 0.0777947 (W 0.062214) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 10.0961 ± 0.0347419 (W 0.108439) | 26.4924 ± 0.190856 (W 0.31282) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 10.501 ± 0.371211 (W 0.966856) | 27.0032 ± 0.32313 (W 0.891754) | - | 🔵 colmat 2.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1` | 10.2349 ± 0.11278 (W 0.162471) | 26.6051 ± 28.0154 (W 0.245675) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1 [api-inclusive]` | 10.3503 ± 0.157651 (W 0.106189) | 26.6844 ± 1.28365 (W 0.295684) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.496305 ± 0.00166248 (W 0.00404235) | 0.833314 ± 0.0259082 (W 0.0387792) | 0.286621 ± 0.00169372 (W 0.00248708) | 🔵 colmat 1.68× faster than `faer` | 🔴 colmat 1.73× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.986719 ± 0.00477835 (W 0.00210162) | 1.06393 ± 0.0202479 (W 0.029667) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.522864 ± 0.00395517 (W 0.00312449) | 0.795846 ± 0.0281058 (W 0.0428447) | 0.306421 ± 0.00134917 (W 0.00283547) | 🔵 colmat 1.52× faster than `faer` | 🔴 colmat 1.71× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 1.01041 ± 0.00425464 (W 0.00216757) | 0.96024 ± 0.0269761 (W 0.0328048) | - | 🔴 colmat 1.05× slower than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.66588 ± 0.000815108 (W 0.00315084) | 3.35143 ± 0.0118426 (W 0.0954715) | 1.07773 ± 0.00302451 (W 0.00810058) | 🔵 colmat 2.01× faster than `faer` | 🔴 colmat 1.55× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.68225 ± 0.244723 (W 0.0828893) | 4.31624 ± 0.11304 (W 0.0420101) | - | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 1.72331 ± 0.287707 (W 0.00851963) | 3.53824 ± 0.0647715 (W 0.0716813) | 1.7653 ± 0.285333 (W 0.0982095) | 🔵 colmat 2.05× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n513/b1 [api-inclusive]` | 3.70161 ± 0.0125476 (W 0.0057993) | 4.15785 ± 0.0890124 (W 0.0913585) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.41771 ± 0.0133798 (W 0.0117251) | 2.79467 ± 0.0161811 (W 0.00575881) | 115.39 ± 0.48053 (W 0.0362501) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 81.39× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.86545 ± 0.0333267 (W 0.0164929) | 3.84531 ± 0.0144358 (W 0.00411417) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.48801 ± 0.0122362 (W 0.0128351) | 2.90802 ± 0.0130646 (W 0.00245933) | 118.09 ± 0.4378 (W 0.0563378) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 79.36× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.9178 ± 0.0313862 (W 0.0132223) | 2.88704 ± 0.0198324 (W 0.00250651) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.14333 ± 0.0920601 (W 0.0298408) | 12.003 ± 0.182772 (W 0.108362) | 926.329 ± 5.93665 (W 0.350392) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 180.10× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 6.60204 ± 0.0281556 (W 0.208258) | 15.9896 ± 0.210584 (W 0.124268) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.24066 ± 0.0436227 (W 0.0441479) | 12.2676 ± 0.0637387 (W 0.496493) | 934.675 ± 2.95047 (W 0.792145) | 🔵 colmat 2.34× faster than `faer` | 🔵 colmat 178.35× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 6.82794 ± 0.0275692 (W 0.0976504) | 11.995 ± 0.00922715 (W 0.0646681) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.259941 ± 0.00125128 (W 0.00135081) | 0.386028 ± 0.0112533 (W 0.0119376) | 1.83033 ± 0.0486602 (W 0.0485437) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 7.04× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.33238 ± 0.00253932 (W 0.00150141) | 0.485435 ± 0.0126405 (W 0.00906273) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.240423 ± 0.000651545 (W 0.00354823) | 0.387358 ± 0.00854379 (W 0.0106019) | 2.10283 ± 0.00568138 (W 0.994418) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 8.75× faster than `lapack-aocl` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.30912 ± 0.00127064 (W 0.0021555) | 0.456195 ± 0.00492166 (W 0.00949184) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.764906 ± 0.00145835 (W 0.00322068) | 1.44141 ± 0.0206878 (W 0.0493319) | 3.9195 ± 0.0605441 (W 0.231629) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 5.12× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.06282 ± 0.0131767 (W 0.00509011) | 1.76117 ± 0.0246853 (W 0.0453401) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.733927 ± 0.0012657 (W 0.00583709) | 1.37733 ± 0.188031 (W 0.0627747) | 4.19631 ± 0.557733 (W 0.67919) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 5.72× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.14028 ± 0.00149505 (W 0.00473849) | 1.60922 ± 0.0156394 (W 0.0542712) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01882 ± 0.000235394 (W 0.00024478) | 0.016729 ± 0.000555455 (W 4.9166e-05) | 0.01275 ± 0.000243284 (W 8.99628e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.01909 ± 0.000140001 (W 0.000127849) | 0.01633 ± 0.000520221 (W 6.94068e-05) | 0.012559 ± 8.71799e-05 (W 7.36838e-05) | 🔴 colmat 1.17× slower than `faer` | 🔴 colmat 1.52× slower than `lapack-aocl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.048789 ± 0.000675187 (W 0.000624823) | 0.060768 ± 0.000245425 (W 0.000609852) | 0.048088 ± 0.00126261 (W 0.000331678) | 🔵 colmat 1.25× faster than `faer` | · |  |
| `triangular_solve/n513/b1` | 0.048249 ± 0.000393417 (W 0.000517445) | 0.048958 ± 0.000697307 (W 0.000575881) | 0.046439 ± 0.00115308 (W 0.000240201) | · | · |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.448837 ± 0.00104589 (W 0.00252359) | 0.756326 ± 0.0215563 (W 0.0269322) | 0.278451 ± 0.00163231 (W 0.00109644) | 🔵 colmat 1.69× faster than `faer` | 🔴 colmat 1.61× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.97297 ± 0.082387 (W 0.00301931) | 0.917611 ± 0.0242662 (W 0.0339204) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.458875 ± 0.000826208 (W 0.00251444) | 0.744907 ± 0.0560733 (W 0.025171) | 0.299191 ± 0.00459963 (W 0.00247145) | 🔵 colmat 1.62× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.985199 ± 0.0165168 (W 0.00415173) | 0.929281 ± 0.0301435 (W 0.0336639) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.94 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 1.46444 ± 0.00175835 (W 0.00324319) | 3.24132 ± 0.0513855 (W 0.0271404) | 1.07982 ± 0.00460336 (W 0.0068476) | 🔵 colmat 2.21× faster than `faer` | 🔴 colmat 1.36× slower than `lapack-aocl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.4719 ± 0.0166357 (W 0.00407014) | 3.82239 ± 0.054202 (W 0.0432188) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.48246 ± 0.00231525 (W 0.00519464) | 3.16913 ± 0.0517882 (W 0.0278395) | 1.67419 ± 0.0950273 (W 0.164052) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` (marginal: spread 0.90 of the difference) | `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 3.5733 ± 0.00555301 (W 0.00646881) | 5.37488 ± 0.0300298 (W 0.0514833) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.860673 ± 0.0045498 (W 0.00169723) | 2.59246 ± 0.00776568 (W 0.0316792) | 2.24092 ± 0.0260803 (W 0.010679) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 2.60× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.864823 ± 0.00709005 (W 0.00244534) | 2.60676 ± 0.046899 (W 0.02268) | 2.33181 ± 0.289292 (W 0.0241593) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n511/b1` | 2.60294 ± 0.00425917 (W 0.00733095) | 8.18617 ± 0.0394283 (W 0.157834) | 7.32161 ± 0.0119326 (W 0.0977805) | 🔵 colmat 3.14× faster than `faer` | 🔵 colmat 2.81× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 2.57134 ± 0.00487333 (W 0.0053133) | 7.35309 ± 0.148562 (W 0.102436) | 7.46834 ± 0.0240983 (W 0.048632) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 2.90× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.20258 ± 0.00762361 (W 0.00263869) | 3.54037 ± 0.0531843 (W 0.0403923) | 3.60477 ± 0.0214174 (W 0.0212114) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 3.00× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 1.99048 ± 0.00848974 (W 0.0064713) | 4.27946 ± 0.038419 (W 0.0548129) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.21636 ± 0.00930419 (W 0.00500967) | 3.71171 ± 0.264964 (W 0.0614903) | 3.8842 ± 0.00395036 (W 0.030776) | 🔵 colmat 3.05× faster than `faer` | 🔵 colmat 3.19× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 2.01897 ± 0.0832871 (W 0.0302409) | 4.41796 ± 0.338788 (W 0.0410966) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 3.91797 ± 0.0608146 (W 0.021167) | 13.0549 ± 0.143879 (W 0.249413) | 11.0456 ± 0.0568535 (W 0.0840685) | 🔵 colmat 3.33× faster than `faer` | 🔵 colmat 2.82× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 7.00849 ± 0.0296777 (W 0.0193028) | 13.7156 ± 1.38891 (W 0.130229) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 3.88945 ± 0.0089885 (W 0.0116436) | 12.7456 ± 0.0441627 (W 0.815154) | 11.5558 ± 1.18515 (W 0.140695) | 🔵 colmat 3.28× faster than `faer` | 🔵 colmat 2.97× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n513/b1 [api-inclusive]` | 6.98178 ± 0.0110774 (W 0.0187839) | 13.8109 ± 0.500914 (W 0.67648) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.21678 ± 0.0101548 (W 0.0429697) | 12.6836 ± 0.062138 (W 0.0481063) | 5.44583 ± 0.0374093 (W 0.0150309) | 🔵 colmat 2.43× faster than `faer` | · |  |
| `svd_values/n255/b1 [api-inclusive]` | 5.36738 ± 0.0307721 (W 0.0187517) | 12.9076 ± 0.0518971 (W 0.358399) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.34181 ± 0.0615396 (W 0.0130812) | 10.4943 ± 0.0780047 (W 0.128381) | 5.67271 ± 0.0487594 (W 0.0137669) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 5.53258 ± 0.0915187 (W 0.333326) | 10.6184 ± 0.158061 (W 0.546474) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 19.8169 ± 0.118551 (W 0.201746) | 38.6585 ± 0.060357 (W 0.254165) | 22.3899 ± 0.0308754 (W 0.0868764) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 19.8197 ± 0.0974184 (W 1.10885) | 38.9602 ± 0.136776 (W 0.210005) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 20.0402 ± 0.0771863 (W 1.6563) | 31.0357 ± 0.0833005 (W 0.217872) | 22.933 ± 0.0478864 (W 0.0626838) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 20.0724 ± 0.143888 (W 0.934176) | 31.1299 ± 0.40324 (W 0.34142) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 8.56207 ± 0.0171031 (W 0.00957413) | 16.3857 ± 0.122793 (W 0.257189) | 10.7356 ± 0.0364155 (W 0.0782609) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 8.68589 ± 0.0882208 (W 0.194421) | 16.4949 ± 0.183459 (W 0.126486) | - | 🔵 colmat 1.90× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 8.77522 ± 0.321543 (W 0.0902551) | 13.7407 ± 0.0681117 (W 0.118497) | 11.2011 ± 0.0403262 (W 1.03501) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n257/b1 [api-inclusive]` | 8.84978 ± 0.291112 (W 0.0221874) | 13.7463 ± 0.202499 (W 0.317586) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 31.2287 ± 0.198159 (W 0.987176) | 54.346 ± 0.273545 (W 0.827978) | 38.9654 ± 0.279261 (W 0.848237) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 31.5668 ± 0.154759 (W 1.49946) | 54.9775 ± 0.8046 (W 0.669329) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 31.4396 ± 0.0499609 (W 1.24092) | 45.4837 ± 0.18708 (W 0.683458) | 39.8746 ± 0.142529 (W 1.33202) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 31.7735 ± 0.189985 (W 1.53164) | 46.1308 ± 0.588332 (W 0.856511) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.72385 ± 0.00760952 (W 0.00814925) | 7.52015 ± 0.0483257 (W 0.0810252) | 11.2684 ± 0.166149 (W 0.431324) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 4.14× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.76803 ± 0.0141045 (W 0.0912363) | 7.63686 ± 0.0354722 (W 0.211087) | - | 🔵 colmat 2.76× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.76015 ± 0.0123072 (W 0.00897616) | 7.60015 ± 0.0859705 (W 0.079176) | 11.7255 ± 0.108207 (W 0.667485) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 4.25× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.77644 ± 0.0309142 (W 0.0117956) | 7.7089 ± 0.0537515 (W 0.101082) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 10.0181 ± 0.496305 (W 0.146382) | 26.5052 ± 0.00712317 (W 0.17587) | 73.6668 ± 1.08475 (W 0.918581) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 7.35× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 9.92839 ± 0.607496 (W 0.851191) | 26.6179 ± 0.159851 (W 0.269444) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1` | 9.91559 ± 0.0478872 (W 0.0772678) | 26.938 ± 0.282569 (W 0.849892) | 74.2715 ± 0.540919 (W 0.763494) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 7.49× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 9.95478 ± 1.04642 (W 0.115517) | 26.8399 ± 0.107977 (W 0.936362) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

## Measurement conditions and provenance

<details markdown="1">
<summary>What this run measured, how, and on what hardware</summary>

- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above); `faer` (the provider in the measured revision; see library and upstream above)
- harness commit: `06905cbfb8cbace247b71dbe9541ba58997b2c1e`
- toolkit commit: `764e66540baf6577ccf2da340e620173637961b9`
- measured binary SHA-256: `657219a9141d94d4d2b40f1ea8f02451185526016483f8e703d3d39a93bfbb00`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-large-aocl-t16-c --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T175848Z-p276.2-large-aocl-t16-c/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2957338.176 kHz, median 2973145.5 kHz; max 55.75 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 3235 sample(s))  **WARNING: run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (94 sample(s) across 6 cell(s); recorded; run kept).**
</details>

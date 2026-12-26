# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T10:35:59.299331Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.01%, worst 26.94% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 38 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 0.58%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.92893 ± 0.0333948 (W 0.00702562) | 32.1637 ± 0.270489 (W 0.566355) | - | 🔵 colmat 10.98× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.25802 ± 0.0313558 (W 0.0200854) | 14.828 ± 0.0280869 (W 0.0986163) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 8.19905 ± 0.0374472 (W 0.0433749) | 76.0525 ± 0.190645 (W 1.14398) | - | 🔵 colmat 9.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 19.0698 ± 0.199171 (W 0.0443765) | 34.6899 ± 0.0679938 (W 0.143055) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.254232 ± 0.00107747 (W 0.00224226) | 0.555392 ± 0.00663297 (W 0.01409) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.409357 ± 0.000962705 (W 0.00251178) | 0.424657 ± 0.013434 (W 0.0132034) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.201233 ± 0.00110588 (W 0.00155158) | 0.567562 ± 0.00451613 (W 0.0227728) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.413747 ± 0.00057376 (W 0.00139558) | 0.356759 ± 0.0215382 (W 0.0195074) | - | 🔴 colmat 1.16× slower than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.668579 ± 0.00119634 (W 0.00184397) | 2.19492 ± 0.0103367 (W 0.0627669) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.67232 ± 0.00835513 (W 0.00421016) | 1.93742 ± 0.0278939 (W 0.0502786) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.713098 ± 0.00242131 (W 0.00313099) | 2.19802 ± 0.0402864 (W 0.0320352) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.6042 ± 0.00509887 (W 0.00378186) | 1.4361 ± 0.0188395 (W 0.049194) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.64451 ± 0.0134073 (W 0.00369291) | 3.4045 ± 0.0250759 (W 0.0659178) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.19288 ± 0.0067393 (W 0.0275446) | 5.86364 ± 0.0488355 (W 0.0266507) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.88448 ± 0.00887419 (W 0.00495176) | 6.78997 ± 0.0730916 (W 0.143677) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 6.24024 ± 0.309606 (W 0.0210274) | 14.0013 ± 0.0173853 (W 0.0277433) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.091217 ± 0.000555698 (W 0.000293214) | 0.327569 ± 0.038884 (W 0.0362807) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.108396 ± 0.000785589 (W 0.000325223) | 0.201344 ± 0.00258496 (W 0.0154254) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083048 ± 0.000747911 (W 0.000335069) | 0.342669 ± 0.00195613 (W 0.044902) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.103126 ± 0.00187927 (W 0.00103111) | 0.208994 ± 0.0124804 (W 0.0195047) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.276882 ± 0.00281176 (W 0.00110982) | 0.865563 ± 0.0046864 (W 0.0308386) | - | 🔵 colmat 3.13× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.376529 ± 0.00261515 (W 0.000942932) | 0.65041 ± 0.0184469 (W 0.0164078) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.269822 ± 0.00226385 (W 0.00166573) | 0.882882 ± 0.00421731 (W 0.0284187) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.433926 ± 0.000692989 (W 0.00231996) | 0.578062 ± 0.00519754 (W 0.0251341) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.79768 ± 0.0280171 (W 0.0108107) | 26.5425 ± 1.04631 (W 0.25844) | - | 🔵 colmat 9.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 4.59929 ± 0.0181704 (W 0.0287013) | 15.3744 ± 2.13274 (W 0.119785) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 8.27242 ± 0.0955049 (W 0.0437641) | 64.54 ± 0.640095 (W 0.595392) | - | 🔵 colmat 7.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.747 ± 0.0857677 (W 0.0488831) | 33.8646 ± 0.0528201 (W 0.134391) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195033 ± 0.000654851 (W 0.00100086) | 0.523243 ± 0.0146103 (W 0.0137431) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.245902 ± 0.00220555 (W 0.00105877) | 0.386317 ± 0.0235311 (W 0.0143974) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.199243 ± 0.00111002 (W 0.00142901) | 0.547983 ± 0.01547 (W 0.0220688) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.423746 ± 0.00119374 (W 0.0030436) | 0.339889 ± 0.0260036 (W 0.0191124) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.64776 ± 0.00500372 (W 0.00252824) | 2.10035 ± 0.0480096 (W 0.0523576) | - | 🔵 colmat 3.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.62117 ± 0.00667369 (W 0.00412934) | 1.6739 ± 0.0348275 (W 0.0344643) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.694838 ± 0.00268089 (W 0.00305063) | 2.1974 ± 0.00937565 (W 0.043495) | - | 🔵 colmat 3.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.59568 ± 0.00177342 (W 0.0024968) | 1.34227 ± 0.0133047 (W 0.0234265) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.59403 ± 0.0105923 (W 0.0105323) | 5.97519 ± 0.0481421 (W 0.0606314) | 3.11341 ± 0.0109551 (W 0.0088628) | 🔵 colmat 2.30× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.84024 ± 0.00786556 (W 0.0153824) | 6.38945 ± 0.00878833 (W 0.11512) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.50434 ± 0.026919 (W 0.0149965) | 13.2855 ± 0.0572313 (W 0.0710956) | 7.11362 ± 0.0278831 (W 0.0141243) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.6507 ± 0.188084 (W 0.0561216) | 15.2191 ± 0.13444 (W 0.12144) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.153365 ± 0.00101253 (W 0.00159136) | 0.31927 ± 0.00435878 (W 0.0163567) | 0.216623 ± 0.000511892 (W 0.00166612) | 🔵 colmat 2.08× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.354469 ± 0.00258487 (W 0.00188402) | 0.415977 ± 0.0140578 (W 0.0139673) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.161715 ± 0.000427239 (W 0.00105846) | 0.34773 ± 0.018702 (W 0.0221252) | 0.220233 ± 0.000542801 (W 0.00198657) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.359749 ± 0.00303897 (W 0.00163354) | 0.376558 ± 0.0200201 (W 0.0185739) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.568372 ± 0.00291892 (W 0.00401551) | 1.26112 ± 0.0111471 (W 0.0451836) | 0.810505 ± 0.00261242 (W 0.00515931) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 1.41172 ± 0.00893672 (W 0.0101053) | 1.83988 ± 0.0112146 (W 0.0404401) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.600832 ± 0.0022037 (W 0.00358062) | 1.29315 ± 0.0282378 (W 0.0291115) | 0.826113 ± 0.00470965 (W 0.00358283) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.4086 ± 0.0091634 (W 0.00434498) | 1.396 ± 0.0100777 (W 0.0388674) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.20866 ± 0.00451001 (W 0.00372511) | 1.75466 ± 0.0194353 (W 0.0409403) | 2.52865 ± 0.241369 (W 0.0174667) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.83968 ± 0.0111402 (W 0.00330576) | 1.99192 ± 0.155856 (W 0.0384254) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.25774 ± 0.00865544 (W 0.0072432) | 4.15604 ± 0.0530044 (W 0.043364) | 5.2903 ± 0.102073 (W 0.0372416) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.68759 ± 0.0148582 (W 0.0265626) | 5.14599 ± 0.0263738 (W 0.0442653) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.084138 ± 0.000626091 (W 0.000541456) | 0.165465 ± 0.0172665 (W 0.0126901) | 0.165904 ± 0.000715703 (W 0.000974348) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.106916 ± 0.000942055 (W 0.000535697) | 0.196234 ± 0.00175777 (W 0.0128444) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.079807 ± 0.000326584 (W 0.000680243) | 0.186244 ± 0.0191396 (W 0.0174187) | 0.143566 ± 0.0014388 (W 0.00107) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.102286 ± 0.000914724 (W 0.000560518) | 0.180574 ± 0.00287651 (W 0.0191305) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.276711 ± 0.000787902 (W 0.00397355) | 0.509754 ± 0.00561223 (W 0.01985) | 0.541873 ± 0.00286621 (W 0.00318918) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.369898 ± 0.000474271 (W 0.00113945) | 0.64903 ± 0.00425326 (W 0.0273025) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.279781 ± 0.00120558 (W 0.00164967) | 0.535653 ± 0.0264386 (W 0.031998) | 0.552222 ± 0.00150263 (W 0.00218486) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.347149 ± 0.00541434 (W 0.002428) | 0.580522 ± 0.0159003 (W 0.018496) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.47221 ± 0.0285144 (W 0.00778455) | 5.46515 ± 0.0795334 (W 0.0734351) | 3.03443 ± 0.0305053 (W 0.00983711) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.16379 ± 0.0124406 (W 0.0086684) | 5.97067 ± 0.0231578 (W 0.117761) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.35051 ± 0.0106631 (W 0.00669607) | 12.2565 ± 0.0503283 (W 0.113963) | 6.93074 ± 0.0111141 (W 0.0112295) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.34922 ± 0.0123211 (W 0.021876) | 14.3138 ± 0.0944781 (W 0.0784302) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.151135 ± 0.000323471 (W 0.000630364) | 0.29014 ± 0.0142493 (W 0.012885) | 0.226093 ± 0.000686367 (W 0.00143753) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.191604 ± 0.000475079 (W 0.00156689) | 0.353319 ± 0.0125649 (W 0.0136717) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.157595 ± 0.000321403 (W 0.000762542) | 0.30878 ± 0.0160301 (W 0.0163877) | 0.231463 ± 0.000814394 (W 0.00138161) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.362309 ± 0.00106419 (W 0.00169955) | 0.325609 ± 0.0202866 (W 0.0174289) | - | 🔴 colmat 1.11× slower than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.554983 ± 0.00120786 (W 0.00245312) | 1.20761 ± 0.022992 (W 0.0557801) | 0.791446 ± 0.0091711 (W 0.00455916) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 1.41061 ± 0.00566561 (W 0.00384065) | 1.62512 ± 0.0364947 (W 0.0455592) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.582642 ± 0.00127365 (W 0.0033812) | 1.20243 ± 0.0222632 (W 0.0461816) | 0.804485 ± 0.00131133 (W 0.00277188) | 🔵 colmat 2.06× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.38126 ± 0.00291803 (W 0.00419633) | 1.29619 ± 0.0214162 (W 0.0397997) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.21484 ± 0.0346527 (W 0.0285279) | 38.1208 ± 0.125536 (W 0.648394) | - | 🔵 colmat 4.64× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 16.6143 ± 0.147077 (W 0.0515768) | 22.6196 ± 1.31691 (W 0.351962) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 29.6243 ± 0.0718983 (W 0.40528) | 86.53 ± 0.309942 (W 0.752546) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 42.6895 ± 0.449454 (W 0.345507) | 72.8542 ± 2.53568 (W 0.382111) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.429186 ± 0.00121888 (W 0.00172147) | 0.731827 ± 0.00903272 (W 0.0186626) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.833404 ± 0.00768402 (W 0.00338122) | 0.733976 ± 0.00294048 (W 0.00750287) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.407297 ± 0.000685006 (W 0.00223276) | 0.718947 ± 0.0130187 (W 0.0186499) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.824514 ± 0.00227651 (W 0.00379282) | 0.642179 ± 0.00512682 (W 0.00642728) | - | 🔴 colmat 1.28× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.4583 ± 0.000687309 (W 0.00438878) | 2.75048 ± 0.0120449 (W 0.0286067) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.2512 ± 0.013172 (W 0.00417423) | 2.63291 ± 0.0200627 (W 0.0106369) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.52866 ± 0.00282303 (W 0.00356798) | 2.74538 ± 0.0267463 (W 0.0268937) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.19758 ± 0.0103769 (W 0.00429555) | 2.42359 ± 0.0172129 (W 0.0285264) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.3834 ± 0.0266461 (W 0.00856682) | 6.29321 ± 0.176537 (W 0.0866463) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 5.26874 ± 0.0374049 (W 0.0386584) | 9.55697 ± 0.756996 (W 0.0539164) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.55837 ± 0.0208783 (W 0.0135897) | 14.505 ± 0.0487719 (W 0.30068) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.6063 ± 0.202441 (W 0.0573315) | 32.257 ± 2.14581 (W 0.103548) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.217683 ± 0.000671789 (W 0.00130492) | 0.810584 ± 0.0050028 (W 0.0696755) | - | 🔵 colmat 3.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.252252 ± 0.000130512 (W 0.0013346) | 0.412277 ± 0.00517144 (W 0.0136741) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.193104 ± 0.000685055 (W 0.000998449) | 0.65465 ± 0.00367943 (W 0.0785475) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.226563 ± 0.000483977 (W 0.00145085) | 0.374878 ± 0.0125751 (W 0.00854768) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.703098 ± 0.00232552 (W 0.00217314) | 1.97696 ± 0.0963809 (W 0.116119) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.97213 ± 0.00132122 (W 0.00397037) | 1.18794 ± 0.0163419 (W 0.0230929) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.662829 ± 0.000585603 (W 0.00244358) | 1.97137 ± 0.0934125 (W 0.0749119) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.10783 ± 0.00460979 (W 0.0128777) | 1.09496 ± 0.0102533 (W 0.0132316) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.50366 ± 0.0206798 (W 0.0182762) | 31.8556 ± 0.966861 (W 0.422572) | - | 🔵 colmat 3.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.1629 ± 0.0721093 (W 0.0680496) | 20.2986 ± 1.02499 (W 0.106039) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 29.997 ± 0.242357 (W 0.236588) | 74.3503 ± 0.774543 (W 0.415312) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.6632 ± 0.172561 (W 0.0963357) | 72.258 ± 4.55504 (W 0.940163) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.370038 ± 0.00297635 (W 0.00156273) | 0.728218 ± 0.00565567 (W 0.0191358) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.834154 ± 0.00767737 (W 0.00269556) | 0.660849 ± 0.00537155 (W 0.00778236) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.397227 ± 0.00092483 (W 0.00192993) | 0.718377 ± 0.0102836 (W 0.0165091) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.826984 ± 0.00285977 (W 0.00442189) | 0.63351 ± 0.0160067 (W 0.010265) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.4243 ± 0.00180632 (W 0.00219304) | 2.77955 ± 0.0171756 (W 0.0291078) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.11305 ± 0.0215063 (W 0.00494448) | 2.5108 ± 0.00235211 (W 0.0203543) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.47932 ± 0.00381263 (W 0.00373124) | 2.76429 ± 0.0207785 (W 0.0324088) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.18564 ± 0.0139472 (W 0.0115683) | 2.40229 ± 0.0255447 (W 0.0232346) | - | 🔴 colmat 1.33× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.9843 ± 0.0189201 (W 0.00785675) | 10.2869 ± 0.0118868 (W 0.075993) | 6.80076 ± 0.00778714 (W 0.00900677) | 🔵 colmat 1.47× faster than `faer` | · |  |
| `lu/n1024/b1 [api-inclusive]` | 14.6118 ± 0.193268 (W 0.033142) | 11.7689 ± 0.133295 (W 0.093592) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 21.0269 ± 0.026872 (W 0.0507396) | 27.0585 ± 0.289411 (W 0.344159) | 20.4653 ± 0.0479385 (W 0.0132259) | 🔵 colmat 1.29× faster than `faer` | · |  |
| `lu/n1536/b1 [api-inclusive]` | 39.3466 ± 0.193267 (W 0.187426) | 49.2795 ± 0.517419 (W 0.412805) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.339529 ± 0.00156772 (W 0.001151) | 0.573572 ± 0.0059839 (W 0.00940506) | 0.416367 ± 0.000297153 (W 0.0019388) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.770296 ± 0.00304622 (W 0.00306217) | 0.735207 ± 0.00223249 (W 0.00586803) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.352969 ± 0.00202781 (W 0.00151829) | 0.572282 ± 0.00138721 (W 0.0090347) | 0.416907 ± 0.00206875 (W 0.00275571) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.769295 ± 0.00189021 (W 0.00151128) | 0.63128 ± 0.00610924 (W 0.00746321) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.34459 ± 0.00364872 (W 0.00394037) | 2.17956 ± 0.00882105 (W 0.0183297) | 1.32093 ± 0.00140669 (W 0.00352323) | 🔵 colmat 1.62× faster than `faer` | · |  |
| `lu/n511/b1 [api-inclusive]` | 3.00429 ± 0.0296986 (W 0.00743822) | 2.62 ± 0.00873222 (W 0.0144378) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.3897 ± 0.00404801 (W 0.00258923) | 2.17043 ± 0.018226 (W 0.0359975) | 1.33107 ± 0.00121193 (W 0.00296416) | 🔵 colmat 1.56× faster than `faer` | · |  |
| `lu/n513/b1 [api-inclusive]` | 2.92558 ± 0.00986752 (W 0.00269643) | 2.42839 ± 0.0212835 (W 0.0200358) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.56987 ± 0.150058 (W 0.00912873) | 4.16237 ± 0.0656398 (W 0.0544812) | 4.66199 ± 0.0252933 (W 0.0104732) | 🔵 colmat 1.17× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.48603 ± 0.029795 (W 0.021474) | 4.79942 ± 0.0564281 (W 0.0663183) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.67775 ± 0.0116119 (W 0.0123927) | 10.8184 ± 0.0388772 (W 0.0945955) | 13.0993 ± 0.00848056 (W 0.0196015) | 🔵 colmat 1.12× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 19.9991 ± 0.0694031 (W 0.0454846) | 23.1254 ± 0.13367 (W 0.13777) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.208754 ± 0.00182175 (W 0.00127221) | 0.33908 ± 0.000639153 (W 0.0155527) | 0.392607 ± 0.00207806 (W 0.00261676) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.252053 ± 0.00137735 (W 0.00140578) | 0.408107 ± 0.012682 (W 0.0143515) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.189614 ± 0.000496622 (W 0.000949805) | 0.32844 ± 0.00334264 (W 0.0175949) | 0.249052 ± 0.00171767 (W 0.00204269) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.225813 ± 0.000644903 (W 0.001565) | 0.380678 ± 0.00485902 (W 0.0149194) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.697719 ± 0.00118895 (W 0.00127526) | 0.975759 ± 0.0135748 (W 0.020964) | 1.08265 ± 0.00282252 (W 0.00225485) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.864702 ± 0.00192838 (W 0.00174226) | 1.20801 ± 0.0277005 (W 0.0264434) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.662019 ± 0.00337038 (W 0.00138099) | 0.95709 ± 0.00810358 (W 0.0253773) | 0.931671 ± 0.00123121 (W 0.00232162) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.98133 ± 0.000770052 (W 0.00336454) | 1.10237 ± 0.00494988 (W 0.00769976) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.90608 ± 0.00940364 (W 0.00858765) | 10.1043 ± 0.0350957 (W 0.0629803) | 6.83699 ± 0.0147202 (W 0.0088528) | 🔵 colmat 1.46× faster than `faer` | · |  |
| `solve/n1024/b1 [api-inclusive]` | 8.6862 ± 0.0126396 (W 0.0166174) | 11.539 ± 0.0867343 (W 0.0621285) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 21.1088 ± 0.0595391 (W 0.0281812) | 26.7054 ± 0.126248 (W 0.199211) | 21.0955 ± 0.0394464 (W 0.0174025) | 🔵 colmat 1.27× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 39.4197 ± 0.131846 (W 0.120157) | 50.0982 ± 0.808442 (W 0.230634) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.333229 ± 0.000374513 (W 0.00172765) | 0.571252 ± 0.00465784 (W 0.0105089) | 0.415107 ± 0.00203608 (W 0.0020786) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.760287 ± 0.000912102 (W 0.00336455) | 0.65856 ± 0.00899725 (W 0.00808903) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.343239 ± 0.00177583 (W 0.00135069) | 0.564963 ± 0.00497991 (W 0.0120513) | 0.422586 ± 0.000601753 (W 0.00236343) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.766096 ± 0.00482094 (W 0.00315559) | 0.6248 ± 0.00539775 (W 0.00887365) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.31177 ± 0.0028696 (W 0.00424524) | 2.18653 ± 0.00468526 (W 0.0163117) | 1.31278 ± 0.00182183 (W 0.00431519) | 🔵 colmat 1.67× faster than `faer` | · |  |
| `solve/n511/b1 [api-inclusive]` | 2.84404 ± 0.013245 (W 0.00744631) | 2.48856 ± 0.0143275 (W 0.0180573) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.35231 ± 0.00922468 (W 0.00320237) | 2.19094 ± 0.015001 (W 0.0311502) | 1.32326 ± 0.00372024 (W 0.0048697) | 🔵 colmat 1.62× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 2.91224 ± 0.0245715 (W 0.0037471) | 2.40965 ± 0.0217087 (W 0.0223514) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15077 ± 0.00440512 (W 0.00686495) | 3.15369 ± 0.00493376 (W 0.00650462) | 3.78328 ± 0.0130817 (W 0.0114009) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.3115 ± 0.0055242 (W 0.027515) | 11.3837 ± 0.00374844 (W 0.0207038) | 12.3861 ± 0.0231603 (W 0.0300294) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.14632 ± 0.0048953 (W 0.00766551) | 3.14788 ± 0.00275422 (W 0.00571385) | 3.77046 ± 0.00945313 (W 0.0305026) | · | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.2958 ± 0.00787961 (W 0.0365843) | 11.3528 ± 0.0289872 (W 0.0168169) | 12.3706 ± 0.0195746 (W 0.0179571) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0509 ± 0.0110834 (W 0.0101805) | 12.0193 ± 0.0169693 (W 0.0112872) | 15.1809 ± 0.0506154 (W 0.0124923) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.8599 ± 0.0317094 (W 0.019223) | 40.7079 ± 0.0520338 (W 0.0207476) | 50.1251 ± 0.20776 (W 0.0161236) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0559 ± 0.00307074 (W 0.00549932) | 12.0374 ± 0.00557474 (W 0.0170944) | 15.2363 ± 0.0504316 (W 0.0130539) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.7758 ± 0.08281 (W 0.0142123) | 40.6613 ± 0.0631359 (W 0.0148093) | 50.3381 ± 0.230846 (W 0.0110344) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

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
- measured binary SHA-256: `64aa6bc7211d8c733f63d36deb4163a6b6597706e76f4c1d7c272571a5d1157d`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-openblas-t8-all --regimes linalg-large,gemm-large,linalg-boundary`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T102521Z-p276.2-large-openblas-t8-all/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2946507.831 kHz, median 2970039.0 kHz; max 52.125 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 2248 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (89 sample(s) across 9 cell(s); recorded; run kept).**
</details>

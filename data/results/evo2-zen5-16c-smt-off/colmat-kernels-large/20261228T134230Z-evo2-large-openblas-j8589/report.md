# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T13:52:29.548585Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.76%, worst 119.31% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 80 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 1.39%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.61842 ± 2.47937 (W 0.00944601) | 32.0879 ± 1.28683 (W 0.989159) | - | 🔵 colmat 8.87× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 5.80001 ± 0.256452 (W 0.109072) | 19.0569 ± 0.213388 (W 0.954335) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.44087 ± 0.0558557 (W 0.108616) | 73.796 ± 1.0019 (W 2.41997) | - | 🔵 colmat 8.74× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 20.6366 ± 0.368003 (W 0.611196) | 40.6379 ± 0.322228 (W 0.607711) | - | 🔵 colmat 1.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.31033 ± 0.00224414 (W 0.00898402) | 0.729797 ± 0.0561466 (W 0.0521463) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.483315 ± 0.00214719 (W 0.00373521) | 0.575732 ± 0.0159375 (W 0.0374838) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.264631 ± 0.001436 (W 0.00166601) | 0.838282 ± 0.0218887 (W 0.0269351) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.482624 ± 0.00222026 (W 0.00222581) | 0.575452 ± 0.0317306 (W 0.0153053) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.944648 ± 0.0019946 (W 0.00406208) | 3.49867 ± 0.0943784 (W 0.106378) | - | 🔵 colmat 3.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 2.07156 ± 0.0139109 (W 0.0077371) | 2.85993 ± 0.0589819 (W 0.0575862) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.995878 ± 0.0645958 (W 0.00615141) | 3.5685 ± 0.0468952 (W 0.0708536) | - | 🔵 colmat 3.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 2.04564 ± 0.00499153 (W 0.00482564) | 2.40303 ± 0.0504487 (W 0.0526334) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.29771 ± 0.0261971 (W 0.00603364) | 4.11091 ± 0.031499 (W 0.0646541) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.37231 ± 0.0145659 (W 0.0174469) | 7.25341 ± 0.172962 (W 0.134535) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.00714 ± 0.0164243 (W 0.0225516) | 7.42858 ± 0.306877 (W 0.675994) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 5.72963 ± 0.237543 (W 0.15692) | 15.4767 ± 0.0552477 (W 0.172249) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.099817 ± 0.00132576 (W 0.000700962) | 0.336269 ± 0.0142953 (W 0.0509738) | - | 🔵 colmat 3.37× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.119707 ± 0.000595136 (W 0.000627257) | 0.248612 ± 0.0134754 (W 0.00795932) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.092127 ± 0.000524436 (W 0.000695212) | 0.414137 ± 0.0428405 (W 0.0602545) | - | 🔵 colmat 4.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.115386 ± 0.00163561 (W 0.00105199) | 0.230753 ± 0.00790633 (W 0.0127387) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.34135 ± 0.00254104 (W 0.00258157) | 1.19128 ± 0.0367 (W 0.0486774) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.466225 ± 0.00113119 (W 0.00375528) | 1.1174 ± 0.0327741 (W 0.0238539) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.32784 ± 0.00211236 (W 0.00209339) | 1.25994 ± 0.0124411 (W 0.0385236) | - | 🔵 colmat 3.84× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.535852 ± 0.00891186 (W 0.00461838) | 1.08533 ± 0.0859606 (W 0.200278) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.10985 ± 0.0261676 (W 0.00924831) | 26.9018 ± 0.205545 (W 0.837395) | - | 🔵 colmat 8.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.18926 ± 0.274872 (W 0.0344424) | 18.114 ± 0.0529099 (W 0.380589) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 7.59914 ± 0.06229 (W 0.0412615) | 62.2939 ± 0.875826 (W 1.51226) | - | 🔵 colmat 8.20× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.3141 ± 0.28097 (W 0.337927) | 39.4765 ± 0.113143 (W 0.671566) | - | 🔵 colmat 2.97× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.235153 ± 0.00202088 (W 0.00189228) | 0.722627 ± 0.025918 (W 0.0265278) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.30538 ± 0.00703252 (W 0.00217623) | 0.497994 ± 0.000672637 (W 0.0249113) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.269551 ± 0.00135397 (W 0.00201534) | 0.746996 ± 0.0289796 (W 0.0256868) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.487774 ± 0.00201464 (W 0.00353698) | 0.523093 ± 0.00614213 (W 0.0122676) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.88431 ± 0.00408949 (W 0.00469889) | 3.19314 ± 0.268645 (W 0.106132) | - | 🔵 colmat 3.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.9634 ± 0.0146108 (W 0.00479155) | 2.48439 ± 0.0637721 (W 0.0457248) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.93808 ± 0.00602743 (W 0.00321676) | 3.33107 ± 0.110555 (W 0.0593728) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.95587 ± 0.0214434 (W 0.00530844) | 2.31223 ± 0.343408 (W 0.0436481) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.09626 ± 0.00361918 (W 0.0443028) | 9.2584 ± 0.0393387 (W 0.148285) | 4.77975 ± 0.222709 (W 0.119657) | 🔵 colmat 2.99× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 7.20344 ± 0.0515074 (W 0.0463648) | 10.5236 ± 0.290105 (W 0.598023) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 7.33925 ± 0.51082 (W 0.0610392) | 18.3077 ± 0.105214 (W 0.132366) | 9.37932 ± 0.48009 (W 0.47737) | 🔵 colmat 2.49× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1536/b1 [api-inclusive]` | 17.1731 ± 0.148684 (W 0.231056) | 22.6546 ± 0.827315 (W 2.13587) | - | 🔵 colmat 1.32× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.194974 ± 0.0010919 (W 0.00270235) | 0.473195 ± 0.00440936 (W 0.0346457) | 0.218943 ± 0.0010323 (W 0.00243194) | 🔵 colmat 2.43× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.436566 ± 0.00359611 (W 0.0031339) | 0.572481 ± 0.0181444 (W 0.0440545) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.203893 ± 0.00204035 (W 0.00211047) | 0.506604 ± 0.0228581 (W 0.0129194) | 0.221833 ± 0.000360046 (W 0.0017909) | 🔵 colmat 2.48× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.437926 ± 0.00343321 (W 0.042186) | 0.574462 ± 0.0278385 (W 0.0247996) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.775775 ± 0.000401528 (W 0.00479183) | 2.14194 ± 0.0663425 (W 0.0527726) | 1.9746 ± 0.0101456 (W 0.0820381) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n511/b1 [api-inclusive]` | 1.83667 ± 0.00727862 (W 0.00898412) | 2.91163 ± 0.211727 (W 0.0720453) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.837582 ± 0.00780817 (W 0.00497271) | 2.19052 ± 0.0427178 (W 0.0699096) | 1.96741 ± 0.00388654 (W 0.0210161) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 2.35× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.82083 ± 0.0115358 (W 0.00580279) | 2.42187 ± 0.0837842 (W 0.0561752) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.02141 ± 0.0274682 (W 0.00364934) | 2.55285 ± 0.0320928 (W 0.0484702) | 2.99761 ± 0.131894 (W 0.0408669) | 🔵 colmat 2.50× faster than `faer` | 🔵 colmat 2.93× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.0039 ± 0.0140198 (W 0.00437209) | 3.36738 ± 0.0066792 (W 0.0426958) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.43126 ± 0.110274 (W 0.357351) | 4.60051 ± 0.00215868 (W 0.110195) | 5.69722 ± 0.343506 (W 0.0334161) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 2.34× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.6645 ± 0.0107329 (W 0.0126038) | 6.36606 ± 0.0635024 (W 0.0801512) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.087997 ± 0.000759803 (W 0.000490699) | 0.182074 ± 0.0122917 (W 0.00938459) | 0.167465 ± 0.000477528 (W 0.000964365) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.119656 ± 0.000467155 (W 0.000795359) | 0.258241 ± 0.00547653 (W 0.01176) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.085527 ± 0.000990712 (W 0.000965499) | 0.192764 ± 0.00277282 (W 0.0100713) | 0.143595 ± 0.000656531 (W 0.000810111) | 🔵 colmat 2.25× faster than `faer` | 🔵 colmat 1.68× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.114056 ± 0.00081117 (W 0.000640166) | 0.232472 ± 0.0021224 (W 0.01159) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.29961 ± 0.00107932 (W 0.00173213) | 0.856573 ± 0.0362653 (W 0.0309812) | 0.547353 ± 0.00245803 (W 0.00241364) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.455835 ± 0.000652712 (W 0.00197504) | 1.13886 ± 0.0289336 (W 0.0240605) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.303051 ± 0.000818505 (W 0.00217076) | 0.877162 ± 0.0230277 (W 0.0164771) | 0.552812 ± 0.00341074 (W 0.0022284) | 🔵 colmat 2.89× faster than `faer` | 🔵 colmat 1.82× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.436426 ± 0.00173598 (W 0.00218561) | 1.04615 ± 0.0150287 (W 0.0061698) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.4266 ± 0.00757438 (W 0.00744186) | 8.15387 ± 0.00366155 (W 0.17383) | 4.3099 ± 0.0238451 (W 0.015178) | 🔵 colmat 3.36× faster than `faer` | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.77615 ± 0.0340736 (W 0.0114703) | 10.2564 ± 0.170868 (W 0.513603) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.14475 ± 0.00818851 (W 0.0429815) | 16.9765 ± 0.218351 (W 1.10175) | 7.72153 ± 1.66077 (W 0.905007) | 🔵 colmat 2.76× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1536/b1 [api-inclusive]` | 9.70662 ± 0.17143 (W 0.316397) | 21.3295 ± 0.347901 (W 0.463631) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195994 ± 0.00221985 (W 0.00190411) | 0.425166 ± 0.021283 (W 0.0162763) | 0.788684 ± 0.00843545 (W 0.0085959) | 🔵 colmat 2.17× faster than `faer` | 🔵 colmat 4.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.436115 ± 0.00394466 (W 0.00357234) | 0.503344 ± 0.00659283 (W 0.02691) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.199813 ± 0.000303052 (W 0.000820911) | 0.452125 ± 0.0222322 (W 0.0154233) | 0.813345 ± 0.00568417 (W 0.00736087) | 🔵 colmat 2.26× faster than `faer` | 🔵 colmat 4.07× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.440426 ± 0.106317 (W 0.00340313) | 0.507504 ± 0.0129054 (W 0.0211938) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.738007 ± 0.00502323 (W 0.00422385) | 1.86204 ± 0.0268122 (W 0.0572332) | 1.84057 ± 0.125432 (W 0.0147637) | 🔵 colmat 2.52× faster than `faer` | 🔵 colmat 2.49× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.7694 ± 0.0133214 (W 0.00407599) | 2.45132 ± 0.0105903 (W 0.0486049) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.750477 ± 0.00142603 (W 0.0039286) | 1.98703 ± 0.0313836 (W 0.0423249) | 1.84595 ± 0.0332537 (W 0.0212174) | 🔵 colmat 2.65× faster than `faer` | 🔵 colmat 2.46× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.73707 ± 0.00612919 (W 0.00413459) | 2.34834 ± 0.0642057 (W 0.0631313) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.76608 ± 0.461921 (W 0.0974377) | 35.7447 ± 1.03511 (W 0.453719) | - | 🔵 colmat 4.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 17.3561 ± 0.0541422 (W 0.331142) | 23.6108 ± 0.30418 (W 0.531307) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 24.4147 ± 0.365989 (W 0.297752) | 78.2474 ± 0.101065 (W 1.81676) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 40.9573 ± 0.250748 (W 0.311866) | 71.0376 ± 3.09589 (W 0.684505) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.59227 ± 0.00228032 (W 0.00450743) | 1.02968 ± 0.0318367 (W 0.0494005) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 1.03359 ± 0.00305739 (W 0.00503154) | 1.04628 ± 0.0501633 (W 0.0259258) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.547333 ± 0.0029978 (W 0.0024299) | 1.0275 ± 0.0261439 (W 0.049474) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 1.01931 ± 0.00273434 (W 0.00427922) | 0.959658 ± 0.0381065 (W 0.0844177) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 2.0467 ± 0.0448035 (W 0.00559806) | 4.28681 ± 0.0984673 (W 0.108557) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.88587 ± 0.0481597 (W 0.0139313) | 4.31148 ± 0.0819253 (W 0.0589397) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.12484 ± 0.00843318 (W 0.00955409) | 4.34904 ± 0.0625593 (W 0.105522) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.93742 ± 0.0115929 (W 0.014878) | 4.00418 ± 0.117912 (W 0.0763588) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.0038 ± 0.00727969 (W 0.0102553) | 6.3159 ± 0.122756 (W 0.256188) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.00882 ± 0.142751 (W 0.0673015) | 11.9323 ± 2.58633 (W 0.291554) | - | 🔵 colmat 2.38× faster than `faer` (marginal: spread 0.70 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 7.28108 ± 0.0836994 (W 0.0365858) | 13.2397 ± 0.103056 (W 0.960601) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 20.2511 ± 0.0335619 (W 0.115182) | 31.3744 ± 1.40197 (W 0.673707) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.249982 ± 0.000841982 (W 0.000880883) | 0.784415 ± 0.0179524 (W 0.0865108) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.3107 ± 0.00450285 (W 0.00177857) | 0.476475 ± 0.012775 (W 0.0109863) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.233212 ± 0.000591219 (W 0.00121146) | 0.813533 ± 0.00195165 (W 0.0836233) | - | 🔵 colmat 3.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.283951 ± 0.00293055 (W 0.00210868) | 0.455915 ± 0.0112917 (W 0.0142446) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.763535 ± 0.0030864 (W 0.00311908) | 2.27166 ± 0.107157 (W 0.145868) | - | 🔵 colmat 2.98× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.19322 ± 0.00596661 (W 0.00957288) | 1.75033 ± 0.0258828 (W 0.0392179) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.733616 ± 0.00387802 (W 0.00391728) | 2.28827 ± 0.0103166 (W 0.081798) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.26774 ± 0.00904059 (W 0.0175568) | 1.62013 ± 0.0555412 (W 0.0842614) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.20697 ± 0.0269015 (W 0.044467) | 29.8396 ± 0.157592 (W 1.12127) | - | 🔵 colmat 4.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 11.6585 ± 0.0618489 (W 0.0320018) | 22.83 ± 0.28748 (W 0.171515) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 23.3902 ± 0.114852 (W 1.12569) | 70.5321 ± 0.454947 (W 1.56161) | - | 🔵 colmat 3.02× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 40.876 ± 0.718469 (W 0.817616) | 70.0772 ± 0.897577 (W 0.275112) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.472984 ± 0.00156621 (W 0.00326726) | 0.948849 ± 0.0147838 (W 0.032212) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 1.00534 ± 0.00531531 (W 0.00478253) | 0.891861 ± 0.00676342 (W 0.0246423) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.525113 ± 0.00443015 (W 0.00219331) | 0.919231 ± 0.0378691 (W 0.02922) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.996638 ± 0.00609963 (W 0.0148984) | 0.91909 ± 0.00994254 (W 0.0238941) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.70728 ± 0.0027345 (W 0.00398011) | 4.07935 ± 0.0365687 (W 0.0813114) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.60297 ± 0.0188208 (W 0.00716219) | 3.79636 ± 0.0340268 (W 0.0448388) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.81002 ± 0.00568285 (W 0.00541033) | 4.18461 ± 0.471052 (W 0.686957) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 3.71076 ± 0.011703 (W 0.00815062) | 5.43271 ± 0.0396325 (W 0.056654) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.28679 ± 0.156793 (W 0.165932) | 13.4263 ± 0.064479 (W 0.224483) | 7.64151 ± 0.139429 (W 0.697427) | 🔵 colmat 1.84× faster than `faer` | · |  |
| `lu/n1024/b1 [api-inclusive]` | 15.6866 ± 0.360019 (W 0.164777) | 15.896 ± 0.0886315 (W 0.289515) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 17.487 ± 0.026619 (W 0.170206) | 29.2272 ± 0.0827115 (W 0.243288) | 16.7394 ± 0.335204 (W 1.28733) | 🔵 colmat 1.67× faster than `faer` | · |  |
| `lu/n1536/b1 [api-inclusive]` | 37.2656 ± 0.245512 (W 0.650419) | 51.8663 ± 0.867458 (W 0.929916) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.444656 ± 0.00334445 (W 0.00414577) | 0.861853 ± 0.0272632 (W 0.0282591) | 0.939 ± 0.00441648 (W 0.00559742) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.975619 ± 0.00378413 (W 0.0655105) | 1.06094 ± 0.0498749 (W 0.032369) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.468235 ± 0.00210339 (W 0.0024407) | 0.821134 ± 0.0310484 (W 0.0273209) | 0.946529 ± 0.00533682 (W 0.00627555) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.960428 ± 0.0053278 (W 0.00398181) | 0.971947 ± 0.074722 (W 0.0370556) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 1.75445 ± 0.295003 (W 0.069621) | 3.57293 ± 0.293222 (W 0.045985) | 2.08845 ± 0.00621491 (W 0.0110536) | 🔵 colmat 2.04× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n511/b1 [api-inclusive]` | 3.6864 ± 0.0530248 (W 0.00894201) | 4.31979 ± 0.0497452 (W 0.0945243) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.79465 ± 0.00742741 (W 0.00618257) | 3.52564 ± 0.0667458 (W 0.0555336) | 2.11259 ± 0.00980932 (W 0.00972372) | 🔵 colmat 1.96× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 3.64134 ± 0.0140437 (W 0.00646886) | 4.06104 ± 0.195121 (W 0.0538516) | - | 🔵 colmat 1.12× faster than `faer` (marginal: spread 0.88 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.63763 ± 0.0956709 (W 0.009585) | 4.33782 ± 0.131199 (W 0.60686) | 4.17468 ± 0.0717033 (W 0.134777) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.30286 ± 0.0832873 (W 0.0115796) | 5.33866 ± 0.138524 (W 0.0797209) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.83167 ± 0.0193974 (W 0.0154551) | 8.90697 ± 0.108586 (W 0.0679564) | 9.29879 ± 0.019081 (W 0.00761137) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 18.527 ± 0.198857 (W 0.176386) | 22.8218 ± 0.247269 (W 0.370036) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.234442 ± 0.00078015 (W 0.00151619) | 0.374418 ± 0.00746565 (W 0.015771) | 0.449006 ± 0.00226554 (W 0.00254712) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.30175 ± 0.00205254 (W 0.00166716) | 0.490014 ± 0.0082497 (W 0.0131461) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.223022 ± 0.00067572 (W 0.00209764) | 0.381088 ± 0.0045056 (W 0.00860232) | 0.451366 ± 0.00088772 (W 0.00256427) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.28636 ± 0.00149663 (W 0.00193184) | 0.460865 ± 0.0106158 (W 0.0195216) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.739817 ± 0.0052286 (W 0.00261763) | 1.40703 ± 0.0485415 (W 0.0677317) | 1.66496 ± 0.0183613 (W 0.00569283) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.05828 ± 0.00626978 (W 0.00256001) | 1.75356 ± 0.0449477 (W 0.0333902) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.713546 ± 0.00422774 (W 0.00339951) | 1.34949 ± 0.0414095 (W 0.0384166) | 1.09635 ± 0.0054796 (W 0.00992241) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.1282 ± 0.00222218 (W 0.00425682) | 1.61893 ± 0.00834459 (W 0.0539632) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.40888 ± 0.0271168 (W 0.144104) | 11.7905 ± 0.0886762 (W 0.14534) | 7.05528 ± 0.200434 (W 0.0338907) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 9.71861 ± 1.13007 (W 0.970441) | 15.3629 ± 0.0552122 (W 0.220135) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 16.6003 ± 0.0493592 (W 0.0519809) | 27.4446 ± 0.2616 (W 1.13402) | 17.3044 ± 0.454415 (W 0.119447) | 🔵 colmat 1.65× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 36.5127 ± 0.267608 (W 0.32611) | 51.4714 ± 0.126272 (W 0.719604) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.422766 ± 0.000682574 (W 0.0050587) | 0.793085 ± 0.0424863 (W 0.0272133) | 0.911611 ± 0.00541124 (W 0.00479213) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.94062 ± 0.0072601 (W 0.00631841) | 0.925179 ± 0.0192048 (W 0.0298403) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.433016 ± 0.00162222 (W 0.00170808) | 0.779345 ± 0.0417326 (W 0.0353189) | 0.928355 ± 0.00201424 (W 0.0125544) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.93859 ± 0.00505521 (W 0.0213091) | 0.936894 ± 0.0239256 (W 0.0247843) | - | · | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.52617 ± 0.00529087 (W 0.00659026) | 3.26294 ± 0.0632269 (W 0.0311127) | 2.0031 ± 0.0653659 (W 0.0114855) | 🔵 colmat 2.14× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.35788 ± 0.0396812 (W 0.0228059) | 3.79456 ± 0.0624515 (W 0.0583909) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.54084 ± 0.0115094 (W 0.00516199) | 3.19316 ± 0.0713599 (W 0.0406113) | 2.03057 ± 0.00799526 (W 0.0129137) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 3.46039 ± 0.053782 (W 0.0649124) | 5.33475 ± 0.0147201 (W 0.048637) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.47113 ± 0.00795449 (W 0.0339991) | 2.57214 ± 0.20865 (W 0.214313) | 1.93553 ± 0.0040509 (W 0.00517249) | · | 🔴 colmat 1.28× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.61012 ± 0.0505869 (W 0.23399) | 6.62362 ± 0.127129 (W 0.143734) | 6.31709 ± 0.00832604 (W 0.0182001) | · | · |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.46284 ± 0.0783037 (W 0.0441002) | 2.56543 ± 0.128647 (W 0.293932) | 1.92585 ± 0.00678176 (W 0.00424009) | · | 🔴 colmat 1.28× slower than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.66277 ± 0.0304279 (W 0.0749545) | 6.70127 ± 0.0968554 (W 0.139631) | 6.31276 ± 0.0134552 (W 0.00879059) | · | 🔴 colmat 1.06× slower than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.14142 ± 0.0140616 (W 0.0183846) | 7.13472 ± 0.0370937 (W 0.0313497) | 7.77982 ± 0.0262151 (W 0.233394) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 22.5117 ± 0.182884 (W 0.431868) | 22.5072 ± 0.110262 (W 0.32143) | 25.4981 ± 0.0199858 (W 0.0637388) | · | 🔵 colmat 1.13× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.13616 ± 0.0337648 (W 0.0282399) | 7.0939 ± 0.0145075 (W 0.0627475) | 7.76654 ± 0.0119388 (W 0.0512419) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 22.6519 ± 0.495361 (W 0.253373) | 22.6408 ± 0.0170935 (W 0.36894) | 25.4366 ± 0.119373 (W 1.07363) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |

</details>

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
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/upstream-faer --label evo2-large-openblas-j8589 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T134230Z-evo2-large-openblas-j8589/`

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
- CPU sets: 16T -> `0-15`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2940844.95 kHz, median 2972891.0 kHz; max 56 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (9 cell(s), 2101 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (101 sample(s) across 9 cell(s); recorded; run kept).**
</details>

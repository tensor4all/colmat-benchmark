# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T13:31:34.228403Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.20%, worst 21.91% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 17 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 0.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.44324 ± 0.00687739 (W 0.00784464) | 39.9645 ± 0.553154 (W 1.33632) | - | 🔵 colmat 8.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 8.06084 ± 0.0702964 (W 0.0142242) | 15.8024 ± 0.0543984 (W 0.100019) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 13.8902 ± 0.0417056 (W 0.0800217) | 96.0297 ± 0.932032 (W 0.859323) | - | 🔵 colmat 6.91× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 23.1574 ± 0.363384 (W 0.126119) | 38.4652 ± 0.0148981 (W 0.133832) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.248452 ± 0.00174701 (W 0.00155509) | 0.521634 ± 0.00164257 (W 0.0116224) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.430986 ± 0.0103941 (W 0.00368028) | 0.418856 ± 0.005207 (W 0.0070426) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.241602 ± 0.00042145 (W 0.00118698) | 0.525593 ± 0.00790832 (W 0.00892435) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.429317 ± 0.00432078 (W 0.00376704) | 0.364728 ± 0.00412451 (W 0.00698192) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.913071 ± 0.00681748 (W 0.00228477) | 2.10666 ± 0.0174003 (W 0.0498746) | - | 🔵 colmat 2.31× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.79831 ± 0.0373931 (W 0.00526972) | 1.92661 ± 0.00757624 (W 0.0435887) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.987788 ± 0.0012437 (W 0.00197226) | 2.09939 ± 0.0098934 (W 0.0435142) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.79923 ± 0.00611106 (W 0.00475304) | 1.43332 ± 0.0137603 (W 0.0244407) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.95399 ± 0.00585122 (W 0.00461003) | 4.20682 ± 0.110347 (W 0.139569) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.82145 ± 0.0582529 (W 0.00595775) | 6.48259 ± 0.0629424 (W 0.043692) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.51435 ± 0.00402821 (W 0.00734958) | 9.53703 ± 0.0744829 (W 0.223062) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.81205 ± 0.0749097 (W 0.0476024) | 16.1497 ± 0.158194 (W 0.101509) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.094757 ± 0.000481906 (W 0.000937907) | 0.32095 ± 0.00398609 (W 0.0347358) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.111417 ± 0.000558146 (W 0.000518146) | 0.203743 ± 0.00173808 (W 0.00845623) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.084917 ± 0.00108711 (W 0.000398242) | 0.321949 ± 0.0352285 (W 0.0351296) | - | 🔵 colmat 3.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.106646 ± 0.001329 (W 0.000713597) | 0.184454 ± 0.00473051 (W 0.00576426) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.348429 ± 0.00107801 (W 0.00180996) | 0.853073 ± 0.0344522 (W 0.0360318) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.447336 ± 0.00883828 (W 0.00182486) | 0.664479 ± 0.00423677 (W 0.0107503) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.339159 ± 0.00197041 (W 0.00143587) | 0.94335 ± 0.0300544 (W 0.0622305) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.499124 ± 0.00863057 (W 0.00191938) | 0.59924 ± 0.00457388 (W 0.0155246) | - | 🔵 colmat 1.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.24955 ± 0.0179189 (W 0.0268665) | 29.6237 ± 0.314368 (W 1.03905) | - | 🔵 colmat 6.97× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.7867 ± 0.107109 (W 0.0360731) | 15.2662 ± 1.91744 (W 0.136658) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 13.875 ± 0.00270745 (W 0.0613594) | 70.3637 ± 0.745138 (W 1.20781) | - | 🔵 colmat 5.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.7726 ± 0.114732 (W 0.0657832) | 37.3861 ± 0.0227917 (W 0.15338) | - | 🔵 colmat 2.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195843 ± 0.00179395 (W 0.00141794) | 0.501993 ± 0.00896703 (W 0.0133978) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.264811 ± 0.00111198 (W 0.00159917) | 0.371908 ± 0.00165681 (W 0.00951017) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.237572 ± 0.000604676 (W 0.00115511) | 0.512454 ± 0.0119467 (W 0.0101706) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.433005 ± 0.0025148 (W 0.00310445) | 0.350589 ± 0.0099532 (W 0.00259906) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.877652 ± 0.00459502 (W 0.0027902) | 2.03804 ± 0.0298298 (W 0.0236062) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.77196 ± 0.0119754 (W 0.00515576) | 1.70137 ± 0.0262701 (W 0.0241001) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.93939 ± 0.0107204 (W 0.00545999) | 2.05485 ± 0.0321192 (W 0.0163096) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.7773 ± 0.0205647 (W 0.00639525) | 1.34169 ± 0.00236453 (W 0.0229874) | - | 🔴 colmat 1.32× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.7378 ± 0.00253554 (W 0.0043499) | 7.01463 ± 0.0872958 (W 0.103231) | 5.50108 ± 0.0376298 (W 0.00752051) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.47× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.75439 ± 0.0222908 (W 0.0248888) | 7.38948 ± 0.0754966 (W 0.121686) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.564 ± 0.0200298 (W 0.0268013) | 16.8149 ± 0.294254 (W 0.0817169) | 13.4198 ± 0.0293344 (W 0.00621899) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 19.2663 ± 0.154198 (W 0.102506) | 18.6781 ± 0.0156703 (W 0.126038) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.172485 ± 0.000377103 (W 0.00144357) | 0.32301 ± 0.00232239 (W 0.00828122) | 0.241103 ± 0.00012178 (W 0.00101903) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.374368 ± 0.00271216 (W 0.00235963) | 0.404527 ± 0.00220219 (W 0.00558666) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.181205 ± 0.000570024 (W 0.00095009) | 0.32248 ± 0.00219008 (W 0.00888525) | 0.244792 ± 0.00112 (W 0.00143007) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.374838 ± 0.0017043 (W 0.00218724) | 0.360778 ± 0.00318544 (W 0.00699088) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.745586 ± 0.00202248 (W 0.00241853) | 1.25095 ± 0.0084471 (W 0.0279636) | 1.17457 ± 0.00144565 (W 0.00351389) | 🔵 colmat 1.68× faster than `faer` | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 1.57434 ± 0.0163109 (W 0.00444187) | 1.9669 ± 0.0342329 (W 0.0423148) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.797194 ± 0.00068002 (W 0.00243218) | 1.30113 ± 0.0145248 (W 0.0284785) | 1.18329 ± 0.00173117 (W 0.00342261) | 🔵 colmat 1.63× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.57773 ± 0.007785 (W 0.00420486) | 1.3808 ± 0.00727738 (W 0.03006) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.90471 ± 0.000786435 (W 0.00291449) | 2.35518 ± 0.0545925 (W 0.0438041) | 3.27643 ± 0.151785 (W 0.00984664) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.45364 ± 0.0340367 (W 0.0159857) | 2.55601 ± 0.0179618 (W 0.0632734) | - | · | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.65603 ± 0.0118441 (W 0.00806916) | 6.54632 ± 0.037506 (W 0.0637438) | 8.54047 ± 0.0198652 (W 0.0104877) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.51× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.84306 ± 0.0217753 (W 0.0105809) | 7.26627 ± 0.0943702 (W 0.0960315) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.088227 ± 0.000336601 (W 0.000786822) | 0.176794 ± 0.00363096 (W 0.0112883) | 0.167735 ± 0.000869257 (W 0.00179179) | 🔵 colmat 2.00× faster than `faer` | 🔵 colmat 1.90× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.109947 ± 0.000535796 (W 0.000371641) | 0.206943 ± 0.00290676 (W 0.0112034) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083797 ± 0.000421565 (W 0.000456309) | 0.169764 ± 0.00285851 (W 0.00533357) | 0.144106 ± 0.000393243 (W 0.0025625) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.105466 ± 0.000758235 (W 0.000742717) | 0.188854 ± 0.00161374 (W 0.00843634) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.340489 ± 0.000740324 (W 0.0020348) | 0.528133 ± 0.0113914 (W 0.0226493) | 0.617129 ± 0.0025062 (W 0.00267118) | 🔵 colmat 1.55× faster than `faer` | 🔵 colmat 1.81× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.438776 ± 0.00888338 (W 0.00172803) | 0.656428 ± 0.00896761 (W 0.0201859) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.340369 ± 0.00118812 (W 0.000948393) | 0.546622 ± 0.00664823 (W 0.0116368) | 0.60097 ± 0.00168269 (W 0.00262175) | 🔵 colmat 1.61× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.396397 ± 0.00113147 (W 0.00187695) | 0.594741 ± 0.00401167 (W 0.017679) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.49095 ± 0.00562383 (W 0.0088344) | 6.41204 ± 0.0420845 (W 0.0998812) | 5.34682 ± 0.0361405 (W 0.017199) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 4.32533 ± 0.0111296 (W 0.0129829) | 6.69177 ± 0.0540364 (W 0.0824117) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 10.0831 ± 0.0270594 (W 0.0161582) | 15.8744 ± 0.0297837 (W 0.0897501) | 13.0849 ± 0.0547256 (W 0.0172797) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.4156 ± 0.0293021 (W 0.019982) | 17.8308 ± 0.162099 (W 0.140418) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.168464 ± 0.000267975 (W 0.00146803) | 0.29569 ± 0.00344565 (W 0.00916597) | 0.230832 ± 0.00105726 (W 0.0013392) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.376828 ± 0.0029647 (W 0.00327806) | 0.362718 ± 0.00241432 (W 0.00509919) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.175205 ± 0.000811756 (W 0.00120785) | 0.30456 ± 0.00347788 (W 0.00837901) | 0.234713 ± 0.000656542 (W 0.00104303) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.377688 ± 0.00335251 (W 0.00253884) | 0.344219 ± 0.0013502 (W 0.00595226) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.723665 ± 0.00819438 (W 0.00332315) | 1.15118 ± 0.02008 (W 0.0296895) | 1.13279 ± 0.00124101 (W 0.00453966) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 1.53191 ± 0.00214464 (W 0.00381779) | 1.63612 ± 0.0253781 (W 0.0420654) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.761096 ± 0.0050037 (W 0.00175953) | 1.21199 ± 0.013473 (W 0.0177117) | 1.13935 ± 0.00290595 (W 0.00627449) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.55054 ± 0.0186045 (W 0.005091) | 1.31522 ± 0.0105886 (W 0.0171151) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.228 ± 0.0185252 (W 0.0536452) | 51.5769 ± 0.760026 (W 2.47457) | - | 🔵 colmat 3.90× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 20.5443 ± 0.316023 (W 0.102855) | 25.2137 ± 0.144893 (W 0.267195) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 46.1854 ± 0.395647 (W 0.22486) | 120.292 ± 0.28699 (W 3.40526) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 57.1641 ± 0.250495 (W 0.0968527) | 92.7196 ± 9.95435 (W 0.814628) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.471705 ± 0.0104901 (W 0.00210121) | 0.738516 ± 0.00295864 (W 0.0101692) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.895341 ± 0.0021737 (W 0.00283247) | 0.794214 ± 0.00313541 (W 0.00873403) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.497224 ± 0.0143292 (W 0.00261918) | 0.751176 ± 0.00654343 (W 0.0167916) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.901261 ± 0.0229868 (W 0.00222053) | 0.720667 ± 0.0201034 (W 0.0159987) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 2.13171 ± 0.00577406 (W 0.00720346) | 3.22819 ± 0.0259006 (W 0.0357831) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.8927 ± 0.0560509 (W 0.00699208) | 3.26162 ± 0.0270132 (W 0.0390666) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.21205 ± 0.0143074 (W 0.0044724) | 3.26457 ± 0.0474571 (W 0.0281072) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.82132 ± 0.0317356 (W 0.00560706) | 3.11027 ± 0.0355386 (W 0.050546) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.81365 ± 0.0276377 (W 0.00437197) | 9.77706 ± 0.121383 (W 0.184082) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.4077 ± 0.0590483 (W 0.0179731) | 10.9785 ± 0.139356 (W 0.127032) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.8166 ± 0.0293242 (W 0.0161687) | 23.9542 ± 0.162272 (W 0.26286) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 29.2345 ± 0.123594 (W 0.0553824) | 40.3575 ± 0.280702 (W 0.254866) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.242862 ± 0.00138153 (W 0.000755611) | 0.975149 ± 0.00622954 (W 0.00929523) | - | 🔵 colmat 4.02× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.274531 ± 0.000916088 (W 0.00107025) | 0.423676 ± 0.00608978 (W 0.00522994) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.221743 ± 0.00037 (W 0.00104166) | 0.990868 ± 0.00328618 (W 0.0208603) | - | 🔵 colmat 4.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.249372 ± 0.000547753 (W 0.00140732) | 0.388318 ± 0.00797787 (W 0.00648412) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.969989 ± 0.000953642 (W 0.00134586) | 2.66763 ± 0.0694829 (W 0.0726692) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.23317 ± 0.0174788 (W 0.00680686) | 1.44617 ± 0.0112135 (W 0.0463251) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.93897 ± 0.00772325 (W 0.00127954) | 2.71092 ± 0.039149 (W 0.101038) | - | 🔵 colmat 2.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.35951 ± 0.00356541 (W 0.0642626) | 1.39502 ± 0.0234214 (W 0.0461409) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.1315 ± 0.0585354 (W 0.0580262) | 37.6807 ± 0.818264 (W 0.971598) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 16.2674 ± 0.0235214 (W 0.031486) | 25.4953 ± 0.945369 (W 0.274925) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 46.2292 ± 0.443237 (W 0.341049) | 98.4517 ± 0.677038 (W 0.813278) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 57.3488 ± 0.323732 (W 0.153993) | 86.2751 ± 2.25624 (W 0.492026) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.408647 ± 0.00202319 (W 0.0016759) | 0.739907 ± 0.00715842 (W 0.00866213) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.894751 ± 0.00326629 (W 0.00284591) | 0.707207 ± 0.0108708 (W 0.0101791) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.488255 ± 0.00222945 (W 0.00180548) | 0.742146 ± 0.0107717 (W 0.00815149) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.898091 ± 0.000832006 (W 0.00210737) | 0.715147 ± 0.00864386 (W 0.0111326) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.08483 ± 0.00627063 (W 0.00230276) | 3.21893 ± 0.0272765 (W 0.0642039) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.71353 ± 0.0153628 (W 0.00569339) | 3.10494 ± 0.0261767 (W 0.0615471) | - | 🔴 colmat 1.20× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.18915 ± 0.0150577 (W 0.00493379) | 3.24974 ± 0.0271644 (W 0.0555363) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.83221 ± 0.0145567 (W 0.0048311) | 3.09782 ± 0.0297196 (W 0.0659814) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.1434 ± 0.0194677 (W 0.0148644) | 15.0973 ± 0.27343 (W 0.22115) | 12.8555 ± 0.0250677 (W 0.00783081) | 🔵 colmat 1.35× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 18.3791 ± 0.113642 (W 0.0650716) | 16.5921 ± 0.182223 (W 0.203944) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.1009 ± 0.0422982 (W 0.0535616) | 43.6464 ± 0.556521 (W 0.495612) | 39.9939 ± 0.0807584 (W 0.0218518) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 53.4885 ± 0.149246 (W 0.395066) | 66.3314 ± 0.773714 (W 0.527288) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.403787 ± 0.00266 (W 0.00149555) | 0.629519 ± 0.0109917 (W 0.00905436) | 0.554022 ± 0.00224402 (W 0.00267829) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.820504 ± 0.0276855 (W 0.00230338) | 0.783665 ± 0.0140764 (W 0.00814973) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.421107 ± 0.0126023 (W 0.00155041) | 0.647479 ± 0.00738724 (W 0.0122869) | 0.559642 ± 0.00445357 (W 0.0026212) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.831394 ± 0.000911515 (W 0.00295614) | 0.706717 ± 0.00355054 (W 0.0190384) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.91486 ± 0.00578379 (W 0.00443076) | 2.8067 ± 0.0239943 (W 0.0929779) | 2.21467 ± 0.00572357 (W 0.00376874) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 3.55413 ± 0.00911446 (W 0.00593928) | 3.27818 ± 0.0426368 (W 0.0553025) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.00275 ± 0.00780813 (W 0.00225142) | 2.80499 ± 0.0193152 (W 0.0612489) | 2.22475 ± 0.00452024 (W 0.00640957) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 3.53117 ± 0.0123 (W 0.00336345) | 3.08361 ± 0.0383231 (W 0.0491638) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.68271 ± 0.038435 (W 0.00906364) | 6.48144 ± 0.133236 (W 0.193759) | 7.91885 ± 0.0139385 (W 0.00883504) | 🔵 colmat 1.14× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.7398 ± 0.0202528 (W 0.00973882) | 7.15037 ± 0.100738 (W 0.179911) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.845 ± 0.111862 (W 0.0248529) | 19.0168 ± 0.177345 (W 0.37272) | 24.6755 ± 0.0381581 (W 0.0223516) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.263 ± 0.265037 (W 0.0393995) | 31.1678 ± 0.212169 (W 0.277435) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.232413 ± 0.000427095 (W 0.00100978) | 0.348879 ± 0.00277305 (W 0.00418261) | 0.277751 ± 0.00080206 (W 0.00162698) | 🔵 colmat 1.50× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.275331 ± 0.00212147 (W 0.000811615) | 0.423207 ± 0.00166004 (W 0.00601973) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.214303 ± 0.000242502 (W 0.0013987) | 0.339339 ± 0.00232392 (W 0.00468755) | 0.272311 ± 0.000365263 (W 0.00102866) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.254072 ± 0.0013363 (W 0.00144814) | 0.392348 ± 0.00281015 (W 0.00527594) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.95103 ± 0.00353409 (W 0.000754274) | 1.25322 ± 0.00475811 (W 0.0552142) | 1.38761 ± 0.00133839 (W 0.00318043) | 🔵 colmat 1.32× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.11847 ± 0.0160515 (W 0.00136002) | 1.46632 ± 0.05982 (W 0.036946) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.932651 ± 0.00170467 (W 0.00381799) | 1.28588 ± 0.0305609 (W 0.0442216) | 1.38325 ± 0.00105324 (W 0.0021767) | 🔵 colmat 1.38× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.22778 ± 0.00208579 (W 0.0214751) | 1.35141 ± 0.0408653 (W 0.0513084) | - | 🔵 colmat 1.10× faster than `faer` (marginal: spread 0.62 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.0871 ± 0.0052132 (W 0.00992587) | 14.32 ± 0.183682 (W 0.19074) | 12.7855 ± 0.0460496 (W 0.0110602) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 12.9092 ± 0.0272998 (W 0.0131396) | 16.5641 ± 0.0337207 (W 0.201672) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 35.0758 ± 0.0411998 (W 0.150894) | 42.8508 ± 0.0306934 (W 0.396781) | 40.0992 ± 0.0159151 (W 0.0250104) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 53.1385 ± 0.51639 (W 0.0717698) | 66.809 ± 0.895033 (W 0.516829) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.398768 ± 0.00124544 (W 0.00208745) | 0.616 ± 0.00864314 (W 0.0126995) | 0.542142 ± 0.00117656 (W 0.00198544) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.814514 ± 0.0036812 (W 0.00384703) | 0.720367 ± 0.0129194 (W 0.00837163) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.415897 ± 0.000880875 (W 0.00152985) | 0.639679 ± 0.00399797 (W 0.00773551) | 0.551362 ± 0.000397857 (W 0.00241378) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.826223 ± 0.00172283 (W 0.00356273) | 0.713818 ± 0.0050032 (W 0.0135259) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.90541 ± 0.00833122 (W 0.00368907) | 2.82429 ± 0.0401459 (W 0.0867872) | 2.19257 ± 0.00123121 (W 0.00740788) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 3.40702 ± 0.016022 (W 0.00418667) | 3.09592 ± 0.0521766 (W 0.05598) | - | 🔴 colmat 1.10× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.96172 ± 0.00480059 (W 0.00269377) | 2.84572 ± 0.00875709 (W 0.0306645) | 2.20147 ± 0.00275196 (W 0.00631974) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 3.50144 ± 0.0122367 (W 0.00747827) | 3.08748 ± 0.0183645 (W 0.0622703) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.16245 ± 0.00205029 (W 0.00553894) | 6.16236 ± 0.00422851 (W 0.00548551) | 7.27143 ± 0.00980813 (W 0.0223275) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 21.7469 ± 0.117501 (W 0.0106121) | 21.7761 ± 0.192338 (W 0.0123561) | 24.2864 ± 0.169672 (W 0.0117202) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.17607 ± 0.0173645 (W 0.00601772) | 6.15141 ± 0.0282662 (W 0.00575803) | 7.26567 ± 0.00140716 (W 0.0295978) | · | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 21.7212 ± 0.0840267 (W 0.0118533) | 21.8383 ± 0.0883955 (W 0.0177271) | 24.269 ± 0.0433292 (W 0.0104645) | · | 🔵 colmat 1.12× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.7837 ± 0.0467109 (W 0.0147616) | 23.8328 ± 0.0209884 (W 0.0156942) | 29.9553 ± 0.132977 (W 0.0381488) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 80.382 ± 0.0904633 (W 0.0370295) | 80.3344 ± 0.10955 (W 0.0446492) | 99.0321 ± 0.240458 (W 0.0266375) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8292 ± 0.0574816 (W 0.0104612) | 23.8097 ± 0.0374524 (W 0.0146367) | 29.8101 ± 0.123637 (W 0.0278703) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 80.4558 ± 0.118191 (W 0.0354209) | 80.5487 ± 0.263917 (W 0.0558902) | 98.911 ± 0.536336 (W 0.0191933) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/upstream-faer --label evo2-large-openblas-j8587 --reps 5 --aa 3 --prime-ms 250 --threads 4 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T131843Z-evo2-large-openblas-j8587/`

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
- CPU sets: 4T -> `0-3`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 4T: **allocated**, process allowed `0-3` (4 CPUs, per NUMA node 4, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 4T: min 2000000 kHz, mean 2948805.336 kHz, median 2968931.5 kHz; max 47.5 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 2595 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (92 sample(s) across 8 cell(s); recorded; run kept).**
</details>

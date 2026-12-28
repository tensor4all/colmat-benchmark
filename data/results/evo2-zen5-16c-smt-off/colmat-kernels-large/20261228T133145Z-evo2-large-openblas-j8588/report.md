# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T13:42:22.270371Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.97%, worst 36.18% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 34 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 0.60%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.99878 ± 0.00636238 (W 0.0126476) | 31.68 ± 0.307011 (W 0.577366) | - | 🔵 colmat 10.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.10563 ± 0.160303 (W 0.0159572) | 14.8175 ± 0.0535696 (W 0.088758) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 8.49728 ± 0.0101774 (W 0.0526362) | 76.0357 ± 0.180659 (W 1.14047) | - | 🔵 colmat 8.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 19.0526 ± 0.452437 (W 0.0487915) | 34.7848 ± 0.0397186 (W 0.119894) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.248222 ± 0.000483208 (W 0.00158082) | 0.556053 ± 0.0124579 (W 0.0139249) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.423217 ± 0.00550431 (W 0.00194333) | 0.400908 ± 0.0111365 (W 0.0145574) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.213483 ± 0.000646864 (W 0.00149273) | 0.538423 ± 0.0139899 (W 0.0171745) | - | 🔵 colmat 2.52× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.422567 ± 0.00121714 (W 0.00212282) | 0.392357 ± 0.0183045 (W 0.0195346) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.705098 ± 0.00146323 (W 0.00331444) | 2.14655 ± 0.0241261 (W 0.0283971) | - | 🔵 colmat 3.04× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.65672 ± 0.0100079 (W 0.00895618) | 1.91014 ± 0.00918008 (W 0.0486787) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.743066 ± 0.00112608 (W 0.00147271) | 2.19541 ± 0.0290687 (W 0.0367819) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.63682 ± 0.0184295 (W 0.00503386) | 1.41165 ± 0.0226526 (W 0.0347561) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.22441 ± 0.00184984 (W 0.0049145) | 3.3281 ± 0.0274241 (W 0.0845983) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.2089 ± 0.00726527 (W 0.0198189) | 5.9438 ± 0.0842744 (W 0.0284821) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.14837 ± 0.0121343 (W 0.00717442) | 6.67392 ± 0.0842923 (W 0.142363) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 5.71557 ± 0.109202 (W 0.0260717) | 14.0986 ± 0.0265611 (W 0.0611698) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.091427 ± 0.000399291 (W 0.000449911) | 0.293351 ± 0.0181707 (W 0.0129104) | - | 🔵 colmat 3.21× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.109247 ± 0.000973156 (W 0.000405935) | 0.195624 ± 0.00254749 (W 0.0126477) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083828 ± 0.000315647 (W 0.000385188) | 0.304801 ± 0.0236827 (W 0.0406741) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.104597 ± 0.00122268 (W 0.000618488) | 0.177024 ± 0.00596386 (W 0.0166053) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.283621 ± 0.0022983 (W 0.00175553) | 0.816895 ± 0.00325907 (W 0.026702) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.381478 ± 0.00141774 (W 0.00179556) | 0.63669 ± 0.0139932 (W 0.0258259) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.272412 ± 0.0012056 (W 0.00159141) | 0.830514 ± 0.016695 (W 0.0304556) | - | 🔵 colmat 3.05× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.437256 ± 0.0103118 (W 0.00377976) | 0.590902 ± 0.0282836 (W 0.0245818) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.9286 ± 0.0125207 (W 0.0133863) | 26.5386 ± 0.245474 (W 0.182383) | - | 🔵 colmat 9.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 4.62726 ± 0.142585 (W 0.0511177) | 16.2602 ± 1.23622 (W 0.654336) | - | 🔵 colmat 3.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 8.49386 ± 0.0692772 (W 0.0947594) | 64.8678 ± 0.423048 (W 0.538083) | - | 🔵 colmat 7.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.8892 ± 0.244216 (W 0.135816) | 35.4537 ± 0.900276 (W 0.437249) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.195443 ± 0.000793083 (W 0.00112474) | 0.533823 ± 0.00957382 (W 0.0147594) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.256122 ± 0.0041445 (W 0.00142086) | 0.385188 ± 0.0132403 (W 0.0144697) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.209513 ± 0.000719477 (W 0.00212689) | 0.529554 ± 0.0126755 (W 0.0201006) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.433786 ± 0.00520997 (W 0.00364174) | 0.347269 ± 0.0132046 (W 0.0178456) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.666419 ± 0.00124712 (W 0.00378447) | 2.17013 ± 0.0297363 (W 0.065783) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.63015 ± 0.000843295 (W 0.00673065) | 1.67115 ± 0.0157067 (W 0.0445227) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.715257 ± 0.00274043 (W 0.00261271) | 2.21353 ± 0.032773 (W 0.0533802) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.65571 ± 0.0195021 (W 0.00422796) | 1.33745 ± 0.0261244 (W 0.0575687) | - | 🔴 colmat 1.24× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.60754 ± 0.00981167 (W 0.00597554) | 5.94589 ± 0.0169355 (W 0.0613781) | 3.09897 ± 0.0103572 (W 0.0104109) | 🔵 colmat 2.28× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 5.99 ± 0.0817863 (W 0.0259237) | 6.40366 ± 0.0217537 (W 0.0486898) | - | 🔵 colmat 1.07× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.65094 ± 0.0281889 (W 0.0182016) | 13.1572 ± 0.0301844 (W 0.135449) | 7.10573 ± 0.00707592 (W 0.00913733) | 🔵 colmat 1.98× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 15.5622 ± 0.828535 (W 0.0681027) | 15.1676 ± 0.041615 (W 0.0871189) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.160735 ± 0.000802579 (W 0.000596983) | 0.31661 ± 0.00179644 (W 0.0165318) | 0.218273 ± 0.000972163 (W 0.0010795) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.361779 ± 0.00151586 (W 0.00272373) | 0.415207 ± 0.0131099 (W 0.0148075) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.169944 ± 0.000849812 (W 0.000939011) | 0.32267 ± 0.00266583 (W 0.0197129) | 0.222763 ± 0.00134923 (W 0.00168739) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.369408 ± 0.00149721 (W 0.00261786) | 0.347599 ± 0.0230238 (W 0.0185718) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.591501 ± 0.00142591 (W 0.00151584) | 1.27913 ± 0.0227761 (W 0.0260731) | 0.814524 ± 0.00411152 (W 0.00374013) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 1.43113 ± 0.00704555 (W 0.00341549) | 1.85897 ± 0.0252957 (W 0.0347326) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.62946 ± 0.00201915 (W 0.0026816) | 1.30587 ± 0.0652756 (W 0.050228) | 0.832024 ± 0.00312852 (W 0.00331972) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.42319 ± 0.00808474 (W 0.0044453) | 1.38061 ± 0.0293884 (W 0.0318875) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.21175 ± 0.00325171 (W 0.00241175) | 1.78376 ± 0.0372311 (W 0.0289738) | 2.44953 ± 0.0960686 (W 0.0127793) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 1.81746 ± 0.0216439 (W 0.00401016) | 2.02253 ± 0.0570145 (W 0.0332893) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 3.26811 ± 0.0315949 (W 0.00876266) | 4.18274 ± 0.106143 (W 0.0368577) | 5.24552 ± 0.0221274 (W 0.0330855) | 🔵 colmat 1.28× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.68169 ± 0.0151145 (W 0.00971668) | 5.12925 ± 0.0401859 (W 0.0595932) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.086138 ± 0.000653748 (W 0.000537197) | 0.166195 ± 0.00227997 (W 0.00821294) | 0.169145 ± 0.00112008 (W 0.00139318) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.107936 ± 0.000210239 (W 0.000332244) | 0.197684 ± 0.000425793 (W 0.0115904) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.080647 ± 0.000707135 (W 0.000811314) | 0.157165 ± 0.023514 (W 0.0215074) | 0.142646 ± 0.000578775 (W 0.00116863) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.77× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.102917 ± 0.000568008 (W 0.000507632) | 0.182574 ± 0.00560357 (W 0.01201) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.280211 ± 0.00383978 (W 0.00218434) | 0.527703 ± 0.00149534 (W 0.0297426) | 0.552723 ± 0.00321909 (W 0.00362726) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.97× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.375348 ± 0.00122547 (W 0.0018252) | 0.63699 ± 0.0114084 (W 0.0264171) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.281691 ± 0.00209393 (W 0.00170331) | 0.515404 ± 0.021042 (W 0.0286006) | 0.550112 ± 0.00173771 (W 0.00267009) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.95× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.349139 ± 0.000434856 (W 0.00236843) | 0.548503 ± 0.0239153 (W 0.0208195) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.48891 ± 0.00356363 (W 0.00798854) | 5.49359 ± 0.0231924 (W 0.0528832) | 3.06083 ± 0.00953869 (W 0.00978667) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.18745 ± 0.00821261 (W 0.00792354) | 5.90116 ± 0.0117379 (W 0.0814555) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.55745 ± 0.0154409 (W 0.00996843) | 12.2267 ± 0.0268593 (W 0.148832) | 7.02753 ± 0.0259615 (W 0.0093709) | 🔵 colmat 1.86× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.65909 ± 0.0194808 (W 0.0241542) | 14.2639 ± 0.0464135 (W 0.101337) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.159165 ± 0.000725695 (W 0.000872382) | 0.289821 ± 0.00133989 (W 0.0181523) | 0.228513 ± 0.00263615 (W 0.00252513) | 🔵 colmat 1.82× faster than `faer` | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.368949 ± 0.00190292 (W 0.00341191) | 0.348749 ± 0.0147222 (W 0.0160338) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.166134 ± 0.000841392 (W 0.00166346) | 0.300751 ± 0.0192467 (W 0.00627383) | 0.231782 ± 0.00201186 (W 0.00188003) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.367658 ± 0.00204423 (W 0.0027735) | 0.32378 ± 0.0227392 (W 0.0204422) | - | 🔴 colmat 1.14× slower than `faer` (marginal: spread 0.90 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.578702 ± 0.00279392 (W 0.00416393) | 1.14901 ± 0.0298142 (W 0.0445172) | 0.792915 ± 0.0106266 (W 0.00307211) | 🔵 colmat 1.99× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 1.41694 ± 0.0172746 (W 0.00420944) | 1.60987 ± 0.0145229 (W 0.0334303) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.603971 ± 0.0009158 (W 0.00162778) | 1.21773 ± 0.0214231 (W 0.0438146) | 0.803855 ± 0.00502257 (W 0.00486456) | 🔵 colmat 2.02× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.40161 ± 0.00791645 (W 0.00341169) | 1.32373 ± 0.0255318 (W 0.0198904) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.60 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.19391 ± 0.0731474 (W 0.0284812) | 37.7741 ± 7.81275 (W 0.683684) | - | 🔵 colmat 4.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 16.8672 ± 0.194661 (W 0.0802099) | 21.1669 ± 2.32098 (W 0.156269) | - | 🔵 colmat 1.25× faster than `faer` (marginal: spread 0.98 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 29.629 ± 0.0898775 (W 0.303701) | 87.3099 ± 0.815398 (W 0.671642) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 43.0553 ± 0.172989 (W 0.215772) | 78.1075 ± 1.61326 (W 0.534819) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.425897 ± 0.00140015 (W 0.00226667) | 0.734356 ± 0.00156475 (W 0.0112405) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.847074 ± 0.00441536 (W 0.00375448) | 0.760257 ± 0.0101071 (W 0.00560969) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.419077 ± 0.000366652 (W 0.00197564) | 0.733067 ± 0.00643441 (W 0.0119809) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.847473 ± 0.00137345 (W 0.00231094) | 0.666189 ± 0.00805385 (W 0.00632426) | - | 🔴 colmat 1.27× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.48172 ± 0.00772914 (W 0.00385987) | 2.79065 ± 0.0186714 (W 0.0276315) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.24272 ± 0.00920505 (W 0.00499762) | 2.71864 ± 0.000734051 (W 0.00844721) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.55937 ± 0.00511757 (W 0.00561087) | 2.79935 ± 0.0290761 (W 0.0399767) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.26648 ± 0.0255486 (W 0.00356225) | 2.5159 ± 0.024199 (W 0.0333531) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.38657 ± 0.00974111 (W 0.00477171) | 6.64436 ± 0.343528 (W 0.184067) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 5.30219 ± 0.0714189 (W 0.0355728) | 9.1485 ± 0.245553 (W 0.0488803) | - | 🔵 colmat 1.73× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.66024 ± 0.0301876 (W 0.160214) | 14.625 ± 0.109433 (W 0.21275) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.9923 ± 0.0287398 (W 0.0587362) | 32.453 ± 0.843107 (W 0.557132) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.219933 ± 0.000208167 (W 0.00128772) | 0.802474 ± 0.087613 (W 0.0986205) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.253523 ± 0.00069842 (W 0.00170396) | 0.413537 ± 0.00257405 (W 0.0138416) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.196474 ± 0.000546837 (W 0.00132909) | 0.817104 ± 0.0954964 (W 0.140164) | - | 🔵 colmat 4.16× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.228223 ± 0.000115902 (W 0.00157487) | 0.374165 ± 0.00878754 (W 0.0127962) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.705143 ± 0.00141362 (W 0.00266724) | 1.99513 ± 0.0776239 (W 0.138517) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.994438 ± 0.0034074 (W 0.00201883) | 1.20844 ± 0.0042342 (W 0.0239955) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.664249 ± 0.00287721 (W 0.00171108) | 2.13634 ± 0.00966496 (W 0.185452) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.02408 ± 0.0655102 (W 0.0238499) | 1.10392 ± 0.00461519 (W 0.0306272) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.21369 ± 0.0504984 (W 0.0325047) | 31.2232 ± 0.186915 (W 0.390817) | - | 🔵 colmat 3.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 11.9664 ± 0.00459744 (W 0.046566) | 20.4324 ± 0.0543593 (W 0.0610816) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 29.9961 ± 0.183363 (W 0.339095) | 74.6641 ± 0.0542269 (W 0.317253) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 42.7972 ± 0.173859 (W 0.14367) | 76.3944 ± 3.36781 (W 0.878009) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.364119 ± 0.00047692 (W 0.0014267) | 0.731196 ± 0.00656687 (W 0.0105447) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.843093 ± 0.00214884 (W 0.002877) | 0.688534 ± 0.00862384 (W 0.00334715) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.410197 ± 0.00140698 (W 0.00222016) | 0.728307 ± 0.0176397 (W 0.0118853) | - | 🔵 colmat 1.78× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.843298 ± 0.00366856 (W 0.00282617) | 0.65056 ± 0.00586111 (W 0.00969052) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.42427 ± 0.00763214 (W 0.000964702) | 2.83205 ± 0.0275095 (W 0.0476373) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.1439 ± 0.0189007 (W 0.00385005) | 2.59668 ± 0.0147142 (W 0.025047) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.48682 ± 0.00744988 (W 0.00413129) | 2.77565 ± 0.0123552 (W 0.0220246) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.24334 ± 0.00878055 (W 0.00568576) | 2.47567 ± 0.0126536 (W 0.0320708) | - | 🔴 colmat 1.31× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.91964 ± 0.00860726 (W 0.0109515) | 10.5312 ± 0.030896 (W 0.0489229) | 6.80376 ± 0.0062044 (W 0.00958351) | 🔵 colmat 1.52× faster than `faer` | · |  |
| `lu/n1024/b1 [api-inclusive]` | 14.9943 ± 0.13491 (W 0.0564384) | 11.9922 ± 0.143109 (W 0.0259309) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 20.876 ± 0.0661938 (W 0.10881) | 27.4397 ± 0.276116 (W 0.278596) | 20.4604 ± 0.0451772 (W 0.0168444) | 🔵 colmat 1.31× faster than `faer` | · |  |
| `lu/n1536/b1 [api-inclusive]` | 39.3878 ± 0.346106 (W 0.282951) | 50.4005 ± 0.296728 (W 0.314219) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.346839 ± 0.00272108 (W 0.00157204) | 0.609661 ± 0.00348816 (W 0.00882794) | 0.417877 ± 0.00146923 (W 0.00185444) | 🔵 colmat 1.76× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.773286 ± 0.00712542 (W 0.0030933) | 0.762066 ± 0.00427901 (W 0.00774332) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.364298 ± 0.0005578 (W 0.00195286) | 0.591541 ± 0.00411563 (W 0.00917101) | 0.421206 ± 0.000389834 (W 0.00215682) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.774946 ± 0.00231639 (W 0.00275448) | 0.653459 ± 0.00548578 (W 0.00740699) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.35791 ± 0.00395669 (W 0.00313355) | 2.25895 ± 0.00855971 (W 0.0127474) | 1.32102 ± 0.00155475 (W 0.00253958) | 🔵 colmat 1.66× faster than `faer` | · |  |
| `lu/n511/b1 [api-inclusive]` | 2.92157 ± 0.009444 (W 0.00453809) | 2.69623 ± 0.00463764 (W 0.0139963) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.40553 ± 0.00160838 (W 0.00428956) | 2.25335 ± 0.0194841 (W 0.0270301) | 1.33608 ± 0.00255408 (W 0.0026157) | 🔵 colmat 1.60× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 2.95895 ± 0.0227491 (W 0.0053764) | 2.48302 ± 0.0223412 (W 0.0331199) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.41622 ± 0.0615468 (W 0.00849392) | 4.05893 ± 0.179535 (W 0.0803966) | 4.55604 ± 0.0795275 (W 0.00908699) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.33× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.51459 ± 0.011433 (W 0.0245522) | 4.80171 ± 0.0290325 (W 0.0583203) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.78908 ± 0.00923288 (W 0.0160634) | 10.8212 ± 0.0458225 (W 0.0384563) | 13.0904 ± 0.0166988 (W 0.00990386) | 🔵 colmat 1.11× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 20.1322 ± 0.0808567 (W 0.113871) | 23.1619 ± 0.145806 (W 0.118173) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.209294 ± 0.000356072 (W 0.0013117) | 0.355969 ± 0.00147404 (W 0.0131225) | 0.393998 ± 0.00214467 (W 0.00119021) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.253312 ± 0.00283418 (W 0.00174329) | 0.418027 ± 0.00273708 (W 0.0147727) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.190714 ± 0.00100793 (W 0.00154891) | 0.325948 ± 0.0123331 (W 0.00869698) | 0.249032 ± 0.00122142 (W 0.00180055) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.228381 ± 0.000882361 (W 0.00146583) | 0.384195 ± 0.00277979 (W 0.00710027) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.694658 ± 0.00179481 (W 0.00174276) | 1.01585 ± 0.00169517 (W 0.0289192) | 1.07941 ± 0.0021312 (W 0.00438512) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.862873 ± 0.00303061 (W 0.00316245) | 1.21312 ± 0.0268015 (W 0.0290905) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.663245 ± 0.00176097 (W 0.00226675) | 0.978089 ± 0.00706786 (W 0.012206) | 0.93029 ± 0.00182692 (W 0.00163619) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.975949 ± 0.00277141 (W 0.0028657) | 1.0999 ± 0.0142151 (W 0.0277303) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.90367 ± 0.00325623 (W 0.0184294) | 10.3762 ± 0.0564754 (W 0.0435104) | 6.92239 ± 0.0254567 (W 0.00519953) | 🔵 colmat 1.50× faster than `faer` | · |  |
| `solve/n1024/b1 [api-inclusive]` | 8.76515 ± 0.0281866 (W 0.0246983) | 11.7862 ± 0.0605942 (W 0.0841544) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 21.1661 ± 0.0354017 (W 0.0206732) | 27.1335 ± 0.215545 (W 0.209006) | 21.0393 ± 0.0106859 (W 0.0161312) | 🔵 colmat 1.28× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 39.2113 ± 0.276 (W 0.107142) | 50.8471 ± 0.155007 (W 0.334857) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.341569 ± 0.000627759 (W 0.0017701) | 0.588637 ± 0.00458406 (W 0.00819212) | 0.416917 ± 0.00305679 (W 0.00241011) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.770216 ± 0.00483332 (W 0.00323169) | 0.689978 ± 0.00670591 (W 0.00646446) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.357459 ± 0.000898563 (W 0.00189903) | 0.577702 ± 0.000375448 (W 0.00800745) | 0.421697 ± 0.0020485 (W 0.00277442) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.771496 ± 0.0030256 (W 0.00367643) | 0.653419 ± 0.00364565 (W 0.00837884) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.33081 ± 0.00440243 (W 0.00313077) | 2.23494 ± 0.0118563 (W 0.0216364) | 1.31763 ± 0.00306603 (W 0.00461852) | 🔵 colmat 1.68× faster than `faer` | · |  |
| `solve/n511/b1 [api-inclusive]` | 2.84818 ± 0.0242454 (W 0.00491389) | 2.54715 ± 0.00147101 (W 0.0169234) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.37232 ± 0.00495151 (W 0.00241797) | 2.18619 ± 0.0388192 (W 0.0262074) | 1.3303 ± 0.00223097 (W 0.00434569) | 🔵 colmat 1.59× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 2.93183 ± 0.010569 (W 0.00855885) | 2.47472 ± 0.00189131 (W 0.0277668) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15267 ± 0.00179868 (W 0.00628388) | 3.15382 ± 0.00392603 (W 0.00566761) | 3.74989 ± 0.0253526 (W 0.00404169) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.3047 ± 0.0315928 (W 0.0238296) | 11.3568 ± 0.0484049 (W 0.0218961) | 12.4108 ± 0.0136916 (W 0.0201826) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 3.15078 ± 0.00187743 (W 0.00906861) | 3.14927 ± 0.00665638 (W 0.00842579) | 3.74851 ± 0.00893396 (W 0.0176245) | · | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 11.3593 ± 0.03451 (W 0.0292113) | 11.3469 ± 0.0201615 (W 0.0286817) | 12.4004 ± 0.0159934 (W 0.0087395) | · | 🔵 colmat 1.09× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0655 ± 0.0158632 (W 0.018179) | 12.0671 ± 0.0133902 (W 0.00935815) | 15.15 ± 0.019993 (W 0.0114818) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.8 ± 0.0606681 (W 0.0217402) | 40.7831 ± 0.0950922 (W 0.0207398) | 50.1556 ± 0.291662 (W 0.0330054) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 12.0734 ± 0.0110565 (W 0.00888108) | 12.0849 ± 0.0175793 (W 0.00867182) | 15.1615 ± 0.0114808 (W 0.0307208) | · | 🔵 colmat 1.26× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 40.8892 ± 0.123518 (W 0.0332585) | 40.7404 ± 0.0805193 (W 0.0139369) | 50.0442 ± 0.0694165 (W 0.0211637) | · | 🔵 colmat 1.22× faster than `lapack-openblas` |  |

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
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-openblas/extern/upstream-faer --label evo2-large-openblas-j8588 --reps 5 --aa 3 --prime-ms 250 --threads 8 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T133145Z-evo2-large-openblas-j8588/`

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
  - 8T: min 2000000 kHz, mean 2938268.662 kHz, median 2970371.5 kHz; max 52.375 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 2249 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (109 sample(s) across 9 cell(s); recorded; run kept).**
</details>

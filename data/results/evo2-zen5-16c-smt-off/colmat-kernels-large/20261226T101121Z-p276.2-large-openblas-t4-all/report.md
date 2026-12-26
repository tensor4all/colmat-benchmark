# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T10:23:59.873766Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.04%, worst 113.95% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 20 of 348 engine cells exceed 5% and carry `!`; median within-process relative SD 0.56%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 4.39703 ± 0.035103 (W 0.0145966) | 39.3933 ± 1.14696 (W 1.2855) | - | 🔵 colmat 8.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 8.15477 ± 0.0967731 (W 0.0202148) | 15.932 ± 0.25356 (W 0.117546) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 13.5981 ± 0.0143276 (W 0.0717851) | 96.9579 ± 2.02377 (W 1.26627) | - | 🔵 colmat 7.13× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 23.5336 ± 0.0188768 (W 0.166053) | 38.4721 ± 0.0693512 (W 0.150874) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.248152 ± 0.000842852 (W 0.00219576) | 0.517764 ± 0.00263993 (W 0.0154252) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.430896 ± 0.00237593 (W 0.00157735) | 0.415507 ± 0.00738171 (W 0.0118169) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.234822 ± 0.000475581 (W 0.00190909) | 0.520753 ± 0.00256752 (W 0.010845) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.422696 ± 0.0021364 (W 0.00293037) | 0.368119 ± 0.0036802 (W 0.00558845) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.893952 ± 0.00292936 (W 0.00354357) | 2.07309 ± 0.0413743 (W 0.0385849) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 1.77405 ± 0.0059482 (W 0.00196405) | 1.95878 ± 0.00935889 (W 0.0594769) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.964039 ± 0.00218193 (W 0.00328671) | 2.08869 ± 0.028799 (W 0.0186712) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 1.77229 ± 0.0154362 (W 0.00444988) | 1.41121 ± 0.0134176 (W 0.0204471) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.56363 ± 0.0155135 (W 0.00812784) | 4.34972 ± 0.045527 (W 0.100859) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.80787 ± 0.00406164 (W 0.0215753) | 6.45406 ± 0.466587 (W 0.0406629) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 6.69903 ± 0.0172474 (W 0.00997995) | 9.66782 ± 0.135813 (W 0.200957) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 7.80385 ± 0.0189634 (W 0.0534848) | 16.1859 ± 0.385794 (W 0.107607) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.094527 ± 0.000120968 (W 0.000367736) | 0.389987 ± 0.032388 (W 0.0551553) | - | 🔵 colmat 4.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.110607 ± 0.00266601 (W 0.000432181) | 0.207384 ± 0.00239508 (W 0.0117764) | - | 🔵 colmat 1.87× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.085337 ± 0.000137041 (W 0.000483534) | 0.350779 ± 0.0326231 (W 0.0374926) | - | 🔵 colmat 4.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.105997 ± 0.000741242 (W 0.000696359) | 0.189894 ± 0.00430623 (W 0.00762522) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.348289 ± 0.00474576 (W 0.00144842) | 0.993568 ± 0.0502978 (W 0.0533804) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.455226 ± 0.00181571 (W 0.0023724) | 0.679229 ± 0.0103528 (W 0.0239077) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.33585 ± 0.00143065 (W 0.00168771) | 0.93937 ± 0.0103802 (W 0.0680821) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 0.482395 ± 0.00116065 (W 0.00130203) | 0.600401 ± 0.00455987 (W 0.0132246) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 4.21238 ± 0.00565928 (W 0.00856812) | 29.2478 ± 0.758053 (W 0.633227) | - | 🔵 colmat 6.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 5.70625 ± 0.0361058 (W 0.00830018) | 15.3668 ± 0.300029 (W 0.0965875) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 13.6273 ± 0.0698628 (W 0.037427) | 71.7791 ± 1.25812 (W 1.43668) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 16.6 ± 0.0695621 (W 0.0145968) | 37.581 ± 0.052069 (W 0.151103) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.191453 ± 0.000732755 (W 0.00150888) | 0.521533 ± 0.0128761 (W 0.0140266) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.257262 ± 0.00136577 (W 0.00113282) | 0.376298 ± 0.0043468 (W 0.00541669) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.230703 ± 0.000608323 (W 0.00128565) | 0.529633 ± 0.0141981 (W 0.0106922) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.426446 ± 0.00116037 (W 0.00341146) | 0.350979 ± 0.00229502 (W 0.0104708) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.863582 ± 0.00263203 (W 0.00270886) | 2.02518 ± 0.0403515 (W 0.0212611) | - | 🔵 colmat 2.35× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.76674 ± 0.00674892 (W 0.00263355) | 1.69697 ± 0.012102 (W 0.0526293) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.91732 ± 0.00145222 (W 0.00253315) | 2.05259 ± 0.0106647 (W 0.0219537) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 1.76511 ± 0.00893583 (W 0.00445859) | 1.37193 ± 0.0179208 (W 0.0237568) | - | 🔴 colmat 1.29× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.75085 ± 0.00525713 (W 0.007812) | 6.94474 ± 0.0745962 (W 0.082792) | 5.43178 ± 0.0324985 (W 0.00750596) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.85668 ± 0.0302394 (W 0.00628705) | 7.29238 ± 0.0592533 (W 0.087477) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 10.4921 ± 0.00710922 (W 0.013448) | 16.9725 ± 0.105534 (W 0.149667) | 13.421 ± 0.101113 (W 0.0170092) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 19.2753 ± 0.297895 (W 0.048157) | 18.6796 ± 0.165982 (W 0.167368) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.167414 ± 0.00028006 (W 0.000937265) | 0.322 ± 0.00419302 (W 0.0112284) | 0.239572 ± 0.00144462 (W 0.00122898) | 🔵 colmat 1.92× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.368838 ± 0.00327522 (W 0.00175197) | 0.401677 ± 0.0027498 (W 0.00774205) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.176714 ± 0.000223383 (W 0.00151992) | 0.32637 ± 0.00208157 (W 0.0106034) | 0.242462 ± 0.00159026 (W 0.00167348) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.367739 ± 0.0015686 (W 0.00217987) | 0.361848 ± 0.00266408 (W 0.0103506) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.730256 ± 0.00143368 (W 0.0016052) | 1.27383 ± 0.0120869 (W 0.0264943) | 1.16599 ± 0.00166572 (W 0.00388969) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 1.56483 ± 0.00372404 (W 0.0040757) | 1.89195 ± 0.0311604 (W 0.0495507) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.785245 ± 0.00155164 (W 0.00186982) | 1.30725 ± 0.00508 (W 0.0252645) | 1.17889 ± 0.00470569 (W 0.00255838) | 🔵 colmat 1.66× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 1.56463 ± 0.00579857 (W 0.00420729) | 1.36702 ± 0.0207984 (W 0.0290081) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.90898 ± 0.0195456 (W 0.00470349) | 2.4092 ± 0.0242764 (W 0.0498423) | 3.31739 ± 0.359583 (W 0.00769742) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 2.50035 ± 0.0318241 (W 0.0168065) | 2.55484 ± 0.0246719 (W 0.0427882) | - | · | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 5.65386 ± 0.00250874 (W 0.00743246) | 6.74642 ± 0.0231892 (W 0.0890662) | 8.50342 ± 0.0221499 (W 0.022354) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 6.85022 ± 0.106824 (W 0.0123687) | 7.27915 ± 0.0249277 (W 0.146165) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.087098 ± 0.0001253 (W 0.00034773) | 0.181694 ± 0.00204688 (W 0.00552093) | 0.168995 ± 0.00123467 (W 0.00186051) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.110756 ± 0.00111133 (W 0.000699629) | 0.209524 ± 0.00162401 (W 0.00304099) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.083367 ± 0.000120554 (W 0.000824288) | 0.164235 ± 0.00557653 (W 0.0117409) | 0.143365 ± 0.000540802 (W 0.00127085) | 🔵 colmat 1.97× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.107506 ± 0.00166608 (W 0.000715768) | 0.188784 ± 0.00521724 (W 0.00368849) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.339059 ± 0.000998065 (W 0.00179585) | 0.539282 ± 0.017712 (W 0.0232629) | 0.619291 ± 0.00205037 (W 0.00192581) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 1.83× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.447006 ± 0.00779292 (W 0.00199806) | 0.693048 ± 0.00746141 (W 0.0218323) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.340199 ± 0.00309091 (W 0.0021791) | 0.561452 ± 0.0035222 (W 0.0179163) | 0.598371 ± 0.00172357 (W 0.00263079) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-openblas` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.395447 ± 0.000633956 (W 0.00226145) | 0.597822 ± 0.00355195 (W 0.0139828) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.47469 ± 0.00147463 (W 0.00441213) | 6.4421 ± 0.0464984 (W 0.0824722) | 5.35378 ± 0.042111 (W 0.0100443) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 1.54× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 6.71834 ± 0.0152865 (W 0.0104432) | 6.84038 ± 0.0636693 (W 0.177533) | - | · | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 9.97442 ± 0.0205303 (W 0.0146322) | 15.9498 ± 0.0869049 (W 0.180759) | 13.0189 ± 0.0219691 (W 0.0120166) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 12.2463 ± 0.0267902 (W 0.0196775) | 17.7269 ± 0.133189 (W 0.170399) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.163635 ± 0.0010907 (W 0.000554509) | 0.299341 ± 0.000937998 (W 0.0119364) | 0.228953 ± 0.000675507 (W 0.00151647) | 🔵 colmat 1.83× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.202874 ± 0.000208303 (W 0.00118598) | 0.367728 ± 0.00331604 (W 0.0100971) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.170495 ± 0.00068144 (W 0.000956391) | 0.30315 ± 0.00300876 (W 0.0150994) | 0.232783 ± 0.000266333 (W 0.00121907) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.374379 ± 0.0030369 (W 0.00228658) | 0.33533 ± 0.00286418 (W 0.00394337) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.710397 ± 0.000855523 (W 0.0014724) | 1.18522 ± 0.020108 (W 0.0255456) | 1.13082 ± 0.001794 (W 0.0044493) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 1.59× faster than `lapack-openblas` |  |
| `solve/n511/b1 [api-inclusive]` | 1.54823 ± 0.0134932 (W 0.00388672) | 1.64338 ± 0.0646221 (W 0.042035) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.749106 ± 0.00142683 (W 0.00203687) | 1.21016 ± 0.00958235 (W 0.019745) | 1.14085 ± 0.00353568 (W 0.00360008) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.52× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 1.52647 ± 0.00187827 (W 0.00424083) | 1.32485 ± 0.0146477 (W 0.011727) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 13.3312 ± 0.0469474 (W 0.0500341) | 51.7424 ± 0.384624 (W 1.01854) | - | 🔵 colmat 3.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 20.717 ± 0.129606 (W 0.0759958) | 25.2915 ± 1.19405 (W 0.194768) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 46.7513 ± 0.462102 (W 0.260954) | 119.455 ± 1.00886 (W 1.3098) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 56.8739 ± 0.236577 (W 0.151057) | 90.4488 ± 3.09946 (W 0.841034) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.476885 ± 0.000458839 (W 0.00219708) | 0.734477 ± 0.00800237 (W 0.00910743) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 0.888912 ± 0.004723 (W 0.0032243) | 0.770286 ± 0.00376171 (W 0.00392452) | - | 🔴 colmat 1.15× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.492875 ± 0.00147494 (W 0.00198245) | 0.746717 ± 0.00586271 (W 0.00891282) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.888791 ± 0.00156734 (W 0.00365876) | 0.681459 ± 0.0116745 (W 0.01259) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 2.12025 ± 0.00983947 (W 0.00490069) | 3.16041 ± 0.0339704 (W 0.0542141) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.70542 ± 0.0106848 (W 0.00519814) | 3.18609 ± 0.036189 (W 0.066712) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.21674 ± 0.00235815 (W 0.00666394) | 3.22277 ± 0.0166791 (W 0.0482133) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.81877 ± 0.0239753 (W 0.00462601) | 3.02659 ± 0.0177287 (W 0.0812254) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.76649 ± 0.0229758 (W 0.00860801) | 9.71568 ± 0.110522 (W 0.164424) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 7.55339 ± 0.0490461 (W 0.0249548) | 13.1599 ± 8.10672 (W 0.323831) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 17.6848 ± 0.0564843 (W 0.033233) | 24.04 ± 0.22861 (W 0.319543) | - | 🔵 colmat 1.36× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 28.9549 ± 0.148459 (W 0.0831505) | 40.2891 ± 2.78571 (W 0.353881) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.242693 ± 0.00127532 (W 0.000569167) | 0.973549 ± 0.00349539 (W 0.00582346) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.273971 ± 0.000286718 (W 0.00103215) | 0.414897 ± 0.00599844 (W 0.00597001) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.219943 ± 0.000739076 (W 0.00124212) | 0.977668 ± 0.00681286 (W 0.0675209) | - | 🔵 colmat 4.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.250642 ± 8.5049e-05 (W 0.0015661) | 0.380747 ± 0.00267734 (W 0.00501802) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.975019 ± 0.00292249 (W 0.00205379) | 2.67739 ± 0.00180797 (W 0.0684504) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.25055 ± 0.0238563 (W 0.00206687) | 1.4367 ± 0.02598 (W 0.0352855) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.94173 ± 0.0101631 (W 0.00160494) | 2.71552 ± 0.0273514 (W 0.094288) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.35846 ± 0.00158379 (W 0.0154081) | 1.34561 ± 0.00818884 (W 0.0624336) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 13.3259 ± 0.036201 (W 0.0339128) | 37.288 ± 0.304505 (W 0.888994) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 16.4055 ± 0.081089 (W 0.0538871) | 25.2096 ± 2.89995 (W 0.173089) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 46.7913 ± 0.252451 (W 0.402881) | 97.5455 ± 1.08296 (W 1.01414) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 56.8638 ± 0.571898 (W 0.0786542) | 85.1325 ± 7.08555 (W 0.542487) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.414797 ± 0.00190203 (W 0.00108141) | 0.730167 ± 0.00773893 (W 0.0115487) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.880732 ± 0.00334162 (W 0.00263986) | 0.704868 ± 0.00612784 (W 0.011992) | - | 🔴 colmat 1.25× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.483855 ± 0.00126469 (W 0.00202871) | 0.738327 ± 0.00329409 (W 0.0118667) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.885992 ± 0.00146857 (W 0.00553195) | 0.683768 ± 0.00809846 (W 0.0119) | - | 🔴 colmat 1.30× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 2.09715 ± 0.00481589 (W 0.00301763) | 3.20748 ± 0.00993817 (W 0.0632079) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.66591 ± 0.0220614 (W 0.00714265) | 3.10736 ± 0.00972457 (W 0.0773347) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 2.16126 ± 0.0189466 (W 0.0033592) | 3.2083 ± 0.0108848 (W 0.0505786) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.7738 ± 0.0120145 (W 0.00924787) | 2.99268 ± 0.0161159 (W 0.0559643) | - | 🔴 colmat 1.26× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 11.2757 ± 0.0162346 (W 0.00931281) | 14.7429 ± 0.157819 (W 0.18968) | 12.851 ± 0.00285739 (W 0.00749552) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n1024/b1 [api-inclusive]` | 18.5198 ± 0.0251351 (W 0.0450326) | 16.317 ± 0.127633 (W 0.184863) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 35.2168 ± 0.0653602 (W 0.0323761) | 42.0734 ± 0.686032 (W 0.409767) | 40.0441 ± 0.140031 (W 0.01745) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `lu/n1536/b1 [api-inclusive]` | 52.9644 ± 0.792327 (W 0.123401) | 66.359 ± 0.376973 (W 0.200255) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.405158 ± 0.000973875 (W 0.00177428) | 0.601621 ± 0.00623966 (W 0.0129161) | 0.558642 ± 0.00148194 (W 0.00205896) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `lu/n255/b1 [api-inclusive]` | 0.822023 ± 0.00217304 (W 0.0015605) | 0.763426 ± 0.00981094 (W 0.0105766) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.420066 ± 0.00161055 (W 0.00196038) | 0.61664 ± 0.013169 (W 0.016917) | 0.561392 ± 0.000241316 (W 0.00161998) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-openblas` |  |
| `lu/n257/b1 [api-inclusive]` | 0.827913 ± 0.00531198 (W 0.00328976) | 0.681758 ± 0.00620667 (W 0.00565105) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.9365 ± 0.00972063 (W 0.00550281) | 2.71761 ± 0.0403494 (W 0.0462782) | 2.22032 ± 0.00325569 (W 0.00369252) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `lu/n511/b1 [api-inclusive]` | 3.46992 ± 0.00780868 (W 0.00556846) | 3.19355 ± 0.00972278 (W 0.0664674) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.00568 ± 0.0039115 (W 0.00345909) | 2.73999 ± 0.0206616 (W 0.0428023) | 2.22928 ± 0.0011983 (W 0.00609267) | 🔵 colmat 1.37× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n513/b1 [api-inclusive]` | 3.53931 ± 0.0194375 (W 0.00712814) | 2.96499 ± 0.0281442 (W 0.0653349) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 5.62965 ± 0.0602917 (W 0.00597262) | 6.53872 ± 0.0615254 (W 0.103533) | 7.6528 ± 0.0186551 (W 0.0097979) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-openblas` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 6.70174 ± 0.0353598 (W 0.0140884) | 7.07716 ± 0.146104 (W 0.182731) | - | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.74 of the difference) | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 17.6094 ± 0.227628 (W 0.0378212) | 18.8977 ± 0.13456 (W 0.301235) | 24.6511 ± 0.018912 (W 0.0237424) | 🔵 colmat 1.07× faster than `faer` | 🔵 colmat 1.40× faster than `lapack-openblas` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 27.2847 ± 0.154707 (W 0.0280033) | 31.2528 ± 0.19644 (W 0.304486) | - | 🔵 colmat 1.15× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.232963 ± 0.000651905 (W 0.00107487) | 0.344599 ± 0.00364654 (W 0.00239909) | 0.277871 ± 0.00131773 (W 0.00132522) | 🔵 colmat 1.48× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-openblas` |  |
| `cholesky/n255/b1 [api-inclusive]` | 0.274991 ± 0.000563205 (W 0.00112861) | 0.412117 ± 0.00146022 (W 0.0041628) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.214123 ± 0.00128376 (W 0.00214094) | 0.334629 ± 0.00260313 (W 0.00479155) | 0.272091 ± 0.00074467 (W 0.000412557) | 🔵 colmat 1.56× faster than `faer` | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `cholesky/n257/b1 [api-inclusive]` | 0.251812 ± 0.00113062 (W 0.00176384) | 0.383938 ± 0.00407797 (W 0.00545044) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.95023 ± 0.00560527 (W 0.00134932) | 1.2363 ± 0.00219487 (W 0.0516908) | 1.3853 ± 0.000925437 (W 0.00450549) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `cholesky/n511/b1 [api-inclusive]` | 1.1013 ± 0.00090299 (W 0.00124848) | 1.44554 ± 0.00528591 (W 0.0494699) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.922841 ± 0.00375842 (W 0.00111539) | 1.23205 ± 0.066638 (W 0.0577008) | 1.38162 ± 0.0043141 (W 0.00258104) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.23091 ± 0.00319705 (W 0.0220289) | 1.35079 ± 0.00836331 (W 0.0299133) | - | 🔵 colmat 1.10× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 11.1901 ± 0.0185131 (W 0.0176703) | 14.3928 ± 0.137236 (W 0.15568) | 12.8593 ± 0.0739659 (W 0.0181103) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `solve/n1024/b1 [api-inclusive]` | 18.5789 ± 0.119256 (W 0.045411) | 16.3828 ± 0.0587805 (W 0.162715) | - | 🔴 colmat 1.13× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 35.2456 ± 0.0627434 (W 0.0254619) | 41.8884 ± 0.412725 (W 0.38645) | 40.1357 ± 0.0748042 (W 0.0271512) | 🔵 colmat 1.19× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` |  |
| `solve/n1536/b1 [api-inclusive]` | 53.2574 ± 0.165318 (W 0.0535502) | 65.4642 ± 0.552569 (W 0.322861) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.399617 ± 0.00263746 (W 0.00129724) | 0.595391 ± 0.0111047 (W 0.0100074) | 0.540742 ± 0.00131639 (W 0.00302063) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `solve/n255/b1 [api-inclusive]` | 0.815044 ± 0.0050148 (W 0.00730651) | 0.691628 ± 0.00281746 (W 0.0100614) | - | 🔴 colmat 1.18× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.413396 ± 0.00216538 (W 0.00231516) | 0.61448 ± 0.00916226 (W 0.0108773) | 0.546853 ± 0.00104711 (W 0.00153786) | 🔵 colmat 1.49× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `solve/n257/b1 [api-inclusive]` | 0.822273 ± 0.00112334 (W 0.00243038) | 0.678859 ± 0.0073579 (W 0.0114045) | - | 🔴 colmat 1.21× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.92223 ± 0.0729313 (W 0.00302348) | 2.75325 ± 0.0403139 (W 0.0489303) | 2.18481 ± 0.000913583 (W 0.00284201) | 🔵 colmat 1.43× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.42126 ± 0.0086751 (W 0.0069697) | 3.04608 ± 0.0327561 (W 0.0270802) | - | 🔴 colmat 1.12× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.95722 ± 0.00308884 (W 0.00251057) | 2.76459 ± 0.0139883 (W 0.0498604) | 2.19633 ± 0.00279662 (W 0.00642617) | 🔵 colmat 1.41× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-openblas` |  |
| `solve/n513/b1 [api-inclusive]` | 3.50474 ± 0.00534427 (W 0.00338343) | 3.02065 ± 0.0124918 (W 0.0483644) | - | 🔴 colmat 1.16× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.18028 ± 0.0907469 (W 0.00646467) | 6.18951 ± 0.0447777 (W 0.00589578) | 7.23432 ± 0.00922205 (W 0.0381566) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 21.9206 ± 0.623113 (W 0.0232231) | 21.7161 ± 0.170123 (W 0.0147327) | 24.1493 ± 0.0300163 (W 0.0116984) | · | 🔵 colmat 1.10× faster than `lapack-openblas` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 6.18611 ± 0.0241965 (W 0.0133791) | 6.16809 ± 0.0259899 (W 0.00295261) | 7.21483 ± 0.0324166 (W 0.0239059) | · | 🔵 colmat 1.17× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 21.7505 ± 0.134818 (W 0.0143564) | 23.1306 ± 1.28932 (W 0.0212207) | 24.1662 ± 0.0118555 (W 0.0256407) | · | 🔵 colmat 1.11× faster than `lapack-openblas` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8681 ± 0.0483107 (W 0.0248411) | 23.7 ± 0.0962271 (W 0.0234904) | 29.7969 ± 0.0214823 (W 0.016968) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 80.6125 ± 0.117892 (W 0.0241077) | 80.2811 ± 0.113988 (W 0.0425526) | 99.1853 ± 0.181236 (W 0.0294087) | · | 🔵 colmat 1.23× faster than `lapack-openblas` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `4T` (CPU 0-3, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-openblas (ms) | vs `faer` | vs `lapack-openblas` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 23.8069 ± 0.0385353 (W 0.0119328) | 23.7416 ± 0.0544096 (W 0.0150561) | 29.7701 ± 0.0884729 (W 0.0154518) | · | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `gemm/1536x1536x1536/b1` | 80.7613 ± 0.415711 (W 0.0358428) | 80.4045 ± 0.400749 (W 0.0419891) | 99.9361 ± 0.726009 (W 0.0380623) | · | 🔵 colmat 1.24× faster than `lapack-openblas` |  |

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
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor openblas --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-openblas/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 4 --label p276.2-large-openblas-t4-all --regimes linalg-large,gemm-large,linalg-boundary`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T101121Z-p276.2-large-openblas-t4-all/`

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
  - 4T: min 2000000 kHz, mean 2946543.304 kHz, median 2968881.5 kHz; max 46.875 °C; observer `8-15`; min_freq_khz 2850000 (9 cell(s), 2583 sample(s))  **WARNING: run0-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-4t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (97 sample(s) across 8 cell(s); recorded; run kept).**
</details>

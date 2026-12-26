# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T15:40:56.878428Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 0.69%, worst 10.98% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 8 of 272 engine cells exceed 5% and carry `!`; median within-process relative SD 0.35%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.79888 ± 0.0160367 (W 0.00725657) | 32.2869 ± 0.126172 (W 0.256668) | - | 🔵 colmat 11.54× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 7.35902 ± 0.03233 (W 0.0154808) | 14.7878 ± 0.0512033 (W 0.0622988) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 8.20633 ± 0.0392375 (W 0.0529855) | 76.6192 ± 0.139931 (W 0.237745) | - | 🔵 colmat 9.34× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 19.4787 ± 0.242526 (W 0.041427) | 34.842 ± 0.0534125 (W 0.104416) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.63708 ± 0.00462321 (W 0.00480221) | 3.36685 ± 0.0166211 (W 0.055965) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.18421 ± 0.000386825 (W 0.00988193) | 5.88018 ± 0.0384456 (W 0.0187057) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.95542 ± 0.0215936 (W 0.00622905) | 6.75229 ± 0.077452 (W 0.0550893) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 6.2016 ± 0.025623 (W 0.0281598) | 13.9932 ± 0.0115505 (W 0.0680934) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.81237 ± 0.0106412 (W 0.0204335) | 25.4818 ± 0.0795455 (W 0.253332) | - | 🔵 colmat 9.06× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 4.57875 ± 0.0397881 (W 0.0219673) | 14.2715 ± 0.0617183 (W 0.0636016) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 8.33868 ± 0.0610193 (W 0.048046) | 65.4196 ± 0.122728 (W 0.175524) | - | 🔵 colmat 7.85× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 12.59 ± 0.180672 (W 0.0500988) | 33.9328 ± 0.191162 (W 0.131155) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.70253 ± 0.00127154 (W 0.0109376) | 51.6403 ± 0.0102414 (W 0.143532) | - | 🔵 colmat 10.98× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 13.7483 ± 0.0456827 (W 0.0475419) | 120.417 ± 0.572442 (W 0.499817) | - | 🔵 colmat 8.76× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 10.1947 ± 0.0663416 (W 0.0183462) | 58.5048 ± 0.165568 (W 0.285155) | - | 🔵 colmat 5.74× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 15.5159 ± 0.164606 (W 0.0168402) | 25.9618 ± 0.026238 (W 0.833552) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 35.9148 ± 0.865297 (W 0.0758336) | 145.872 ± 0.84558 (W 0.957293) | - | 🔵 colmat 4.06× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 44.0492 ± 0.247058 (W 0.0645124) | 77.1508 ± 3.79835 (W 3.31304) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 55.3464 ± 0.219996 (W 0.10543) | 119.234 ± 2.21707 (W 0.430992) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 55.2521 ± 1.59112 (W 0.153407) | 117.899 ± 0.738327 (W 0.125165) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 144.626 ± 0.268612 (W 0.31114) | 290.299 ± 0.961152 (W 0.153673) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 150.132 ± 0.111828 (W 0.669914) | 297.569 ± 0.197118 (W 0.387958) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 88.7595 ± 0.0743618 (W 0.123075) | 151.493 ± 0.466429 (W 0.221553) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 102.999 ± 0.196477 (W 0.286665) | 164.523 ± 0.198417 (W 2.04056) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 235.051 ± 1.94361 (W 0.270024) | 376.637 ± 2.4746 (W 1.26905) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 268.875 ± 2.46634 (W 0.546896) | 407.502 ± 1.52251 (W 5.07888) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 22.5506 ± 0.0113079 (W 0.0502637) | 60.3886 ± 0.0885931 (W 0.170185) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 27.4561 ± 0.308336 (W 0.286023) | 60.7138 ± 0.0711073 (W 0.260386) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 63.3395 ± 0.161621 (W 0.0722184) | 146.996 ± 0.18178 (W 0.361176) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 74.2209 ± 0.164241 (W 0.304728) | 158.331 ± 0.451995 (W 0.730924) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 2.58147 ± 0.000709563 (W 0.00513653) | 6.00174 ± 0.0248958 (W 0.09253) | 5.22397 ± 0.0120286 (W 0.00805591) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 2.02× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 6.03034 ± 0.0422964 (W 0.0099941) | 6.39636 ± 0.0106791 (W 0.0618012) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 6.5215 ± 0.0118857 (W 0.00874851) | 13.2565 ± 0.0683226 (W 0.0869255) | 12.7756 ± 0.0414083 (W 0.0217127) | 🔵 colmat 2.03× faster than `faer` | 🔵 colmat 1.96× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 16.1785 ± 0.0431921 (W 0.0465748) | 15.1833 ± 0.0448286 (W 0.102485) | - | 🔴 colmat 1.07× slower than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.21281 ± 0.0055622 (W 0.00480795) | 1.7684 ± 0.0203518 (W 0.0398626) | 1.08437 ± 0.00208092 (W 0.00619476) | 🔵 colmat 1.46× faster than `faer` | 🔴 colmat 1.12× slower than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 1.83394 ± 0.00263015 (W 0.00994576) | 1.94686 ± 0.0244415 (W 0.0352664) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 3.25437 ± 0.0500015 (W 0.00983705) | 4.20535 ± 0.0447712 (W 0.078183) | 2.80171 ± 0.0088134 (W 0.0165921) | 🔵 colmat 1.29× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 4.67885 ± 0.0202216 (W 0.00913732) | 5.12316 ± 0.0262935 (W 0.0615799) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.31522 ± 0.00428008 (W 0.00665311) | 5.13013 ± 0.0456383 (W 0.0799619) | 2.74536 ± 0.0220655 (W 0.00696943) | 🔵 colmat 2.22× faster than `faer` | 🔵 colmat 1.19× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 3.15586 ± 0.0101152 (W 0.012367) | 5.92767 ± 0.0123246 (W 0.0798541) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 6.34073 ± 0.00981662 (W 0.0158386) | 12.2506 ± 0.0453272 (W 0.126994) | 7.12647 ± 0.0733968 (W 0.0172782) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 8.38874 ± 0.0158129 (W 0.0296001) | 14.2278 ± 0.0468361 (W 0.151567) | - | 🔵 colmat 1.70× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.36976 ± 0.0304118 (W 0.0072954) | 9.98662 ± 0.0587088 (W 0.0609133) | 8.32825 ± 0.0513591 (W 0.025014) | 🔵 colmat 2.29× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 12.2125 ± 0.045749 (W 0.0114982) | 26.4184 ± 0.139288 (W 0.360895) | 20.3753 ± 0.0119545 (W 0.0490134) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.90214 ± 0.00516152 (W 0.0100655) | 16.8199 ± 0.0592105 (W 0.132607) | 45.7081 ± 0.385297 (W 1.22101) | 🔵 colmat 1.89× faster than `faer` | 🔵 colmat 5.13× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 14.0195 ± 0.0852194 (W 0.018987) | 17.5001 ± 0.115327 (W 0.198993) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 26.0965 ± 0.110046 (W 0.0251659) | 45.4201 ± 0.475683 (W 0.626551) | 100.117 ± 1.88612 (W 1.09253) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 40.1046 ± 0.285465 (W 0.156763) | 57.1287 ± 3.20391 (W 6.54341) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 44.689 ± 0.0736176 (W 0.0446692) | 109.85 ± 1.62835 (W 0.324074) | 176.435 ± 8.08467 (W 1.54433) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 3.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 44.7016 ± 0.00909531 (W 0.0571889) | 111.004 ± 0.375033 (W 0.148413) | - | 🔵 colmat 2.48× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 122.47 ± 0.50485 (W 0.855966) | 270.059 ± 0.59212 (W 0.269112) | 341.99 ± 1.46981 (W 0.744799) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 2.79× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 127.237 ± 1.06428 (W 0.433015) | 278.188 ± 0.212245 (W 0.556992) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 80.4476 ± 0.0387862 (W 0.059263) | 143.272 ± 0.195382 (W 0.225683) | 252.317 ± 0.618837 (W 0.79009) | 🔵 colmat 1.78× faster than `faer` | 🔵 colmat 3.14× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 95.3003 ± 0.107271 (W 0.235969) | 155.16 ± 0.539962 (W 2.8972) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 212.975 ± 0.165056 (W 0.10875) | 359.318 ± 1.03822 (W 0.714647) | 569.604 ± 4.11723 (W 1.11832) | 🔵 colmat 1.69× faster than `faer` | 🔵 colmat 2.67× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 246.73 ± 0.137732 (W 0.335706) | 389.305 ± 0.559881 (W 5.25968) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 22.0849 ± 0.029486 (W 0.0429501) | 56.7594 ± 0.403953 (W 0.291596) | 103.321 ± 0.62208 (W 0.807312) | 🔵 colmat 2.57× faster than `faer` | 🔵 colmat 4.68× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 26.7751 ± 0.0545467 (W 0.147031) | 57.024 ± 0.148946 (W 0.211884) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 61.8298 ± 0.131541 (W 0.0444765) | 138.492 ± 0.254885 (W 0.346864) | 264.677 ± 0.404533 (W 2.96456) | 🔵 colmat 2.24× faster than `faer` | 🔵 colmat 4.28× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 72.8605 ± 0.17566 (W 0.337747) | 149.937 ± 0.196763 (W 0.663635) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 8.17786 ± 0.0649184 (W 0.025494) | 38.3 ± 0.172105 (W 0.747054) | - | 🔵 colmat 4.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 16.7334 ± 0.192627 (W 0.0298991) | 20.5403 ± 0.0915157 (W 0.0543784) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 30.0391 ± 0.239877 (W 0.278794) | 86.5957 ± 0.152523 (W 0.289992) | - | 🔵 colmat 2.88× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 43.1414 ± 0.053162 (W 0.17818) | 71.1665 ± 1.55009 (W 0.590249) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.36303 ± 0.00335305 (W 0.00483764) | 6.47194 ± 0.0469071 (W 0.139623) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 5.31132 ± 0.0235344 (W 0.0140102) | 8.38544 ± 0.357927 (W 0.0379038) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1` | 9.51765 ± 0.0462117 (W 0.010845) | 14.4388 ± 0.251987 (W 0.190762) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1 [api-inclusive]` | 21.6172 ± 0.254295 (W 0.023017) | 32.0556 ± 0.128335 (W 0.095584) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 8.47716 ± 0.0170915 (W 0.0181774) | 30.9608 ± 0.0714342 (W 0.113319) | - | 🔵 colmat 3.65× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 12.0405 ± 0.0720601 (W 0.0572726) | 20.4032 ± 0.0887031 (W 0.0879569) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 30.455 ± 0.0433251 (W 0.174397) | 75.0924 ± 0.579343 (W 0.763803) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 43.2946 ± 0.0772922 (W 0.108208) | 71.093 ± 0.347211 (W 0.304907) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 13.8243 ± 0.0741088 (W 0.0225685) | 59.0639 ± 0.137654 (W 0.417315) | - | 🔵 colmat 4.27× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 48.7926 ± 0.0810918 (W 0.179971) | 140.008 ± 1.08539 (W 1.26646) | - | 🔵 colmat 2.87× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 30.567 ± 0.503804 (W 0.0467472) | 80.3056 ± 0.440106 (W 0.700468) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 42.0861 ± 0.177044 (W 0.169668) | 59.2064 ± 1.8112 (W 4.38981) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 100.739 ± 3.14141 (W 0.662451) | 214.246 ± 1.42785 (W 1.77352) | - | 🔵 colmat 2.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 122.273 ± 0.338883 (W 0.216749) | 184.552 ± 1.32617 (W 1.98473) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 98.7355 ± 1.24186 (W 0.7561) | 157.558 ± 1.54221 (W 0.368941) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1024/b1 [api-inclusive]` | 98.9021 ± 2.25307 (W 0.939851) | 159.235 ± 1.73458 (W 1.67939) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 340.356 ± 2.92333 (W 4.28541) | 465.087 ± 3.61021 (W 0.484902) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 348.414 ± 1.65651 (W 3.63085) | 477.095 ± 0.978282 (W 1.70242) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 157.339 ± 1.30546 (W 0.779486) | 219.585 ± 0.632467 (W 0.477571) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1024/b1 [api-inclusive]` | 188.259 ± 2.2742 (W 0.71024) | 247.004 ± 0.790605 (W 2.07062) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 503.715 ± 1.44698 (W 0.627779) | 651.08 ± 1.55521 (W 2.10537) | - | 🔵 colmat 1.29× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 571.229 ± 1.02577 (W 1.59507) | 722.98 ± 3.0769 (W 3.37533) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 52.54 ± 0.0929245 (W 0.0600758) | 98.7953 ± 0.160661 (W 0.653997) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 60.2307 ± 0.676927 (W 0.213006) | 106.732 ± 0.497639 (W 0.616134) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 163.693 ± 0.189481 (W 0.21343) | 264.867 ± 0.956517 (W 0.687853) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 187.993 ± 0.48717 (W 0.266934) | 289.4 ± 1.87296 (W 1.54732) | - | 🔵 colmat 1.54× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 6.90276 ± 0.0130889 (W 0.00753982) | 10.5451 ± 0.0360759 (W 0.0450245) | 8.96605 ± 0.000167375 (W 0.00633125) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 14.7262 ± 0.0770199 (W 0.0372176) | 11.9728 ± 0.0177743 (W 0.092808) | - | 🔴 colmat 1.23× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 20.8464 ± 0.0466771 (W 0.107106) | 27.6649 ± 0.174597 (W 0.239529) | 28.4275 ± 0.142965 (W 0.0305981) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `lu/n1536/b1 [api-inclusive]` | 39.5936 ± 0.183102 (W 0.186138) | 51.8256 ± 0.125596 (W 0.365667) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.34187 ± 0.0394781 (W 0.00982552) | 4.06596 ± 0.0244845 (W 0.0688559) | 4.10545 ± 0.0264302 (W 0.0208758) | 🔵 colmat 1.22× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 4.52577 ± 0.010558 (W 0.00986919) | 4.73034 ± 0.0867648 (W 0.0696928) | - | · | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 9.69969 ± 0.133739 (W 0.0143055) | 10.6902 ± 0.0249155 (W 0.0691932) | 10.427 ± 0.0102134 (W 0.0212389) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `cholesky/n1536/b1 [api-inclusive]` | 19.8779 ± 0.0634112 (W 0.0388869) | 23.272 ± 0.0659226 (W 0.0928355) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.83667 ± 0.00452442 (W 0.0165045) | 10.3487 ± 0.046378 (W 0.0566832) | 7.31829 ± 0.0135216 (W 0.0183574) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` |  |
| `solve/n1024/b1 [api-inclusive]` | 8.5966 ± 0.00557914 (W 0.0138969) | 11.7511 ± 0.0494128 (W 0.062414) | - | 🔵 colmat 1.37× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 20.9316 ± 0.0172765 (W 0.0334241) | 27.3961 ± 0.0965447 (W 0.27608) | 25.1081 ± 0.0582472 (W 0.0367792) | 🔵 colmat 1.31× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-aocl` |  |
| `solve/n1536/b1 [api-inclusive]` | 39.813 ± 0.101598 (W 0.0819372) | 52.2685 ± 0.126078 (W 0.324688) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 12.5216 ± 0.0619015 (W 0.0178366) | 22.6787 ± 0.0583351 (W 0.300035) | 34.2346 ± 0.156151 (W 0.0764041) | 🔵 colmat 1.81× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 38.7677 ± 0.0540994 (W 0.0966522) | 61.6168 ± 2.07711 (W 1.07568) | 87.9247 ± 0.757664 (W 0.396475) | 🔵 colmat 1.59× faster than `faer` | 🔵 colmat 2.27× faster than `lapack-aocl` | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 27.209 ± 0.032005 (W 0.0244435) | 43.4078 ± 0.185262 (W 0.67755) | 58.1461 ± 0.160015 (W 0.0440854) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 2.14× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 39.6922 ± 0.0806486 (W 0.104644) | 48.456 ± 2.23825 (W 1.97302) | - | 🔵 colmat 1.22× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 87.5697 ± 0.129562 (W 0.0636055) | 127.245 ± 1.25617 (W 1.5031) | 161.799 ± 0.124055 (W 0.185897) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.85× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 117.936 ± 0.16498 (W 0.213395) | 164.218 ± 1.81647 (W 1.96417) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 87.918 ± 0.230823 (W 0.53185) | 149.708 ± 1.60405 (W 0.329769) | 151.139 ± 0.490415 (W 0.600025) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 88.1125 ± 0.0900925 (W 0.750171) | 148.582 ± 0.598646 (W 0.191576) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 317.844 ± 0.921113 (W 0.881153) | 444.787 ± 3.26494 (W 0.539855) | 417.513 ± 1.78114 (W 1.47216) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 327.907 ± 1.41534 (W 0.902221) | 459.443 ± 1.3736 (W 1.19398) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 147.45 ± 0.294005 (W 0.163069) | 211.704 ± 0.481136 (W 1.09525) | 271.412 ± 1.01256 (W 3.1988) | 🔵 colmat 1.44× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 177.218 ± 0.604884 (W 0.319878) | 237.789 ± 0.384325 (W 2.80356) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 487.116 ± 1.29756 (W 0.755313) | 632.515 ± 2.02419 (W 1.61494) | 744.743 ± 4.42121 (W 1.13374) | 🔵 colmat 1.30× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 553.594 ± 0.864098 (W 1.3016) | 702.238 ± 4.0523 (W 2.79078) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `8T` (CPU 0-7, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 51.6354 ± 0.0575426 (W 0.119127) | 95.4688 ± 0.339019 (W 0.494493) | 479.272 ± 0.893104 (W 0.267689) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 9.28× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 59.3617 ± 0.132403 (W 0.328099) | 103.098 ± 0.314815 (W 0.635953) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 160.391 ± 0.15169 (W 0.0779945) | 251.767 ± 2.76691 (W 1.46982) | 2006.39 ± 12.4769 (W 1.02819) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 12.51× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 185.937 ± 0.330467 (W 0.347372) | 282.28 ± 0.600646 (W 1.93204) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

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
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-aocl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 8 --label p276.2-large-aocl-t8-b --regimes linalg-large --families lu,cholesky,solve,qr_factor,qr,svd_values,svd_thin,eigh`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T151505Z-p276.2-large-aocl-t8-b/`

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
- CPU sets: 8T -> `0-7`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 8T: **allocated**, process allowed `0-7` (8 CPUs, per NUMA node 8, 4 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 8T: min 2000000 kHz, mean 2899051.123 kHz, median 2969622.0 kHz; max 52.875 °C; observer `8-15`; min_freq_khz 2850000 (3 cell(s), 5846 sample(s))  **WARNING: run0-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-8t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (513 sample(s) across 3 cell(s); recorded; run kept).**
</details>

# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-26T13:11:36.795942Z`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.42%, worst 989.15% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 113 of 688 engine cells exceed 5% and carry `!`; median within-process relative SD 1.09%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33326 ± 0.0052761 (W 0.0131539) | 2.73042 ± 0.140538 (W 0.111507) | 3.38614 ± 0.163353 (W 0.374551) | 🔵 colmat 1.17× faster than `faer` (marginal: spread 0.69 of the difference) | 🔵 colmat 1.45× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.64555 ± 0.0994899 (W 0.170616) | 6.60118 ± 0.0510809 (W 0.146478) | 11.0055 ± 0.197975 (W 0.800247) | · | 🔵 colmat 1.66× faster than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.33356 ± 0.00652889 (W 0.00802729) | 2.71375 ± 0.155156 (W 0.147632) | 3.46113 ± 0.112623 (W 0.034444) | 🔵 colmat 1.16× faster than `faer` (marginal: spread 0.80 of the difference) | 🔵 colmat 1.48× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/1536x1536x1536/b1` | 6.60425 ± 0.0456457 (W 0.122932) | 6.63594 ± 0.0655146 (W 0.124939) | 11.0113 ± 0.0726491 (W 0.685213) | · | 🔵 colmat 1.67× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.10055 ± 0.00834511 (W 0.0186343) | 7.12303 ± 0.0493135 (W 0.036076) | 15.8911 ± 0.0398675 (W 0.0395513) | · | 🔵 colmat 2.24× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.447 ± 0.121109 (W 0.272293) | 22.4166 ± 0.0458131 (W 0.439544) | 51.1303 ± 0.162058 (W 0.188972) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.10668 ± 0.0517862 (W 0.0413431) | 7.14363 ± 0.0149278 (W 0.0419857) | 15.7889 ± 0.0338248 (W 0.126158) | · | 🔵 colmat 2.22× faster than `lapack-mkl` |  |
| `gemm/1536x1536x1536/b1` | 22.4527 ± 0.123731 (W 0.510176) | 22.5069 ± 0.282863 (W 0.457643) | 51.096 ± 0.229017 (W 0.62583) | · | 🔵 colmat 2.28× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.416486 ± 0.00443288 (W 0.00461678) | 0.748207 ± 0.0223853 (W 0.0240082) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.540853 ± 0.000829713 (W 0.00361576) | 0.592031 ± 0.0106744 (W 0.0334702) | - | 🔵 colmat 1.09× faster than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.32085 ± 0.00320531 (W 0.00189384) | 0.768424 ± 0.00787451 (W 0.0357535) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 0.543053 ± 0.00380952 (W 0.00191692) | 0.553552 ± 0.00904094 (W 0.0393488) | - | · | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.01572 ± 0.00508228 (W 0.00924292) | 3.37614 ± 0.0414481 (W 0.05829) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 2.11097 ± 0.0392405 (W 0.0116195) | 2.85439 ± 0.0338814 (W 0.0642823) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.08064 ± 0.000883124 (W 0.00725168) | 3.59213 ± 0.0432613 (W 0.0746635) | - | 🔵 colmat 3.32× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 2.14071 ± 0.0312223 (W 0.0295033) | 2.37089 ± 0.0337652 (W 0.0689462) | - | 🔵 colmat 1.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.14474 ± 0.00843604 (W 0.00722968) | 1.29939 ± 0.00549888 (W 0.00169277) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.33534 ± 0.00709368 (W 0.0111427) | 1.75555 ± 0.0011772 (W 0.00407724) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.17842 ± 0.00853411 (W 0.00728592) | 1.32039 ± 0.00231903 (W 0.00168911) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.36203 ± 0.00904895 (W 0.00423518) | 1.26172 ± 0.00382194 (W 0.00331201) | - | 🔴 colmat 1.08× slower than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.89311 ± 0.0209971 (W 0.104663) | 7.1365 ± 0.0604255 (W 0.0567412) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.64472 ± 0.0453116 (W 0.0217702) | 10.6738 ± 0.0480682 (W 0.328781) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.94595 ± 0.023341 (W 0.0116396) | 7.19151 ± 0.052821 (W 0.0777952) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.71806 ± 0.238378 (W 0.420707) | 6.96694 ± 0.12368 (W 0.0857677) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.121936 ± 0.000924543 (W 0.000690522) | 0.414817 ± 0.00903789 (W 0.0427003) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.146186 ± 0.00126118 (W 0.00101078) | 0.243623 ± 0.0137999 (W 0.00920834) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.115276 ± 0.00138474 (W 0.0015507) | 0.397958 ± 0.00485502 (W 0.0390011) | - | 🔵 colmat 3.45× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.144865 ± 0.00203723 (W 0.00289036) | 0.230333 ± 0.00332897 (W 0.0112021) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.383058 ± 0.00281009 (W 0.00348427) | 1.29401 ± 0.0403047 (W 0.0510351) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.521923 ± 0.0152562 (W 0.00349025) | 1.13494 ± 0.0370094 (W 0.0195976) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.372108 ± 0.00378786 (W 0.000991735) | 1.31334 ± 0.0364103 (W 0.0753482) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.569932 ± 0.00152004 (W 0.00330333) | 1.04258 ± 0.0138867 (W 0.0321476) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00756 ± 9.0185e-05 (W 0.000132205) | 0.00758 ± 2.51661e-05 (W 4.67247e-05) | 0.00571 ± 2.08167e-05 (W 2.72984e-05) | · | 🔴 colmat 1.32× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00748 ± 5.7735e-05 (W 0.000103054) | 0.007669 ± 2.28108e-05 (W 4.81892e-05) | 0.0058 ± 1e-05 (W 3.65267e-05) | · | 🔴 colmat 1.29× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.024899 ± 0.0966636 (W 0.000496872) | 0.026079 ± 0.000101589 (W 0.00079768) | 0.021699 ± 0.00215957 (W 0.000124033) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.02052 ± 0.000233017 (W 0.000177787) | 0.023569 ± 0.000336502 (W 0.000534031) | 0.02182 ± 0.000266815 (W 0.000325664) | 🔵 colmat 1.15× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.3036 ± 0.00409378 (W 0.00407251) | 0.716687 ± 0.0131649 (W 0.0854597) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 0.335009 ± 0.0024662 (W 0.00146878) | 0.494125 ± 0.00151572 (W 0.0148812) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.29974 ± 0.000453578 (W 0.00220043) | 0.725977 ± 0.0496649 (W 0.0300741) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.524384 ± 0.00298826 (W 0.00534794) | 0.509454 ± 0.00382124 (W 0.015802) | - | · | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.902222 ± 0.00291141 (W 0.00228888) | 3.24744 ± 0.0390106 (W 0.0335554) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 2.06963 ± 0.0228526 (W 0.00458932) | 2.50761 ± 0.0468711 (W 0.0541752) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.966 ± 0.00859117 (W 0.00711364) | 3.28233 ± 0.0293957 (W 0.0814723) | - | 🔵 colmat 3.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 2.07102 ± 0.103038 (W 0.778153) | 2.27593 ± 0.0355883 (W 0.0608001) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.537813 ± 0.00105699 (W 0.00269545) | 2.79543 ± 0.0410205 (W 0.0409682) | - | 🔵 colmat 5.20× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.556572 ± 0.00197866 (W 0.00586582) | 2.90131 ± 0.0168046 (W 0.0217125) | - | 🔵 colmat 5.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.61171 ± 0.00640439 (W 0.00249061) | 9.93543 ± 0.078337 (W 0.110979) | - | 🔵 colmat 6.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.62584 ± 0.00837664 (W 0.00501289) | 8.72415 ± 0.0340137 (W 0.0788798) | - | 🔵 colmat 5.37× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.653739 ± 0.00265273 (W 0.00508475) | 3.30694 ± 0.250512 (W 0.632381) | - | 🔵 colmat 5.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 1.06437 ± 0.00383608 (W 0.00801776) | 3.0371 ± 0.0298911 (W 0.0278633) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 0.698007 ± 0.00346004 (W 0.00670527) | 3.45796 ± 0.385684 (W 0.0832889) | - | 🔵 colmat 4.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 1.07706 ± 0.00688346 (W 0.00680046) | 2.88114 ± 0.176258 (W 0.012967) | - | 🔵 colmat 2.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 2.29068 ± 0.0910247 (W 0.611437) | 12.7399 ± 0.094394 (W 0.293947) | - | 🔵 colmat 5.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1 [api-inclusive]` | 3.67978 ± 0.00836948 (W 0.0111276) | 9.1887 ± 0.107003 (W 0.112033) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 2.18645 ± 0.0919195 (W 0.0328566) | 11.155 ± 0.0514242 (W 0.115129) | - | 🔵 colmat 5.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1 [api-inclusive]` | 3.70551 ± 0.00978482 (W 0.012704) | 8.11851 ± 0.0314909 (W 0.311386) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.59955 ± 0.0133127 (W 0.007852) | 8.09091 ± 0.182191 (W 0.0829505) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 3.61148 ± 0.0102445 (W 0.0152038) | 8.09492 ± 0.180941 (W 0.0870227) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.58735 ± 0.02176 (W 0.00842211) | 6.56068 ± 0.0220794 (W 0.0332981) | - | 🔵 colmat 1.83× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.58919 ± 0.235308 (W 0.00493035) | 6.58669 ± 0.176998 (W 0.467156) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1` | 12.8513 ± 0.0778105 (W 0.02526) | 32.5608 ± 0.237268 (W 0.904657) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 12.7345 ± 0.404752 (W 0.383369) | 31.9054 ± 0.0430651 (W 0.407775) | - | 🔵 colmat 2.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n513/b1` | 12.8044 ± 0.548654 (W 0.0855926) | 23.5376 ± 0.706757 (W 0.741621) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n513/b1 [api-inclusive]` | 12.7863 ± 0.15883 (W 1.32315) | 23.7039 ± 0.275519 (W 0.713812) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.25792 ± 0.0354129 (W 0.00780988) | 10.913 ± 0.165481 (W 0.309398) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 6.23269 ± 0.0372127 (W 0.0113229) | 10.6305 ± 0.212115 (W 0.226595) | - | 🔵 colmat 1.71× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 6.21098 ± 0.00315367 (W 0.00942504) | 8.63575 ± 0.03917 (W 0.0509909) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 6.22204 ± 0.0085719 (W 0.00870434) | 8.77107 ± 0.323087 (W 0.430306) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 21.9614 ± 0.0699952 (W 0.0942095) | 41.9438 ± 0.407549 (W 1.26397) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 22.0262 ± 0.0968963 (W 0.867974) | 42.8628 ± 0.235031 (W 1.00985) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 22.0472 ± 0.170222 (W 0.0881986) | 31.24 ± 0.188012 (W 0.852401) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 22.0933 ± 0.0768065 (W 0.0379894) | 32.5673 ± 0.573759 (W 1.22091) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.92929 ± 0.0985341 (W 0.0121937) | 5.47118 ± 0.0354322 (W 0.149849) | - | 🔵 colmat 2.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 1.91162 ± 0.044804 (W 0.0821564) | 5.37644 ± 0.127114 (W 0.0794729) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.93273 ± 0.00983521 (W 0.00624424) | 5.24434 ± 0.0162384 (W 0.0609837) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.92694 ± 0.0555011 (W 0.120492) | 5.29844 ± 0.116661 (W 0.0680091) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n511/b1` | 6.4564 ± 0.0459336 (W 0.014477) | 18.8727 ± 0.106169 (W 0.29397) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 6.55019 ± 0.324934 (W 0.0117916) | 19.1371 ± 0.189117 (W 0.202699) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1` | 6.98124 ± 0.221732 (W 0.0846589) | 18.5294 ± 0.354172 (W 0.607568) | - | 🔵 colmat 2.65× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n513/b1 [api-inclusive]` | 6.89489 ± 0.00903935 (W 0.0881995) | 18.6532 ± 0.0659245 (W 0.162477) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.247232 ± 0.00159889 (W 0.00149334) | 0.477395 ± 0.020415 (W 0.0326411) | 0.267812 ± 0.00502018 (W 0.0044566) | 🔵 colmat 1.93× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.484444 ± 0.00115773 (W 0.00287485) | 0.554172 ± 0.0248762 (W 0.030143) | - | 🔵 colmat 1.14× faster than `faer` (marginal: spread 0.68 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.262902 ± 0.00115538 (W 0.00472273) | 0.497554 ± 0.0135311 (W 0.018536) | 0.274151 ± 0.00533182 (W 0.00464351) | 🔵 colmat 1.89× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.494794 ± 0.000485558 (W 0.0026781) | 0.546763 ± 0.00555432 (W 0.0513173) | - | 🔵 colmat 1.11× faster than `faer` (marginal: spread 0.99 of the difference) | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.865983 ± 0.00346991 (W 0.00208264) | 2.13396 ± 0.0111409 (W 0.0503297) | 0.877023 ± 0.00164151 (W 0.00978406) | 🔵 colmat 2.46× faster than `faer` | · |  |
| `lu/n511/b1 [api-inclusive]` | 1.85911 ± 0.0116089 (W 0.00691719) | 2.77486 ± 0.0825893 (W 0.055988) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1` | 0.90831 ± 0.00136491 (W 0.00636504) | 2.14163 ± 0.0691809 (W 0.109106) | 0.916141 ± 0.0470752 (W 0.0085997) | 🔵 colmat 2.36× faster than `faer` | · | `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.83491 ± 0.00112092 (W 0.00571811) | 2.39946 ± 0.0233539 (W 0.0516291) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.07984 ± 0.00802141 (W 0.0067174) | 1.29865 ± 0.00147495 (W 0.0011835) | 8.2169 ± 0.0140924 (W 0.00454007) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 7.61× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.26569 ± 0.00460558 (W 0.0143239) | 1.74572 ± 0.00138384 (W 0.00717708) | - | 🔵 colmat 1.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.09418 ± 0.0134596 (W 0.0106737) | 1.31187 ± 0.00379501 (W 0.00215245) | 8.40457 ± 0.00302153 (W 0.00933905) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 7.68× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.29792 ± 0.00320768 (W 0.00490401) | 1.24262 ± 0.00134564 (W 0.00317369) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.86782 ± 0.0600401 (W 0.15391) | 7.10928 ± 0.0279663 (W 0.19199) | 66.6382 ± 0.0453726 (W 0.063406) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 17.23× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.39275 ± 0.0243054 (W 0.0858116) | 10.5445 ± 0.058287 (W 0.145155) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.78927 ± 0.175347 (W 0.00710622) | 7.26335 ± 2.24967 (W 0.153306) | 67.5146 ± 0.019417 (W 0.0476467) | · | 🔵 colmat 17.82× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.43732 ± 0.208255 (W 0.0165252) | 6.71942 ± 0.17433 (W 0.096877) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.112386 ± 0.00129085 (W 0.00327982) | 0.191424 ± 0.00388961 (W 0.0109721) | 0.28668 ± 0.00806787 (W 0.0262033) | 🔵 colmat 1.70× faster than `faer` | 🔵 colmat 2.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.146695 ± 0.00135229 (W 0.000674982) | 0.239642 ± 0.00303052 (W 0.0129163) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.104736 ± 0.0010882 (W 0.00117319) | 0.182504 ± 0.00110964 (W 0.0114491) | 0.283001 ± 0.017894 (W 0.0250731) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.141946 ± 0.00267967 (W 0.00169804) | 0.232623 ± 0.0134962 (W 0.01938) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.347549 ± 0.000859438 (W 0.00270773) | 0.856044 ± 0.00945094 (W 0.0215856) | 0.839534 ± 0.0491872 (W 0.0534349) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 2.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 0.506705 ± 0.00472234 (W 0.00273319) | 1.10852 ± 0.0585819 (W 0.0316189) | - | 🔵 colmat 2.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1` | 0.351099 ± 0.000391067 (W 0.00154354) | 0.810855 ± 0.130633 (W 0.0166374) | 0.794315 ± 0.056928 (W 0.0666213) | 🔵 colmat 2.31× faster than `faer` | 🔵 colmat 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.485265 ± 0.00173079 (W 0.00322539) | 1.02262 ± 0.00559509 (W 0.0220702) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00887 ± 0.000197315 (W 0.00016419) | 0.00804 ± 3.25115e-05 (W 3.95765e-05) | 0.00547 ± 5.7735e-06 (W 2.02781e-05) | 🔴 colmat 1.10× slower than `faer` | 🔴 colmat 1.62× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00921 ± 8.14453e-05 (W 0.000118166) | 0.008 ± 6.80686e-05 (W 6.88927e-05) | 0.00554 ± 6.35085e-06 (W 1.88733e-05) | 🔴 colmat 1.15× slower than `faer` | 🔴 colmat 1.66× slower than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.028799 ± 0.000590525 (W 0.000336746) | 0.030239 ± 0.000200749 (W 0.000171114) | 0.02351 ± 0.00142439 (W 0.000176057) | · | 🔴 colmat 1.22× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.026459 ± 0.000496689 (W 0.000426383) | 0.026629 ± 0.000360971 (W 0.000339882) | 0.021319 ± 0.00011537 (W 0.00017089) | · | 🔴 colmat 1.24× slower than `lapack-mkl` |  |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.228042 ± 0.00150641 (W 0.00090571) | 0.396428 ± 0.0108499 (W 0.0223711) | 0.260432 ± 0.00218518 (W 0.00390394) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.294971 ± 0.00175765 (W 0.00175218) | 0.474776 ± 0.0127523 (W 0.0173394) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.237952 ± 0.000789177 (W 0.00255144) | 0.429706 ± 0.12613 (W 0.0165734) | 0.267362 ± 0.00431055 (W 0.00407108) | · | 🔵 colmat 1.12× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n257/b1 [api-inclusive]` | 0.473345 ± 0.00395584 (W 0.00351221) | 0.497794 ± 0.00760061 (W 0.0115842) | - | 🔵 colmat 1.05× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.744846 ± 0.00445547 (W 0.00395919) | 1.87961 ± 0.0466058 (W 0.0506064) | 0.901482 ± 0.00631088 (W 0.224221) | 🔵 colmat 2.52× faster than `faer` | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) |  |
| `solve/n511/b1 [api-inclusive]` | 1.77571 ± 0.00440072 (W 0.00567788) | 2.49341 ± 0.0228196 (W 0.0526976) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.782096 ± 0.00187735 (W 0.00598284) | 1.98446 ± 0.0112952 (W 0.0412371) | 0.907262 ± 5.17672 (W 0.0129954) | 🔵 colmat 2.54× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.78848 ± 0.129484 (W 0.141123) | 2.25214 ± 0.0434205 (W 0.0618668) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.470215 ± 0.00309482 (W 0.00253921) | 2.08783 ± 0.00645284 (W 0.0161335) | 0.353839 ± 0.00587641 (W 0.00464781) | 🔵 colmat 4.44× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.480885 ± 0.00293889 (W 0.0021316) | 2.17157 ± 0.241274 (W 0.623558) | 0.362359 ± 0.00432098 (W 0.0069386) | 🔵 colmat 4.52× faster than `faer` | 🔴 colmat 1.33× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n511/b1` | 1.40756 ± 0.00334636 (W 0.00356651) | 5.77221 ± 0.0455219 (W 0.0633645) | 1.51918 ± 0.0420747 (W 0.0115971) | 🔵 colmat 4.10× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` (marginal: spread 0.74 of the difference) | `!` between-start range over 5% |
| `qr_factor/n513/b1` | 1.39892 ± 0.00367635 (W 0.00424415) | 5.14058 ± 0.178854 (W 0.0675004) | 1.52855 ± 0.0127447 (W 0.0888579) | 🔵 colmat 3.67× faster than `faer` | 🔵 colmat 1.09× faster than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.606741 ± 0.000980668 (W 0.00389074) | 2.60024 ± 0.142884 (W 0.0304947) | 0.595331 ± 0.00350871 (W 0.0067513) | 🔵 colmat 4.29× faster than `faer` | · | `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 1.01615 ± 0.00530975 (W 0.00598637) | 2.76709 ± 0.128656 (W 0.0232878) | - | 🔵 colmat 2.72× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.6219 ± 0.00380789 (W 0.0028828) | 3.02286 ± 6.9432 (W 0.580828) | 0.613441 ± 0.00240313 (W 0.00798276) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n257/b1 [api-inclusive]` | 1.03161 ± 0.00559794 (W 0.00388233) | 2.89794 ± 0.172087 (W 0.0198736) | - | 🔵 colmat 2.81× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 1.91912 ± 0.00611526 (W 0.00257923) | 8.70273 ± 0.0617012 (W 0.0586605) | 2.56428 ± 0.0086551 (W 0.00929848) | 🔵 colmat 4.53× faster than `faer` | 🔵 colmat 1.34× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 3.4634 ± 0.0273899 (W 0.00918102) | 9.85402 ± 0.445787 (W 0.331729) | - | 🔵 colmat 2.85× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.90106 ± 0.00334624 (W 0.00525681) | 7.82055 ± 0.168231 (W 0.128099) | 2.69058 ± 0.0170859 (W 0.0343913) | 🔵 colmat 4.11× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.50642 ± 0.0293944 (W 0.0188899) | 8.16184 ± 0.0306369 (W 0.0669138) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 3.59642 ± 0.0189037 (W 0.0128172) | 8.27713 ± 0.0940086 (W 0.112774) | 3.58085 ± 0.00664697 (W 0.00479333) | 🔵 colmat 2.30× faster than `faer` | · |  |
| `svd_values/n255/b1 [api-inclusive]` | 3.5779 ± 0.00763352 (W 0.00590474) | 8.33677 ± 0.0287173 (W 0.147128) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.61372 ± 0.0725124 (W 0.0188565) | 6.52887 ± 0.0349285 (W 0.0151644) | 3.66886 ± 0.140453 (W 0.00996369) | 🔵 colmat 1.81× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n257/b1 [api-inclusive]` | 3.70894 ± 0.124704 (W 0.374027) | 6.58064 ± 0.0607318 (W 0.0259004) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n511/b1` | 12.7789 ± 0.175892 (W 0.0906411) | 32.3743 ± 0.373376 (W 0.79325) | 12.1427 ± 0.0547659 (W 0.100041) | 🔵 colmat 2.53× faster than `faer` | 🔴 colmat 1.05× slower than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 13.1164 ± 0.428378 (W 0.889212) | 32.191 ± 0.136371 (W 1.5031) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n513/b1` | 12.7648 ± 0.019788 (W 0.0385018) | 23.7182 ± 0.390527 (W 0.939602) | 12.1909 ± 0.0551985 (W 0.0531594) | 🔵 colmat 1.86× faster than `faer` | · |  |
| `svd_values/n513/b1 [api-inclusive]` | 12.9318 ± 0.417985 (W 0.228085) | 23.3259 ± 0.0869671 (W 0.218951) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 6.22117 ± 0.359761 (W 0.0120191) | 10.6619 ± 0.0601848 (W 0.189255) | 7.3169 ± 0.235402 (W 0.0920119) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n255/b1 [api-inclusive]` | 6.2488 ± 0.212915 (W 0.596165) | 10.9785 ± 0.155816 (W 0.249201) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n257/b1` | 6.19502 ± 0.210607 (W 0.0079473) | 8.64724 ± 0.0672909 (W 0.141335) | 7.42016 ± 0.047638 (W 0.383522) | 🔵 colmat 1.40× faster than `faer` | 🔵 colmat 1.20× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n257/b1 [api-inclusive]` | 6.2293 ± 0.0194103 (W 0.0840317) | 8.80862 ± 11.0462 (W 0.0734678) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1` | 21.9784 ± 0.0543848 (W 0.121454) | 42.6115 ± 0.85689 (W 1.44435) | 25.1013 ± 0.18967 (W 0.120024) | 🔵 colmat 1.94× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 21.9657 ± 0.124547 (W 0.367677) | 42.8523 ± 0.353664 (W 1.24656) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 22.0886 ± 0.085032 (W 1.41851) | 31.2775 ± 0.346035 (W 1.21335) | 25.5952 ± 0.0467244 (W 1.19537) | 🔵 colmat 1.42× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 22.0791 ± 0.0350572 (W 1.12098) | 32.3737 ± 0.349586 (W 1.51165) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.89786 ± 0.0449583 (W 0.0159166) | 5.39165 ± 0.164451 (W 0.162386) | 3.34083 ± 0.238589 (W 0.0118678) | 🔵 colmat 2.84× faster than `faer` | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 2.08918 ± 0.116944 (W 0.525993) | 5.40934 ± 0.0353701 (W 0.137667) | - | 🔵 colmat 2.59× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 1.93821 ± 0.0476981 (W 0.0157843) | 5.23609 ± 0.0396399 (W 0.0458562) | 3.3489 ± 0.0681145 (W 0.100875) | 🔵 colmat 2.70× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.94387 ± 0.00814483 (W 0.00871169) | 5.29901 ± 0.0312424 (W 0.0492102) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 6.45922 ± 0.238844 (W 1.14153) | 18.9677 ± 0.15208 (W 0.180617) | 10.5924 ± 0.159353 (W 1.00425) | 🔵 colmat 2.94× faster than `faer` | 🔵 colmat 1.64× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 6.53841 ± 0.0384414 (W 0.0184177) | 19.0873 ± 0.125397 (W 0.344691) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 6.65039 ± 0.09953 (W 0.0393881) | 18.5935 ± 0.0764717 (W 0.859686) | 10.8047 ± 0.0841002 (W 0.176816) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 6.63747 ± 0.0757058 (W 0.330763) | 18.7946 ± 0.203791 (W 0.257056) | - | 🔵 colmat 2.83× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.62148 ± 0.000620094 (W 0.00834549) | 0.98727 ± 0.0184828 (W 0.0338128) | - | 🔵 colmat 1.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n255/b1 [api-inclusive]` | 1.03736 ± 0.00155744 (W 0.00486937) | 1.06383 ± 0.0414605 (W 0.0277153) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.61332 ± 0.00187998 (W 0.00339528) | 1.01585 ± 0.0147569 (W 0.0512364) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1 [api-inclusive]` | 1.04328 ± 0.00617947 (W 0.00271084) | 0.874601 ± 0.00263065 (W 0.0323385) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.92013 ± 0.00532387 (W 0.00310185) | 4.18571 ± 0.0670787 (W 0.189987) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.93394 ± 0.0164734 (W 0.00900012) | 4.15967 ± 0.0561234 (W 0.103872) | - | 🔵 colmat 1.06× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.99267 ± 4.05205 (W 0.00452378) | 4.26901 ± 0.0114609 (W 0.0571454) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 3.91443 ± 0.0140919 (W 0.00593291) | 3.88333 ± 9.59748 (W 0.098593) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.58061 ± 0.020347 (W 0.0125222) | 2.80287 ± 0.005249 (W 0.00183508) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.96472 ± 0.0283704 (W 0.0150424) | 3.84693 ± 0.0475885 (W 0.00915061) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.61717 ± 0.00312759 (W 0.0118667) | 2.88887 ± 0.0330116 (W 0.00959438) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 2.0043 ± 0.00735727 (W 0.00701697) | 2.91366 ± 0.0341771 (W 0.00369727) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.56081 ± 0.01439 (W 0.0174469) | 12.3982 ± 6.2385 (W 0.0809672) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.61696 ± 0.537182 (W 0.52993) | 15.9416 ± 0.0970394 (W 0.215865) | - | 🔵 colmat 2.09× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n513/b1` | 5.60692 ± 0.352165 (W 0.0182521) | 12.5648 ± 0.142148 (W 0.22124) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.19532 ± 0.26122 (W 0.0103296) | 12.1125 ± 0.0522008 (W 0.0777551) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.273271 ± 0.00148949 (W 0.00212953) | 0.763976 ± 0.00249538 (W 0.112045) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.32945 ± 0.00200133 (W 0.00229098) | 0.460394 ± 0.010834 (W 0.0203042) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.244862 ± 0.000297608 (W 0.00124563) | 0.818045 ± 0.0929214 (W 0.092762) | - | 🔵 colmat 3.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.308249 ± 0.000505392 (W 0.00125822) | 0.457975 ± 0.00872791 (W 0.0127904) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.787256 ± 0.00168153 (W 0.00645393) | 2.31636 ± 0.0237373 (W 0.272489) | - | 🔵 colmat 2.94× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 1.19065 ± 0.00851558 (W 0.00789025) | 1.75775 ± 0.0137271 (W 0.0366489) | - | 🔵 colmat 1.48× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.750796 ± 0.0258257 (W 0.00553757) | 2.29741 ± 0.0560879 (W 0.154623) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.26748 ± 0.000777288 (W 0.0462764) | 1.6122 ± 0.0112812 (W 0.040427) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.016149 ± 0.000144684 (W 0.000246309) | 0.01569 ± 0.000141539 (W 9.49911e-05) | 0.017479 ± 0.000278083 (W 0.000144091) | · | 🔵 colmat 1.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.016269 ± 0.000256925 (W 0.000254103) | 0.01529 ± 2.09841e-05 (W 5.19837e-05) | 0.017519 ± 3.64737e-05 (W 0.000131238) | 🔴 colmat 1.06× slower than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.039519 ± 0.000992547 (W 0.000499846) | 0.059538 ± 0.000175594 (W 0.000501588) | 0.063898 ± 3.60555e-05 (W 0.000425969) | 🔵 colmat 1.51× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.038679 ± 0.000665833 (W 0.000522633) | 0.040949 ± 0.000712484 (W 0.000369685) | 0.064568 ± 0.000210713 (W 0.000253164) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.62 of the difference) | 🔵 colmat 1.67× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.499034 ± 0.000754741 (W 0.00278509) | 0.929831 ± 0.021627 (W 0.0333237) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 1.05205 ± 0.0190506 (W 0.00453861) | 0.86269 ± 0.0122119 (W 0.035955) | - | 🔴 colmat 1.22× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.556871 ± 0.00303727 (W 0.00185918) | 0.936708 ± 0.0188395 (W 0.112399) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 1.05798 ± 0.00638266 (W 0.00871805) | 0.886332 ± 0.0135476 (W 0.0387888) | - | 🔴 colmat 1.19× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.70039 ± 0.00811497 (W 0.00456024) | 3.95924 ± 0.0518602 (W 0.0800066) | - | 🔵 colmat 2.33× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 3.72598 ± 0.0190985 (W 0.0193267) | 3.74651 ± 0.0292871 (W 0.0374359) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.77239 ± 0.0393171 (W 0.00477441) | 3.99855 ± 0.0322639 (W 0.0651522) | - | 🔵 colmat 2.26× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.80463 ± 0.0417579 (W 0.0104374) | 5.35511 ± 0.0125855 (W 0.0479629) | - | 🔵 colmat 1.41× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.977949 ± 0.00262365 (W 0.00296634) | 3.33403 ± 0.0217491 (W 0.0292966) | - | 🔵 colmat 3.41× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.991639 ± 0.00345707 (W 0.00320824) | 3.41541 ± 0.0443117 (W 0.0260169) | - | 🔵 colmat 3.44× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 2.94525 ± 0.000886195 (W 0.00806941) | 12.041 ± 0.0834775 (W 0.130367) | - | 🔵 colmat 4.09× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 2.96135 ± 0.0060416 (W 0.0130924) | 11.8642 ± 0.0551488 (W 0.15249) | - | 🔵 colmat 4.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.31916 ± 0.00361654 (W 0.00330446) | 4.24486 ± 0.0282843 (W 0.0510774) | - | 🔵 colmat 3.22× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n255/b1 [api-inclusive]` | 2.022 ± 0.0145945 (W 0.00910104) | 4.35823 ± 0.0397274 (W 0.0473079) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.33823 ± 0.00791457 (W 0.00684268) | 4.43537 ± 0.0889922 (W 0.0789807) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.06839 ± 0.0095632 (W 0.0117318) | 4.4426 ± 0.509463 (W 0.0427942) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.41977 ± 0.0172328 (W 0.470513) | 16.8888 ± 0.201167 (W 0.20943) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.19032 ± 0.00811652 (W 0.04171) | 14.0203 ± 1.38427 (W 0.83056) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.38911 ± 0.00603869 (W 0.00914782) | 17.0536 ± 0.0645437 (W 0.25059) | - | 🔵 colmat 3.89× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 7.25603 ± 0.0106779 (W 0.0182434) | 14.1494 ± 1.42095 (W 1.20956) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.01931 ± 0.0394848 (W 0.0178009) | 12.5285 ± 0.0597154 (W 0.147829) | - | 🔵 colmat 2.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 4.93613 ± 0.141981 (W 0.037314) | 12.8888 ± 0.0242705 (W 0.107605) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n257/b1` | 5.1034 ± 0.0240299 (W 0.00780971) | 10.4409 ± 0.0270538 (W 0.0254902) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 5.12932 ± 0.0373976 (W 0.0267622) | 10.3951 ± 0.0492206 (W 0.257187) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 19.0655 ± 0.258429 (W 0.853134) | 39.1385 ± 0.42863 (W 0.630384) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 18.8379 ± 0.0362502 (W 0.101435) | 39.8261 ± 0.468559 (W 0.756061) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 19.111 ± 0.120325 (W 1.20897) | 31.1966 ± 0.582621 (W 1.17958) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 19.0571 ± 0.100175 (W 1.10803) | 31.2363 ± 0.62438 (W 1.40717) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 8.4786 ± 0.0342288 (W 0.0145788) | 16.1992 ± 0.0868277 (W 0.0847305) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 8.52568 ± 0.475184 (W 0.0933172) | 16.5817 ± 0.207251 (W 0.152428) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n257/b1` | 8.64192 ± 0.0175404 (W 0.0903337) | 13.6494 ± 0.133397 (W 0.0970386) | - | 🔵 colmat 1.58× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 8.68702 ± 0.0335897 (W 0.0169707) | 13.8977 ± 0.263442 (W 0.242379) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 30.5745 ± 0.101348 (W 0.0965985) | 53.6854 ± 0.218119 (W 0.692343) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 30.7824 ± 0.150542 (W 0.863092) | 54.9505 ± 0.307086 (W 0.553519) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 30.9496 ± 0.130243 (W 1.25365) | 45.3138 ± 0.221029 (W 1.0343) | - | 🔵 colmat 1.46× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 31.1283 ± 0.23436 (W 1.03813) | 45.749 ± 0.504113 (W 0.763045) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.70991 ± 0.00393812 (W 0.0297046) | 7.51934 ± 0.0253794 (W 0.138219) | - | 🔵 colmat 2.77× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.76202 ± 0.0161052 (W 0.00761544) | 7.58703 ± 0.105182 (W 0.111372) | - | 🔵 colmat 2.75× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.73 ± 0.0030448 (W 0.0155347) | 7.64044 ± 0.0153366 (W 0.061447) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.78988 ± 0.0136905 (W 0.00759888) | 7.76579 ± 0.0638834 (W 0.0736925) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 10.1052 ± 0.65802 (W 0.127112) | 26.4988 ± 0.0992064 (W 0.328802) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n511/b1 [api-inclusive]` | 10.2547 ± 0.119739 (W 0.0551652) | 26.858 ± 0.105373 (W 0.166327) | - | 🔵 colmat 2.62× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 10.4819 ± 0.097611 (W 0.0866637) | 26.749 ± 0.111115 (W 0.434601) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 10.318 ± 0.271601 (W 0.201157) | 26.7836 ± 0.0963914 (W 0.355373) | - | 🔵 colmat 2.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.487005 ± 0.00113687 (W 0.00260876) | 0.846993 ± 0.0305736 (W 0.0387662) | 0.555602 ± 0.00176784 (W 0.00476351) | 🔵 colmat 1.74× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.986067 ± 0.00260411 (W 0.00378943) | 1.01968 ± 0.0308944 (W 0.0340802) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.511394 ± 0.000755474 (W 0.00204845) | 0.783196 ± 0.0203439 (W 0.0212814) | 0.566762 ± 0.00579609 (W 0.00583762) | 🔵 colmat 1.53× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-mkl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.995087 ± 0.000754468 (W 0.00555949) | 0.9167 ± 0.0124494 (W 0.0300408) | - | 🔴 colmat 1.09× slower than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.64989 ± 7.57278 (W 0.00389585) | 3.25579 ± 0.0431364 (W 0.0491864) | 2.13575 ± 0.0141649 (W 0.0136273) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n511/b1 [api-inclusive]` | 3.67505 ± 0.0226047 (W 0.0112656) | 4.20724 ± 0.0351463 (W 0.0784487) | - | 🔵 colmat 1.14× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.69288 ± 0.00426929 (W 0.00500443) | 3.50037 ± 0.0321592 (W 0.135247) | 2.18731 ± 0.0280323 (W 0.0176152) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.29× faster than `lapack-mkl` |  |
| `lu/n513/b1 [api-inclusive]` | 3.67062 ± 0.0100275 (W 0.0129382) | 4.0537 ± 0.238208 (W 0.0511685) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.43881 ± 0.0078645 (W 0.013603) | 2.80051 ± 0.014684 (W 0.00656298) | 5.50236 ± 0.0197791 (W 0.0140522) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 3.82× faster than `lapack-mkl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.88051 ± 0.0368229 (W 0.019627) | 3.81448 ± 0.0065615 (W 0.00813004) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.53078 ± 0.0374457 (W 0.00726523) | 2.9102 ± 0.0233319 (W 0.00693793) | 5.64558 ± 0.00693864 (W 0.0119186) | 🔵 colmat 1.90× faster than `faer` | 🔵 colmat 3.69× faster than `lapack-mkl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.91943 ± 0.0278601 (W 0.0118973) | 2.91967 ± 0.0280045 (W 0.00505795) | - | 🔵 colmat 1.52× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.25343 ± 0.0991565 (W 0.190365) | 12.1848 ± 0.145062 (W 0.157923) | 44.5672 ± 0.0475409 (W 0.0264524) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 8.48× faster than `lapack-mkl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 6.65573 ± 0.0350778 (W 0.0152763) | 15.927 ± 0.0711338 (W 0.210201) | - | 🔵 colmat 2.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.33077 ± 0.022454 (W 0.0377123) | 12.3936 ± 0.0967949 (W 0.167769) | 45.0641 ± 0.0232081 (W 0.0291582) | 🔵 colmat 2.32× faster than `faer` | 🔵 colmat 8.45× faster than `lapack-mkl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 6.78188 ± 0.0281706 (W 0.0264622) | 12.0307 ± 0.0307113 (W 0.133022) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.257941 ± 0.000909405 (W 0.00250415) | 0.364368 ± 0.00951203 (W 0.0128559) | 0.257312 ± 0.00330111 (W 0.00875727) | 🔵 colmat 1.41× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.32867 ± 0.00226931 (W 0.00349957) | 0.470934 ± 0.00979552 (W 0.0173629) | - | 🔵 colmat 1.43× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.237322 ± 0.00193535 (W 0.00239084) | 0.371509 ± 0.00715488 (W 0.0107755) | 0.271382 ± 0.0159356 (W 0.00856808) | 🔵 colmat 1.57× faster than `faer` | 🔵 colmat 1.14× faster than `lapack-mkl` (marginal: spread 0.91 of the difference) | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.307989 ± 0.00248934 (W 0.00142757) | 0.446166 ± 0.0130605 (W 0.0143227) | - | 🔵 colmat 1.45× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.756816 ± 0.00262454 (W 0.00322787) | 1.37729 ± 0.00753539 (W 0.0388967) | 0.718477 ± 0.0205583 (W 0.0120169) | 🔵 colmat 1.82× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.07847 ± 0.00429414 (W 0.00649931) | 1.73848 ± 0.0138783 (W 0.0302803) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.732537 ± 0.00176956 (W 0.00245807) | 1.35945 ± 0.013152 (W 0.0447131) | 0.715578 ± 0.00526438 (W 0.0138083) | 🔵 colmat 1.86× faster than `faer` | · |  |
| `cholesky/n513/b1 [api-inclusive]` | 1.14145 ± 0.00155986 (W 0.021516) | 1.59749 ± 0.0611668 (W 0.0467469) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01754 ± 0.000166494 (W 0.00012671) | 0.014759 ± 0.000230059 (W 0.00012554) | 0.017659 ± 0.000252026 (W 0.000110663) | 🔴 colmat 1.19× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.0179 ± 0.000436975 (W 0.000191829) | 0.014329 ± 0.000168465 (W 5.35938e-05) | 0.017789 ± 0.000130997 (W 1.65318e-05) | 🔴 colmat 1.25× slower than `faer` | · | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.047259 ± 0.000374139 (W 0.000220629) | 0.056548 ± 0.000812999 (W 0.000861522) | 0.067708 ± 0.000460036 (W 0.000133304) | 🔵 colmat 1.20× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` |  |
| `triangular_solve/n513/b1` | 0.046249 ± 0.00107072 (W 0.000362118) | 0.045179 ± 0.000692892 (W 0.000409366) | 0.066418 ± 0.000106927 (W 0.000126587) | · | 🔵 colmat 1.44× faster than `lapack-mkl` |  |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.436456 ± 0.000969794 (W 0.00209225) | 0.716278 ± 0.0180651 (W 0.0243041) | 0.512432 ± 0.00161702 (W 0.00566149) | 🔵 colmat 1.64× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `solve/n255/b1 [api-inclusive]` | 0.945018 ± 0.00354441 (W 0.0037291) | 0.905372 ± 0.0143609 (W 0.0310736) | - | · | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.459386 ± 0.0022607 (W 0.0386024) | 0.728067 ± 0.0117105 (W 0.0326763) | 0.520722 ± 0.00484099 (W 0.00544829) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` (marginal: spread 0.63 of the difference) |  |
| `solve/n257/b1 [api-inclusive]` | 0.97087 ± 0.00188924 (W 0.00231239) | 0.871343 ± 0.0232317 (W 0.0363247) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.43413 ± 0.00153845 (W 0.00425111) | 3.10395 ± 0.0182346 (W 0.051515) | 2.04012 ± 0.0152363 (W 0.0227689) | 🔵 colmat 2.16× faster than `faer` | 🔵 colmat 1.42× faster than `lapack-mkl` |  |
| `solve/n511/b1 [api-inclusive]` | 3.45617 ± 0.0153958 (W 0.00819349) | 3.77459 ± 0.0109419 (W 0.0351979) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.48302 ± 0.00702325 (W 0.00615016) | 3.07113 ± 0.0543465 (W 0.238272) | 2.03725 ± 0.0188897 (W 0.00671097) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 1.37× faster than `lapack-mkl` |  |
| `solve/n513/b1 [api-inclusive]` | 3.55738 ± 0.103367 (W 0.00313076) | 5.30902 ± 0.0272803 (W 0.0511404) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.859303 ± 0.00489244 (W 0.00237793) | 2.60485 ± 0.0130167 (W 0.0340046) | 0.740877 ± 0.00184454 (W 0.00706274) | 🔵 colmat 3.03× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-mkl` |  |
| `qr_factor/n257/b1` | 0.876552 ± 0.00164343 (W 0.00218843) | 2.68595 ± 0.0094456 (W 0.0465348) | 0.761064 ± 0.000923786 (W 0.00497505) | 🔵 colmat 3.06× faster than `faer` | 🔴 colmat 1.15× slower than `lapack-mkl` |  |
| `qr_factor/n511/b1` | 2.62841 ± 0.0686299 (W 0.15838) | 8.18773 ± 0.421808 (W 0.18129) | 3.61822 ± 0.0210444 (W 0.01214) | 🔵 colmat 3.12× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n513/b1` | 2.57498 ± 0.275716 (W 0.0508561) | 7.60294 ± 0.244068 (W 0.119112) | 3.68661 ± 0.00425353 (W 0.0273384) | 🔵 colmat 2.95× faster than `faer` | 🔵 colmat 1.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.19332 ± 0.00813451 (W 0.003601) | 3.54516 ± 0.242305 (W 0.0432015) | 1.29347 ± 0.0046688 (W 0.00744434) | 🔵 colmat 2.97× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 1.9922 ± 0.0116354 (W 0.0101398) | 4.39688 ± 0.0463746 (W 0.176955) | - | 🔵 colmat 2.21× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1` | 1.22094 ± 0.00494619 (W 0.00503356) | 3.67058 ± 0.0843026 (W 0.0856339) | 1.41873 ± 0.00818806 (W 0.00650406) | 🔵 colmat 3.01× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-mkl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.02977 ± 0.0578037 (W 0.632588) | 4.36538 ± 0.234236 (W 0.0442946) | - | 🔵 colmat 2.15× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 3.92217 ± 0.0254314 (W 0.0102236) | 13.2133 ± 0.166075 (W 1.08229) | 6.5568 ± 0.00992875 (W 0.00937463) | 🔵 colmat 3.37× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-mkl` |  |
| `qr/n511/b1 [api-inclusive]` | 6.95679 ± 0.0360959 (W 0.177189) | 14.0098 ± 0.0180365 (W 0.362476) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 3.88203 ± 12.3525 (W 0.00927046) | 12.6464 ± 0.42325 (W 0.872636) | 6.92709 ± 0.0245056 (W 0.0142145) | · | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n513/b1 [api-inclusive]` | 6.99006 ± 0.0557797 (W 0.0132305) | 13.5819 ± 1.59773 (W 1.20432) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.02448 ± 0.455633 (W 0.644753) | 12.5727 ± 0.0439269 (W 0.048589) | 5.32282 ± 0.0100126 (W 0.0944941) | 🔵 colmat 2.50× faster than `faer` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n255/b1 [api-inclusive]` | 4.9859 ± 0.623878 (W 0.0443343) | 12.8506 ± 0.0623025 (W 0.0574697) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n257/b1` | 5.13907 ± 0.0293103 (W 0.0575108) | 10.4689 ± 0.0897892 (W 0.0695876) | 5.46015 ± 0.0194151 (W 0.020906) | 🔵 colmat 2.04× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-mkl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 5.12837 ± 0.0284032 (W 0.0975324) | 10.5193 ± 0.0629494 (W 0.155675) | - | 🔵 colmat 2.05× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 18.833 ± 0.0318557 (W 0.0773325) | 39.5142 ± 0.740128 (W 0.250223) | 21.6263 ± 0.160998 (W 0.823079) | 🔵 colmat 2.10× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 18.7952 ± 0.0720967 (W 0.928291) | 39.0902 ± 0.542109 (W 1.02192) | - | 🔵 colmat 2.08× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 19.2164 ± 0.0223519 (W 0.348683) | 31.7774 ± 0.776297 (W 0.19267) | 22.0838 ± 0.0145897 (W 0.100282) | 🔵 colmat 1.65× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-mkl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 19.2159 ± 0.154263 (W 1.03517) | 31.6855 ± 0.671411 (W 0.251006) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 8.47811 ± 0.0146304 (W 0.0311465) | 16.1638 ± 0.035433 (W 0.196311) | 9.99715 ± 0.0281844 (W 0.103066) | 🔵 colmat 1.91× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-mkl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 8.56619 ± 0.264706 (W 0.197208) | 16.5789 ± 0.0562403 (W 0.177938) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n257/b1` | 9.24645 ± 0.219168 (W 0.721025) | 13.4115 ± 0.219007 (W 0.178296) | 10.4666 ± 0.162792 (W 0.980717) | 🔵 colmat 1.45× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-mkl` (marginal: spread 0.80 of the difference) |  |
| `svd_thin/n257/b1 [api-inclusive]` | 8.72396 ± 0.0154149 (W 0.0211128) | 13.7042 ± 0.226289 (W 0.16539) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 31.056 ± 0.164287 (W 1.18702) | 54.3019 ± 0.205638 (W 0.719503) | 38.2304 ± 0.0998794 (W 1.12258) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 30.8426 ± 0.452388 (W 0.7722) | 54.5668 ± 0.41081 (W 0.920306) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 31.0176 ± 0.0555147 (W 0.366232) | 45.4485 ± 0.129688 (W 1.02768) | 38.9574 ± 0.0997119 (W 2.63284) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-mkl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 31.2865 ± 0.170713 (W 1.16479) | 46.0195 ± 0.556306 (W 0.991354) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-mkl (ms) | vs `faer` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.72607 ± 0.0151192 (W 0.0131938) | 7.53879 ± 0.0122779 (W 0.160507) | 5.87481 ± 0.0157339 (W 0.0989282) | 🔵 colmat 2.77× faster than `faer` | 🔵 colmat 2.16× faster than `lapack-mkl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.75397 ± 0.00955209 (W 0.00664144) | 7.7789 ± 0.194533 (W 0.178609) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 2.72064 ± 0.0171544 (W 0.0145656) | 7.61009 ± 0.117289 (W 0.042954) | 6.06087 ± 0.0242547 (W 0.0917891) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 2.23× faster than `lapack-mkl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.76808 ± 0.00845014 (W 0.0129747) | 7.74468 ± 0.0762511 (W 0.193696) | - | 🔵 colmat 2.80× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 9.71066 ± 0.0381475 (W 0.113193) | 26.6883 ± 0.240212 (W 0.876186) | 22.2586 ± 0.119579 (W 2.15159) | 🔵 colmat 2.75× faster than `faer` | 🔵 colmat 2.29× faster than `lapack-mkl` |  |
| `eigh/n511/b1 [api-inclusive]` | 9.88554 ± 0.166696 (W 0.0280731) | 27.0421 ± 0.205121 (W 0.670097) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 10.1531 ± 0.121524 (W 0.127584) | 26.8054 ± 0.168864 (W 0.527863) | 22.8794 ± 0.110244 (W 1.01287) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 2.25× faster than `lapack-mkl` |  |
| `eigh/n513/b1 [api-inclusive]` | 9.97281 ± 0.396181 (W 0.129494) | 27.0254 ± 0.14315 (W 0.704053) | - | 🔵 colmat 2.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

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
- measured binary SHA-256: `89f5f42fce535eca1a5f8158d5c798253dc5882342ae5c6c4c500bdc923fd0fd`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 3 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor mkl --checkout /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/colmat --upstream /home/shinaoka/work/tenferro-bench-weekly/p276.2/checkouts/large-mkl/extern/upstream-faer --reps 5 --aa 3 --prime-ms 250 --no-publish --threads 16 --label p276.2-large-mkl-t16-b --regimes linalg-boundary,gemm-large`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261226T125832Z-p276.2-large-mkl-t16-b/`

**What was measured**

The `colmat dense kernels and decompositions, with upstream faer` workload, declared in `benchmarks/suites/colmat-kernels-large.yaml`: its blind spots and the notes for each engine row live there, once, rather than being repeated on every page. The lines below are what this run itself recorded.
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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 8 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2954010.434 kHz, median 2972083.0 kHz; max 57.5 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (6 cell(s), 3101 sample(s))  **WARNING: run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (86 sample(s) across 6 cell(s); recorded; run kept).**
</details>
